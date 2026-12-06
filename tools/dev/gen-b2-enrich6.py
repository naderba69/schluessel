# -*- coding: utf-8 -*-
"""D615 · توسعة المحتوى B2 — b2-u4 «Medien» (3→18/6 = +78!) · RUN ONCE!"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"

def why_for(w: dict) -> str:
    gender = f'{w["gender"]}! ' if w.get("gender") else ""
    return f'{w["de"]} {w["ar"][0]} ({gender}{w["pluralRuleNote"]}) — {w["sample"][0]}'


def clip_text(w: dict) -> str:
    return f'{w["de"]}.'


def load_word(oid: str) -> dict:
    return json.loads((W / f"{oid}.json").read_text(encoding="utf-8"))


def pair_of(oid: str) -> dict:
    w = load_word(oid)
    return dict(ar=w["ar"][0], de=w["de"].split(",")[0])


def slugify(de: str) -> str:
    s = de
    for art in ("der ", "die ", "das "):
        if s.startswith(art):
            s = s[len(art):]
            break
    return (s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
            .replace(" ", "").replace("-", "").replace(".", "").replace("/", ""))


def build_words(days: dict) -> None:
    for wid, w in WORDS.items():
        exp = slugify(w["de"])
        assert wid == exp, f"slugify! {wid} != {exp}"
        day = f"b2-u6-d{w['day']}"
        doc = {"schemaVersion": "1.0.0", "id": wid, "de": w["de"]}
        if w.get("article"):
            doc["article"] = w["article"]
        doc["gender"] = w["gender"] or "none"
        if w.get("plural") is not None:
            doc["plural"] = w["plural"]
            doc["pluralRuleNote"] = w["pluralRuleNote"]
        doc["ar"] = w["ar"]
        doc["wordClass"] = w["wordClass"]
        doc["phoneticRisks"] = w["phoneticRisks"]
        doc["grammarRisks"] = w["grammarRisks"]
        if w.get("forms"):
            doc["forms"] = w["forms"]
        doc["chunk"] = False
        doc["wordFamily"] = w["wordFamily"]
        doc["sampleSentence"] = {"de": w["sample"][0], "ar": w["sample"][1], "sourceLesson": day}
        doc["level"] = "B2"
        doc["unit"] = 4
        doc["goetheList"] = []
        doc["thema"] = THEMA
        doc["isFunctionWord"] = False
        doc["usedInLessons"] = [day]
        doc["srsCardTypes"] = (["production", "comprehension", "gender", "kollocation"]
                               if w["wordClass"] == "noun" else ["production", "comprehension", "audio"])
        if w.get("kollocation"):
            de, ar, verb = w["kollocation"]
            doc["kollocation"] = {"de": de, "ar": ar, "verb": verb}
        (W / f"{wid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"words: {len(WORDS)}")


def patch_lessons() -> None:
    by_day: dict[int, list] = {}
    for wid, w in WORDS.items():
        w = dict(w, id=wid)
        by_day.setdefault(w["day"], []).append(w)
    for day, ws in sorted(by_day.items()):
        lid = f"b2-u6-d{day}"
        p = ROOT / f"content/lessons/b2/{lid}.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        ids = [w["id"] for w in ws]
        for wid in ids:
            if wid not in d["praesentation"]["wordIds"]:
                d["praesentation"]["wordIds"].append(wid)
            ref = f"word-{wid}"
            if ref not in d["audioManifestRefs"]:
                d["audioManifestRefs"].append(ref)
            if wid not in d["curriculumRef"].get("goetheWordListOverlap", []):
                d["curriculumRef"].setdefault("goetheWordListOverlap", []).append(wid)
        d["zusammenfassung"]["srsBundleWordIds"] = list(d["praesentation"]["wordIds"])
        stations = {s["type"]: s for s in d["uebung"]["stations"]}
        new_pairs = [dict(ar=w["ar"][0], de=w["de"].split(",")[0]) for w in ws]
        if len(new_pairs) < 3:
            old_ids = [x for x in d["praesentation"]["wordIds"] if x not in ids]
            for oid in reversed(old_ids):
                if len(new_pairs) >= 3:
                    break
                p_old = pair_of(oid)
                if all(p_old["de"] != p_["de"] for p_ in new_pairs):
                    new_pairs.append(p_old)
        stations["match"]["items"].append(dict(
            pairs=new_pairs,
            why=" · ".join(f'{p_["de"]} {p_["ar"]}' for p_ in new_pairs) + " (خريطة التداخل 10-ي!)"))
        pool = [w["ar"][0] for w in ws]
        for oid in d["praesentation"]["wordIds"]:
            if oid not in ids:
                a = load_word(oid)["ar"][0]
                if a not in pool:
                    pool.append(a)
        for w in ws:
            stations["gap-fill"]["items"].append(dict(
                q=w["gap"][0], a=w["gap"][1], why=why_for(w)))
            stations["error-hunt"]["items"].append(dict(
                q=w["hunt"][0], a=w["hunt"][1], why=w["hunt_why"]))
            clip = clip_text(w)
            distractors = [a for a in pool if a != w["ar"][0]][:2]
            stations["listening"]["items"].append(dict(
                audioId=f'word-{w["id"]}', speakText=clip,
                q="استمع: ماذا تعني الكلمة؟",
                choices=[w["ar"][0]] + distractors,
                a=w["ar"][0],
                why=f'الصوت يقول «{clip[:-1]}» — معناها «{w["ar"][0]}». ركّز!'))
            stations["dictation"]["items"].append(dict(
                audioId=f'word-{w["id"]}', speakText=clip,
                a=w["de"].split(",")[0],
                why=f'اكتب ما تسمعه حرفياً: «{clip[:-1]}» تعني «{w["ar"][0]}». انتبه للحروف الكبيرة!'))
        speak = " ".join(SPEAK_MODEL[day])
        stations["speaking"]["items"].append(dict(
            q=f'تكلّم عن يومك! (جملتان! استعمل كلمات اليوم الجديدة: {" · ".join(w["de"].split(",")[0] for w in ws)})',
            a=speak,
            why="المراجعة بالكلام! كلمات اليوم الجديدة كلها في الجُمل."))
        for v in d["quiz"]["variants"]:
            for w in ws:
                v["items"].append(dict(q=w["gap"][0], a=w["gap"][1], why=why_for(w)))
        s = d["zusammenfassung"]["summary"]
        s["de"] = s["de"].rstrip() + " " + " ".join(w["sample"][0] for w in ws)
        s["ar"] = s["ar"].rstrip() + " " + " ".join(w["sample"][1] for w in ws)
        task = d["uebung"]["communicativeTask"]
        task["goal"]["de"] = task["goal"]["de"].rstrip() + " " + speak
        for old, new in CRITERIA_FIX.get(lid, []):
            task["successCriteria"] = [x.replace(old, new) for x in task["successCriteria"]]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"patched {lid}: +{len(ids)} كلمات")


def build_audio() -> None:
    """صوت الكلمات الجديد فقط (D251/D578!) ≤1500ms."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("genaudio", ROOT / "tools/gen-audio.py")
    ga = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ga)
    content = ROOT / "content"
    mpath = content / "manifests/audio-manifest.a1-u1.json"
    manifest = json.loads(mpath.read_text(encoding="utf-8"))
    existing = {t["id"] for t in manifest["tracks"]}
    added = 0
    for wid, w in WORDS.items():
        tid = f"word-{wid}"
        rel = f"words/audio/de-DE/{tid}.opus"
        out = content / rel
        text = w["de"] + "."
        m = ga.make_clip(text, out)
        for ls in (0.85, 0.75, 0.65):  # D578/N-043: تسريع متدرّج لا حذف الأداة!
            if m["durationMs"] <= 1500:
                break
            m = ga.make_clip(text, out, length_scale=ls)
        assert m["durationMs"] <= 1500, f"{tid} أطول من 1.5s: {m['durationMs']}ms"
        if tid not in existing:
            manifest["tracks"].append({
                "id": tid, "file": rel, "role": "word", "isGuest": False,
                "voiceParams": {"speaker": ga.VOICE_ID, "speedWpm": 110},
                "textDe": text, "priority": "P2", "lessonRefs": [f"b2-u6-d{w['day']}"], **m,
            })
            added += 1
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"word audio: +{added} (القديم لم يُمس)")


THEMA = "Gesundheit und Körper"

SPEAK_MODEL = {
    1: ["Heute haben wir viele neue Wörter zur Behandlung: Befund, Injektion und Arzneimittel.",
        "Der Befund ist wichtig. Die Injektion ist gut. Das Arzneimittel ist neu."],
    2: ["Heute haben wir viele neue Wörter zur Diagnose: Röntgen, Blutbild und Virus.",
        "Das Röntgen ist wichtig. Das Blutbild ist neu. Das Virus ist schwer."],
    3: ["Heute haben wir viele neue Wörter zur Ernährung: Eiweiß, Kalorie und Allergie.",
        "Das Eiweiß ist wichtig. Die Kalorie ist hoch. Die Allergie ist schwer."],
    4: ["Heute haben wir viele neue Wörter zum Körper: Lunge, Niere und Gelenk.",
        "Die Lunge ist wichtig. Die Niere ist stark. Das Gelenk ist frei."],
    5: ["Heute haben wir viele neue Wörter zur Psyche: Seele, Depression und Burnout.",
        "Die Seele ist wichtig. Die Depression ist schwer. Das Burnout ist schwer."],
    6: ["Heute haben wir drei neue Wörter: Schutzmaske, Maske und impfen.",
        "Die Schutzmaske ist wichtig. Die Maske ist neu. Die Impfung ist gut."],
}

CRITERIA_FIX = {
    f"b2-u6-d{d}": [("كلمات اليوم الثلاث كلها", "كلمات اليوم الثمانية عشرة كلها")] for d in range(1, 6)
}
CRITERIA_FIX["b2-u6-d6"] = [("كلمات اليوم الثلاث كلها", "كلمات اليوم الست كلها")]

WORDS = {
  # ═══ اليوم 1: Behandlung und Bescheinigung (+15) ═══
  "befund": dict(day=1, de="der Befund", article="der", gender="der", plural="die Befunde",
    pluralRuleNote="مذكّر (der!) وجمعه die Befunde (علامة -e!).",
    ar=["التقرير الطبي (النتيجة!)"], wordClass="noun", phoneticRisks=["auslaut-d"], grammarRisks=["needs-ein"], wordFamily=["befunden"],
    kollocation=("der Befund haben", "يملك التقرير الطبي", "haben"),
    sample=("Der Befund ist wichtig.", "التقرير الطبي مهم."),
    gap=("Der ___ ist wichtig. (التقرير الطبي!)", "Befund"),
    hunt=("~~der Befund ist wichtig~~", "Der Befund ist wichtig"),
    hunt_why="الألمانية: der Befund (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "injektion": dict(day=1, de="die Injektion", article="die", gender="die", plural="die Injektionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Injektionen (علامة -n!).",
    ar=["الحقن (الجرعة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["injizieren"],
    kollocation=("die Injektion geben", "يعطي الحقن", "geben"),
    sample=("Die Injektion ist wichtig.", "الحقن مهم."),
    gap=("Die ___ ist wichtig. (الحقن!)", "Injektion"),
    hunt=("~~der Injektion ist wichtig~~", "Die Injektion ist wichtig"),
    hunt_why="الألمانية: die Injektion (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "infusion": dict(day=1, de="die Infusion", article="die", gender="die", plural="die Infusionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Infusionen (علامة -n!).",
    ar=["المحاليل (التنقيط الوريدي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["infundieren"],
    kollocation=("die Infusion haben", "يملك المحاليل", "haben"),
    sample=("Die Infusion ist wichtig.", "المحاليل مهمة."),
    gap=("Die ___ ist wichtig. (المحاليل!)", "Infusion"),
    hunt=("~~der Infusion ist wichtig~~", "Die Infusion ist wichtig"),
    hunt_why="الألمانية: die Infusion (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "dosierung": dict(day=1, de="die Dosierung", article="die", gender="die", plural="die Dosierungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Dosierungen (علامة -n!).",
    ar=["الجرعة (القياس!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["dosis"],
    kollocation=("die Dosierung haben", "يملك الجرعة", "haben"),
    sample=("Die Dosierung ist wichtig.", "الجرعة مهمة."),
    gap=("Die ___ ist wichtig. (الجرعة!)", "Dosierung"),
    hunt=("~~der Dosierung ist wichtig~~", "Die Dosierung ist wichtig"),
    hunt_why="الألمانية: die Dosierung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "nebenwirkung": dict(day=1, de="die Nebenwirkung", article="die", gender="die", plural="die Nebenwirkungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Nebenwirkungen (علامة -n!).",
    ar=["الآثار الجانبية"], wordClass="noun", phoneticRisks=["w-v", "ng-velar"], grammarRisks=["needs-ein"], wordFamily=["wirkung"],
    kollocation=("die Nebenwirkung haben", "يملك الآثار الجانبية", "haben"),
    sample=("Die Nebenwirkung ist schwer.", "الآثار الجانبية صعبة."),
    gap=("Die ___ ist schwer. (الآثار الجانبية!)", "Nebenwirkung"),
    hunt=("~~der Nebenwirkung ist schwer~~", "Die Nebenwirkung ist schwer"),
    hunt_why="الألمانية: die Nebenwirkung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gesundheitskarte": dict(day=1, de="die Gesundheitskarte", article="die", gender="die", plural="die Gesundheitskarten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Gesundheitskarten (علامة -n!).",
    ar=["بطاقة التأمين الصحي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["karte"],
    kollocation=("die Gesundheitskarte haben", "يملك بطاقة التأمين الصحي", "haben"),
    sample=("Die Gesundheitskarte ist wichtig.", "بطاقة التأمين الصحي مهمة."),
    gap=("Die ___ ist wichtig. (بطاقة التأمين الصحي!)", "Gesundheitskarte"),
    hunt=("~~der Gesundheitskarte ist wichtig~~", "Die Gesundheitskarte ist wichtig"),
    hunt_why="الألمانية: die Gesundheitskarte (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "einweisung": dict(day=1, de="die Einweisung", article="die", gender="die", plural="die Einweisungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Einweisungen (علامة -n!).",
    ar=["القبول (في المستشفى!)"], wordClass="noun", phoneticRisks=["w-v", "ng-velar"], grammarRisks=["needs-ein"], wordFamily=["weisen"],
    kollocation=("die Einweisung haben", "يملك القبول", "haben"),
    sample=("Die Einweisung ist wichtig.", "القبول مهم."),
    gap=("Die ___ ist wichtig. (القبول!)", "Einweisung"),
    hunt=("~~der Einweisung ist wichtig~~", "Die Einweisung ist wichtig"),
    hunt_why="الألمانية: die Einweisung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "arzneimittel": dict(day=1, de="das Arzneimittel", article="das", gender="das", plural="die Arzneimittel",
    pluralRuleNote="محايد (das!) وجمعه die Arzneimittel (علامة «-» = مطابق!).",
    ar=["الدواء (العقار!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["arznei"],
    kollocation=("das Arzneimittel nehmen", "يأخذ الدواء", "nehmen"),
    sample=("Das Arzneimittel ist neu.", "الدواء جديد."),
    gap=("Das ___ ist neu. (الدواء!)", "Arzneimittel"),
    hunt=("~~der Arzneimittel ist neu~~", "Das Arzneimittel ist neu"),
    hunt_why="الألمانية: das Arzneimittel (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "krankschreibung": dict(day=1, de="die Krankschreibung", article="die", gender="die", plural="die Krankschreibungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Krankschreibungen (علامة -n!).",
    ar=["شهادة المرض (العذر الطبي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schreiben"],
    kollocation=("die Krankschreibung haben", "يملك شهادة المرض", "haben"),
    sample=("Die Krankschreibung ist wichtig.", "شهادة المرض مهمة."),
    gap=("Die ___ ist wichtig. (شهادة المرض!)", "Krankschreibung"),
    hunt=("~~der Krankschreibung ist wichtig~~", "Die Krankschreibung ist wichtig"),
    hunt_why="الألمانية: die Krankschreibung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gesundheitszeugnis": dict(day=1, de="das Gesundheitszeugnis", article="das", gender="das", plural="die Gesundheitszeugnisse",
    pluralRuleNote="محايد (das!) وجمعه die Gesundheitszeugnisse (علامة -e!).",
    ar=["شهادة صحية"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["zeugnis"],
    kollocation=("das Gesundheitszeugnis haben", "يملك الشهادة الصحية", "haben"),
    sample=("Das Gesundheitszeugnis ist wichtig.", "الشهادة الصحية مهمة."),
    gap=("Das ___ ist wichtig. (الشهادة الصحية!)", "Gesundheitszeugnis"),
    hunt=("~~der Gesundheitszeugnis ist wichtig~~", "Das Gesundheitszeugnis ist wichtig"),
    hunt_why="الألمانية: das Gesundheitszeugnis (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "reha": dict(day=1, de="die Reha", article="die", gender="die", plural="die Rehas",
    pluralRuleNote="مؤنثة (die!) وجمعها die Rehas (علامة -s!).",
    ar=["إعادة التأهيل (النقاهة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["rehabilitation"],
    kollocation=("die Reha haben", "يملك إعادة التأهيل", "haben"),
    sample=("Die Reha ist wichtig.", "إعادة التأهيل مهمة."),
    gap=("Die ___ ist wichtig. (إعادة التأهيل!)", "Reha"),
    hunt=("~~der Reha ist wichtig~~", "Die Reha ist wichtig"),
    hunt_why="الألمانية: die Reha (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "rehabilitation": dict(day=1, de="die Rehabilitation", article="die", gender="die", plural="die Rehabilitationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Rehabilitationen (علامة -n!).",
    ar=["إعادة التأهيل (الشاملة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["reha"],
    kollocation=("die Rehabilitation haben", "يملك إعادة التأهيل", "haben"),
    sample=("Die Rehabilitation ist wichtig.", "إعادة التأهيل مهمة."),
    gap=("Die ___ ist wichtig. (إعادة التأهيل!)", "Rehabilitation"),
    hunt=("~~der Rehabilitation ist wichtig~~", "Die Rehabilitation ist wichtig"),
    hunt_why="الألمانية: die Rehabilitation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "heilpraktiker": dict(day=1, de="der Heilpraktiker", article="der", gender="der", plural="die Heilpraktiker",
    pluralRuleNote="مذكّر (der!) وجمعه die Heilpraktiker (علامة «-» = مطابق!).",
    ar=["المعالج (الطبيب البديل!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["heilen"],
    kollocation=("der Heilpraktiker sein", "يكون المعالج", "sein"),
    sample=("Der Heilpraktiker ist da.", "المعالج موجود."),
    gap=("Der ___ ist da. (المعالج!)", "Heilpraktiker"),
    hunt=("~~der Heilpraktiker ist da~~", "Der Heilpraktiker ist da"),
    hunt_why="الألمانية: der Heilpraktiker (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "kur": dict(day=1, de="die Kur", article="die", gender="die", plural="die Kuren",
    pluralRuleNote="مؤنثة (die!) وجمعها die Kuren (علامة -n!).",
    ar=["العلاج (الدور التماسي!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["kurieren"],
    kollocation=("die Kur machen", "يقوم بالعلاج", "machen"),
    sample=("Die Kur ist wichtig.", "العلاج مهم."),
    gap=("Die ___ ist wichtig. (العلاج!)", "Kur"),
    hunt=("~~der Kur ist wichtig~~", "Die Kur ist wichtig"),
    hunt_why="الألمانية: die Kur (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hygienisch": dict(day=1, de="hygienisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (hygienisch) — بلا جمع.",
    ar=["صحي (معقم!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["hygiene"],
    sample=("Das Zimmer ist hygienisch.", "الغرفة صحية."),
    gap=("Das Zimmer ist ___. (صحي!)", "hygienisch"),
    hunt=("~~Das Zimmer hygienisch ist~~", "Das Zimmer ist hygienisch"),
    hunt_why="الصفة hygienisch تأتي بعد ist مباشرة! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 2: Diagnose und Krankheit (+15) ═══
  "roentgen": dict(day=2, de="das Röntgen", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Röntgen.",
    ar=["الأشعة (التصوير!)"], wordClass="noun", phoneticRisks=["umlaut-o"], grammarRisks=["needs-ein"], wordFamily=["roentgen"],
    kollocation=("das Röntgen machen", "يقوم بالأشعة", "machen"),
    sample=("Das Röntgen ist wichtig.", "الأشعة مهمة."),
    gap=("Das ___ ist wichtig. (الأشعة!)", "Röntgen"),
    hunt=("~~der Röntgen ist wichtig~~", "Das Röntgen ist wichtig"),
    hunt_why="الألمانية: das Röntgen (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "blutbild": dict(day=2, de="das Blutbild", article="das", gender="das", plural="die Blutbilder",
    pluralRuleNote="محايد (das!) وجمعه die Blutbilder (umlaut + e!).",
    ar=["صورة الدم (الفحص!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["blut"],
    kollocation=("das Blutbild haben", "يملك صورة الدم", "haben"),
    sample=("Das Blutbild ist wichtig.", "صورة الدم مهمة."),
    gap=("Das ___ ist wichtig. (صورة الدم!)", "Blutbild"),
    hunt=("~~der Blutbild ist wichtig~~", "Das Blutbild ist wichtig"),
    hunt_why="الألمانية: das Blutbild (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "blutprobe": dict(day=2, de="die Blutprobe", article="die", gender="die", plural="die Blutproben",
    pluralRuleNote="مؤنثة (die!) وجمعها die Blutproben (علامة -n!).",
    ar=["عينة الدم"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["blut"],
    kollocation=("die Blutprobe nehmen", "يأخذ عينة الدم", "nehmen"),
    sample=("Die Blutprobe ist wichtig.", "عينة الدم مهمة."),
    gap=("Die ___ ist wichtig. (عينة الدم!)", "Blutprobe"),
    hunt=("~~der Blutprobe ist wichtig~~", "Die Blutprobe ist wichtig"),
    hunt_why="الألمانية: die Blutprobe (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "krankheitsverlauf": dict(day=2, de="der Krankheitsverlauf", article="der", gender="der", plural="die Krankheitsverläufe",
    pluralRuleNote="مذكّر (der!) وجمعه die Krankheitsverläufe (umlaut + e!).",
    ar=["سير المرض"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["verlauf"],
    kollocation=("der Krankheitsverlauf sehen", "يرى سير المرض", "sehen"),
    sample=("Der Krankheitsverlauf ist wichtig.", "سير المرض مهم."),
    gap=("Der ___ ist wichtig. (سير المرض!)", "Krankheitsverlauf"),
    hunt=("~~der Krankheitsverlauf ist wichtig~~", "Der Krankheitsverlauf ist wichtig"),
    hunt_why="الألمانية: der Krankheitsverlauf (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "epidemie": dict(day=2, de="die Epidemie", article="die", gender="die", plural="die Epidemien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Epidemien (علامة -n!).",
    ar=["الوباء (المحلّي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["epidemie"],
    kollocation=("die Epidemie haben", "يملك الوباء", "haben"),
    sample=("Die Epidemie ist schwer.", "الوباء صعب."),
    gap=("Die ___ ist schwer. (الوباء!)", "Epidemie"),
    hunt=("~~der Epidemie ist schwer~~", "Die Epidemie ist schwer"),
    hunt_why="الألمانية: die Epidemie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "pandemie": dict(day=2, de="die Pandemie", article="die", gender="die", plural="die Pandemien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Pandemien (علامة -n!).",
    ar=["الجائحة (العالمية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["pandemie"],
    kollocation=("die Pandemie haben", "يملك الجائحة", "haben"),
    sample=("Die Pandemie ist schwer.", "الجائحة صعبة."),
    gap=("Die ___ ist schwer. (الجائحة!)", "Pandemie"),
    hunt=("~~der Pandemie ist schwer~~", "Die Pandemie ist schwer"),
    hunt_why="الألمانية: die Pandemie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "seuche": dict(day=2, de="die Seuche", article="die", gender="die", plural="die Seuchen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Seuchen (علامة -n!).",
    ar=["الوباء (الخطير!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["seuche"],
    kollocation=("die Seuche haben", "يملك الوباء", "haben"),
    sample=("Die Seuche ist schwer.", "الوباء صعب."),
    gap=("Die ___ ist schwer. (الوباء!)", "Seuche"),
    hunt=("~~der Seuche ist schwer~~", "Die Seuche ist schwer"),
    hunt_why="الألمانية: die Seuche (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "virus": dict(day=2, de="das Virus", article="das", gender="das", plural="die Viren",
    pluralRuleNote="محايد (das!) وجمعه die Viren (لاتيني خاص!).",
    ar=["الفيروس"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["virus"],
    kollocation=("das Virus haben", "يملك الفيروس", "haben"),
    sample=("Das Virus ist schwer.", "الفيروس صعب."),
    gap=("Das ___ ist schwer. (الفيروس!)", "Virus"),
    hunt=("~~der Virus ist schwer~~", "Das Virus ist schwer"),
    hunt_why="الألمانية: das Virus (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "bakterium": dict(day=2, de="das Bakterium", article="das", gender="das", plural="die Bakterien",
    pluralRuleNote="محايد (das!) وجمعه die Bakterien (لاتيني خاص!).",
    ar=["البكتيريا"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bakterie"],
    kollocation=("das Bakterium haben", "يملك البكتيريا", "haben"),
    sample=("Das Bakterium ist klein.", "البكتيريا صغيرة."),
    gap=("Das ___ ist klein. (البكتيريا!)", "Bakterium"),
    hunt=("~~der Bakterium ist klein~~", "Das Bakterium ist klein"),
    hunt_why="الألمانية: das Bakterium (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "entzuendung": dict(day=2, de="die Entzündung", article="die", gender="die", plural="die Entzündungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Entzündungen (علامة -n!).",
    ar=["الالتهاب"], wordClass="noun", phoneticRisks=["z", "umlaut-u", "ng-velar"], grammarRisks=["needs-ein"], wordFamily=["entzuenden"],
    kollocation=("die Entzündung haben", "يملك الالتهاب", "haben"),
    sample=("Die Entzündung ist schwer.", "الالتهاب صعب."),
    gap=("Die ___ ist schwer. (الالتهاب!)", "Entzündung"),
    hunt=("~~der Entzündung ist schwer~~", "Die Entzündung ist schwer"),
    hunt_why="الألمانية: die Entzündung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "blutung": dict(day=2, de="die Blutung", article="die", gender="die", plural="die Blutungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Blutungen (علامة -n!).",
    ar=["النزيف"], wordClass="noun", phoneticRisks=["ng-velar"], grammarRisks=["needs-ein"], wordFamily=["bluten"],
    kollocation=("die Blutung haben", "يملك النزيف", "haben"),
    sample=("Die Blutung ist schwer.", "النزيف صعب."),
    gap=("Die ___ ist schwer. (النزيف!)", "Blutung"),
    hunt=("~~der Blutung ist schwer~~", "Die Blutung ist schwer"),
    hunt_why="الألمانية: die Blutung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "krebs": dict(day=2, de="der Krebs", article="der", gender="der", plural="die Krebsarten",
    pluralRuleNote="مذكّر (der!) وجمعه die Krebsarten (كلمة خاصة!).",
    ar=["السرطان (المرض!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["krebs"],
    kollocation=("der Krebs haben", "يملك السرطان", "haben"),
    sample=("Der Krebs ist schwer.", "السرطان صعب."),
    gap=("Der ___ ist schwer. (السرطان!)", "Krebs"),
    hunt=("~~der Krebs ist schwer~~", "Der Krebs ist schwer"),
    hunt_why="الألمانية: der Krebs (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "tumor": dict(day=2, de="der Tumor", article="der", gender="der", plural="die Tumore",
    pluralRuleNote="مذكّر (der!) وجمعه die Tumore (علامة -e!).",
    ar=["الورم"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["tumor"],
    kollocation=("der Tumor haben", "يملك الورم", "haben"),
    sample=("Der Tumor ist schwer.", "الورم صعب."),
    gap=("Der ___ ist schwer. (الورم!)", "Tumor"),
    hunt=("~~der Tumor ist schwer~~", "Der Tumor ist schwer"),
    hunt_why="الألمانية: der Tumor (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "diabetes": dict(day=2, de="der Diabetes", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Diabetes.",
    ar=["مرض السكري"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["diabetes"],
    kollocation=("der Diabetes haben", "يملك مرض السكري", "haben"),
    sample=("Der Diabetes ist schwer.", "مرض السكري صعب."),
    gap=("Der ___ ist schwer. (مرض السكري!)", "Diabetes"),
    hunt=("~~der Diabetes ist schwer~~", "Der Diabetes ist schwer"),
    hunt_why="الألمانية: der Diabetes (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "schmerzhaft": dict(day=2, de="schmerzhaft", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (schmerzhaft) — بلا جمع.",
    ar=["مؤلم (موجع!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["schmerz"],
    sample=("Die Wunde ist schmerzhaft.", "الجرح مؤلم."),
    gap=("Die Wunde ist ___. (مؤلم!)", "schmerzhaft"),
    hunt=("~~Die Wunde schmerzhaft ist~~", "Die Wunde ist schmerzhaft"),
    hunt_why="الصفة schmerzhaft تأتي بعد ist مباشرة! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 3: Ernährung und Stoffwechsel (+15) ═══
  "mineralstoff": dict(day=3, de="der Mineralstoff", article="der", gender="der", plural="die Mineralstoffe",
    pluralRuleNote="مذكّر (der!) وجمعه die Mineralstoffe (علامة -e!).",
    ar=["المعدن (الغذائي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["mineral"],
    kollocation=("der Mineralstoff haben", "يملك المعدن", "haben"),
    sample=("Der Mineralstoff ist wichtig.", "المعدن مهم."),
    gap=("Der ___ ist wichtig. (المعدن!)", "Mineralstoff"),
    hunt=("~~der Mineralstoff ist wichtig~~", "Der Mineralstoff ist wichtig"),
    hunt_why="الألمانية: der Mineralstoff (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "ballaststoff": dict(day=3, de="der Ballaststoff", article="der", gender="der", plural="die Ballaststoffe",
    pluralRuleNote="مذكّر (der!) وجمعه die Ballaststoffe (علامة -e!).",
    ar=["الألياف (الغذائية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["ballast"],
    kollocation=("der Ballaststoff haben", "يملك الألياف", "haben"),
    sample=("Der Ballaststoff ist wichtig.", "الألياف مهمة."),
    gap=("Der ___ ist wichtig. (الألياف!)", "Ballaststoff"),
    hunt=("~~der Ballaststoff ist wichtig~~", "Der Ballaststoff ist wichtig"),
    hunt_why="الألمانية: der Ballaststoff (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "eiweiss": dict(day=3, de="das Eiweiß", article="das", gender="das", plural="die Eiweiße",
    pluralRuleNote="محايد (das!) وجمعه die Eiweiße (علامة -e!).",
    ar=["البروتين (البياض!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["eiweiss"],
    kollocation=("das Eiweiß haben", "يملك البروتين", "haben"),
    sample=("Das Eiweiß ist wichtig.", "البروتين مهم."),
    gap=("Das ___ ist wichtig. (البروتين!)", "Eiweiß"),
    hunt=("~~der Eiweiß ist wichtig~~", "Das Eiweiß ist wichtig"),
    hunt_why="الألمانية: das Eiweiß (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "protein": dict(day=3, de="das Protein", article="das", gender="das", plural="die Proteine",
    pluralRuleNote="محايد (das!) وجمعه die Proteine (علامة -e!).",
    ar=["البروتين (الجزيء!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["protein"],
    kollocation=("das Protein haben", "يملك البروتين", "haben"),
    sample=("Das Protein ist wichtig.", "البروتين مهم."),
    gap=("Das ___ ist wichtig. (البروتين!)", "Protein"),
    hunt=("~~der Protein ist wichtig~~", "Das Protein ist wichtig"),
    hunt_why="الألمانية: das Protein (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kohlenhydrat": dict(day=3, de="das Kohlenhydrat", article="das", gender="das", plural="die Kohlenhydrate",
    pluralRuleNote="محايد (das!) وجمعه die Kohlenhydrate (علامة -e!).",
    ar=["الكربوهيدرات"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kohlenhydrat"],
    kollocation=("das Kohlenhydrat haben", "يملك الكربوهيدرات", "haben"),
    sample=("Das Kohlenhydrat ist wichtig.", "الكربوهيدرات مهمة."),
    gap=("Das ___ ist wichtig. (الكربوهيدرات!)", "Kohlenhydrat"),
    hunt=("~~der Kohlenhydrat ist wichtig~~", "Das Kohlenhydrat ist wichtig"),
    hunt_why="الألمانية: das Kohlenhydrat (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kalorie": dict(day=3, de="die Kalorie", article="die", gender="die", plural="die Kalorien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Kalorien (علامة -n!).",
    ar=["السعر الحراري"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kalorie"],
    kollocation=("die Kalorie haben", "يملك السعر الحراري", "haben"),
    sample=("Die Kalorie ist hoch.", "السعر الحراري مرتفع."),
    gap=("Die ___ ist hoch. (السعر الحراري!)", "Kalorie"),
    hunt=("~~der Kalorie ist hoch~~", "Die Kalorie ist hoch"),
    hunt_why="الألمانية: die Kalorie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "verdauung": dict(day=3, de="die Verdauung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Verdauung.",
    ar=["الهضم"], wordClass="noun", phoneticRisks=["v-f", "ng-velar"], grammarRisks=["needs-ein"], wordFamily=["verdauen"],
    kollocation=("die Verdauung haben", "يملك الهضم", "haben"),
    sample=("Die Verdauung ist wichtig.", "الهضم مهم."),
    gap=("Die ___ ist wichtig. (الهضم!)", "Verdauung"),
    hunt=("~~der Verdauung ist wichtig~~", "Die Verdauung ist wichtig"),
    hunt_why="الألمانية: die Verdauung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "stoffwechsel": dict(day=3, de="der Stoffwechsel", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Stoffwechsel.",
    ar=["الأيض (الاستقلاب!)"], wordClass="noun", phoneticRisks=["sp-st-initial"], grammarRisks=["needs-ein"], wordFamily=["stoff"],
    kollocation=("der Stoffwechsel haben", "يملك الأيض", "haben"),
    sample=("Der Stoffwechsel ist wichtig.", "الأيض مهم."),
    gap=("Der ___ ist wichtig. (الأيض!)", "Stoffwechsel"),
    hunt=("~~der Stoffwechsel ist wichtig~~", "Der Stoffwechsel ist wichtig"),
    hunt_why="الألمانية: der Stoffwechsel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "allergie": dict(day=3, de="die Allergie", article="die", gender="die", plural="die Allergien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Allergien (علامة -n!).",
    ar=["الحساسية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["allergie"],
    kollocation=("die Allergie haben", "يملك الحساسية", "haben"),
    sample=("Die Allergie ist schwer.", "الحساسية صعبة."),
    gap=("Die ___ ist schwer. (الحساسية!)", "Allergie"),
    hunt=("~~der Allergie ist schwer~~", "Die Allergie ist schwer"),
    hunt_why="الألمانية: die Allergie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "unvertraeglichkeit": dict(day=3, de="die Unverträglichkeit", article="die", gender="die", plural="die Unverträglichkeiten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Unverträglichkeiten (علامة -n!).",
    ar=["عدم التحمل (الحساسية الغذائية!)"], wordClass="noun", phoneticRisks=["v-f", "umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["vertragen"],
    kollocation=("die Unverträglichkeit haben", "يملك عدم التحمل", "haben"),
    sample=("Die Unverträglichkeit ist schwer.", "عدم التحمل صعب."),
    gap=("Die ___ ist schwer. (عدم التحمل!)", "Unverträglichkeit"),
    hunt=("~~der Unverträglichkeit ist schwer~~", "Die Unverträglichkeit ist schwer"),
    hunt_why="الألمانية: die Unverträglichkeit (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "anaemie": dict(day=3, de="die Anämie", article="die", gender="die", plural="die Anämien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Anämien (علامة -n!).",
    ar=["فقر الدم"], wordClass="noun", phoneticRisks=["umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["anaemie"],
    kollocation=("die Anämie haben", "يملك فقر الدم", "haben"),
    sample=("Die Anämie ist schwer.", "فقر الدم صعب."),
    gap=("Die ___ ist schwer. (فقر الدم!)", "Anämie"),
    hunt=("~~der Anämie ist schwer~~", "Die Anämie ist schwer"),
    hunt_why="الألمانية: die Anämie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schilddruese": dict(day=3, de="die Schilddrüse", article="die", gender="die", plural="die Schilddrüsen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Schilddrüsen (علامة -n!).",
    ar=["الدرقية (الغدة!)"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["druese"],
    kollocation=("die Schilddrüse haben", "يملك الدرقية", "haben"),
    sample=("Die Schilddrüse ist wichtig.", "الدرقية مهمة."),
    gap=("Die ___ ist wichtig. (الدرقية!)", "Schilddrüse"),
    hunt=("~~der Schilddrüse ist wichtig~~", "Die Schilddrüse ist wichtig"),
    hunt_why="الألمانية: die Schilddrüse (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "druese": dict(day=3, de="die Drüse", article="die", gender="die", plural="die Drüsen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Drüsen (علامة -n!).",
    ar=["الغدة"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["druese"],
    kollocation=("die Drüse haben", "يملك الغدة", "haben"),
    sample=("Die Drüse ist wichtig.", "الغدة مهمة."),
    gap=("Die ___ ist wichtig. (الغدة!)", "Drüse"),
    hunt=("~~der Drüse ist wichtig~~", "Die Drüse ist wichtig"),
    hunt_why="الألمانية: die Drüse (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gallenblase": dict(day=3, de="die Gallenblase", article="die", gender="die", plural="die Gallenblasen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Gallenblasen (علامة -n!).",
    ar=["المرارة"], wordClass="noun", phoneticRisks=["double-consonant"], grammarRisks=["needs-ein"], wordFamily=["blase"],
    kollocation=("die Gallenblase haben", "يملك المرارة", "haben"),
    sample=("Die Gallenblase ist wichtig.", "المرارة مهمة."),
    gap=("Die ___ ist wichtig. (المرارة!)", "Gallenblase"),
    hunt=("~~der Gallenblase ist wichtig~~", "Die Gallenblase ist wichtig"),
    hunt_why="الألمانية: die Gallenblase (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "allergisch": dict(day=3, de="allergisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (allergisch) — بلا جمع.",
    ar=["حسّاس (مصاب بالحساسية!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["allergie"],
    sample=("Der Mann ist allergisch.", "الرجل حسّاس."),
    gap=("Der Mann ist ___. (حسّاس!)", "allergisch"),
    hunt=("~~Der Mann allergisch ist~~", "Der Mann ist allergisch"),
    hunt_why="الصفة allergisch تأتي بعد ist مباشرة! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 4: Körper und Notfall (+15) ═══
  "atmung": dict(day=4, de="die Atmung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Atmung.",
    ar=["التنفس"], wordClass="noun", phoneticRisks=["ng-velar"], grammarRisks=["needs-ein"], wordFamily=["atmen"],
    kollocation=("die Atmung haben", "يملك التنفس", "haben"),
    sample=("Die Atmung ist wichtig.", "التنفس مهم."),
    gap=("Die ___ ist wichtig. (التنفس!)", "Atmung"),
    hunt=("~~der Atmung ist wichtig~~", "Die Atmung ist wichtig"),
    hunt_why="الألمانية: die Atmung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "lunge": dict(day=4, de="die Lunge", article="die", gender="die", plural="die Lungen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Lungen (علامة -n!).",
    ar=["الرئة"], wordClass="noun", phoneticRisks=["ng-velar"], grammarRisks=["needs-ein"], wordFamily=["lunge"],
    kollocation=("die Lunge haben", "يملك الرئة", "haben"),
    sample=("Die Lunge ist wichtig.", "الرئة مهمة."),
    gap=("Die ___ ist wichtig. (الرئة!)", "Lunge"),
    hunt=("~~der Lunge ist wichtig~~", "Die Lunge ist wichtig"),
    hunt_why="الألمانية: die Lunge (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "niere": dict(day=4, de="die Niere", article="die", gender="die", plural="die Nieren",
    pluralRuleNote="مؤنثة (die!) وجمعها die Nieren (علامة -n!).",
    ar=["الكلية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["niere"],
    kollocation=("die Niere haben", "يملك الكلية", "haben"),
    sample=("Die Niere ist wichtig.", "الكلية مهمة."),
    gap=("Die ___ ist wichtig. (الكلية!)", "Niere"),
    hunt=("~~der Niere ist wichtig~~", "Die Niere ist wichtig"),
    hunt_why="الألمانية: die Niere (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "leber": dict(day=4, de="die Leber", article="die", gender="die", plural="die Lebern",
    pluralRuleNote="مؤنثة (die!) وجمعها die Lebern (علامة -n!).",
    ar=["الكبد"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["leber"],
    kollocation=("die Leber haben", "يملك الكبد", "haben"),
    sample=("Die Leber ist wichtig.", "الكبد مهم."),
    gap=("Die ___ ist wichtig. (الكبد!)", "Leber"),
    hunt=("~~der Leber ist wichtig~~", "Die Leber ist wichtig"),
    hunt_why="الألمانية: die Leber (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "darm": dict(day=4, de="der Darm", article="der", gender="der", plural="die Därme",
    pluralRuleNote="مذكّر (der!) وجمعه die Därme (umlaut + e!).",
    ar=["الأمعاء"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["darm"],
    kollocation=("der Darm haben", "يملك الأمعاء", "haben"),
    sample=("Der Darm ist wichtig.", "الأمعاء مهمة."),
    gap=("Der ___ ist wichtig. (الأمعاء!)", "Darm"),
    hunt=("~~der Darm ist wichtig~~", "Der Darm ist wichtig"),
    hunt_why="الألمانية: der Darm (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "wirbelsaeule": dict(day=4, de="die Wirbelsäule", article="die", gender="die", plural="die Wirbelsäulen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Wirbelsäulen (علامة -n!).",
    ar=["العمود الفقري"], wordClass="noun", phoneticRisks=["umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["wirbel"],
    kollocation=("die Wirbelsäule haben", "يملك العمود الفقري", "haben"),
    sample=("Die Wirbelsäule ist wichtig.", "العمود الفقري مهم."),
    gap=("Die ___ ist wichtig. (العمود الفقري!)", "Wirbelsäule"),
    hunt=("~~der Wirbelsäule ist wichtig~~", "Die Wirbelsäule ist wichtig"),
    hunt_why="الألمانية: die Wirbelsäule (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gelenk": dict(day=4, de="das Gelenk", article="das", gender="das", plural="die Gelenke",
    pluralRuleNote="محايد (das!) وجمعه die Gelenke (علامة -e!).",
    ar=["المفصل"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["gelenk"],
    kollocation=("das Gelenk haben", "يملك المفصل", "haben"),
    sample=("Das Gelenk ist frei.", "المفصل حر."),
    gap=("Das ___ ist frei. (المفصل!)", "Gelenk"),
    hunt=("~~der Gelenk ist frei~~", "Das Gelenk ist frei"),
    hunt_why="الألمانية: das Gelenk (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "sehne": dict(day=4, de="die Sehne", article="die", gender="die", plural="die Sehnen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Sehnen (علامة -n!).",
    ar=["الوتر"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["sehne"],
    kollocation=("die Sehne haben", "يملك الوتر", "haben"),
    sample=("Die Sehne ist wichtig.", "الوتر مهم."),
    gap=("Die ___ ist wichtig. (الوتر!)", "Sehne"),
    hunt=("~~der Sehne ist wichtig~~", "Die Sehne ist wichtig"),
    hunt_why="الألمانية: die Sehne (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "verband": dict(day=4, de="der Verband", article="der", gender="der", plural="die Verbände",
    pluralRuleNote="مذكّر (der!) وجمعه die Verbände (umlaut + e!).",
    ar=["الضمادة (الضماد!)"], wordClass="noun", phoneticRisks=["v-f", "auslaut-d"], grammarRisks=["needs-ein"], wordFamily=["verbinden"],
    kollocation=("der Verband haben", "يملك الضمادة", "haben"),
    sample=("Der Verband ist wichtig.", "الضمادة مهمة."),
    gap=("Der ___ ist wichtig. (الضمادة!)", "Verband"),
    hunt=("~~der Verband ist wichtig~~", "Der Verband ist wichtig"),
    hunt_why="الألمانية: der Verband (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "bandage": dict(day=4, de="die Bandage", article="die", gender="die", plural="die Bandagen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Bandagen (علامة -n!).",
    ar=["الضمادة (المرنة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bandage"],
    kollocation=("die Bandage haben", "يملك الضمادة", "haben"),
    sample=("Die Bandage ist wichtig.", "الضمادة مهمة."),
    gap=("Die ___ ist wichtig. (الضمادة!)", "Bandage"),
    hunt=("~~der Bandage ist wichtig~~", "Die Bandage ist wichtig"),
    hunt_why="الألمانية: die Bandage (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "narkose": dict(day=4, de="die Narkose", article="die", gender="die", plural="die Narkosen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Narkosen (علامة -n!).",
    ar=["التخدير"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["narkose"],
    kollocation=("die Narkose haben", "يملك التخدير", "haben"),
    sample=("Die Narkose ist wichtig.", "التخدير مهم."),
    gap=("Die ___ ist wichtig. (التخدير!)", "Narkose"),
    hunt=("~~der Narkose ist wichtig~~", "Die Narkose ist wichtig"),
    hunt_why="الألمانية: die Narkose (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "intensivstation": dict(day=4, de="die Intensivstation", article="die", gender="die", plural="die Intensivstationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Intensivstationen (علامة -n!).",
    ar=["العناية المركزة"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["station"],
    kollocation=("die Intensivstation haben", "يملك العناية المركزة", "haben"),
    sample=("Die Intensivstation ist wichtig.", "العناية المركزة مهمة."),
    gap=("Die ___ ist wichtig. (العناية المركزة!)", "Intensivstation"),
    hunt=("~~der Intensivstation ist wichtig~~", "Die Intensivstation ist wichtig"),
    hunt_why="الألمانية: die Intensivstation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "beatmung": dict(day=4, de="die Beatmung", article="die", gender="die", plural="die Beatmungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Beatmungen (علامة -n!).",
    ar=["التنفس الصناعي"], wordClass="noun", phoneticRisks=["ng-velar"], grammarRisks=["needs-ein"], wordFamily=["beatmen"],
    kollocation=("die Beatmung haben", "يملك التنفس الصناعي", "haben"),
    sample=("Die Beatmung ist wichtig.", "التنفس الصناعي مهم."),
    gap=("Die ___ ist wichtig. (التنفس الصناعي!)", "Beatmung"),
    hunt=("~~der Beatmung ist wichtig~~", "Die Beatmung ist wichtig"),
    hunt_why="الألمانية: die Beatmung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "notarzt": dict(day=4, de="der Notarzt", article="der", gender="der", plural="die Notärzte",
    pluralRuleNote="مذكّر (der!) وجمعه die Notärzte (umlaut + e!).",
    ar=["طبيب الطوارئ"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["arzt"],
    kollocation=("der Notarzt sein", "يكون طبيب الطوارئ", "sein"),
    sample=("Der Notarzt ist da.", "طبيب الطوارئ موجود."),
    gap=("Der ___ ist da. (طبيب الطوارئ!)", "Notarzt"),
    hunt=("~~der Notarzt ist da~~", "Der Notarzt ist da"),
    hunt_why="الألمانية: der Notarzt (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "sanitaeter": dict(day=4, de="der Sanitäter", article="der", gender="der", plural="die Sanitäter",
    pluralRuleNote="مذكّر (der!) وجمعه die Sanitäter (علامة «-» = مطابق!).",
    ar=["المسعف"], wordClass="noun", phoneticRisks=["umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["sanitaet"],
    kollocation=("der Sanitäter sein", "يكون المسعف", "sein"),
    sample=("Der Sanitäter ist da.", "المسعف موجود."),
    gap=("Der ___ ist da. (المسعف!)", "Sanitäter"),
    hunt=("~~der Sanitäter ist da~~", "Der Sanitäter ist da"),
    hunt_why="الألمانية: der Sanitäter (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 5: Psyche (+15: 12 اسماً + صفّان + فعل!) ═══
  "seele": dict(day=5, de="die Seele", article="die", gender="die", plural="die Seelen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Seelen (علامة -n!).",
    ar=["النفس (الروح!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["seelisch"],
    kollocation=("die Seele haben", "يملك النفس", "haben"),
    sample=("Die Seele ist wichtig.", "النفس مهمة."),
    gap=("Die ___ ist wichtig. (النفس!)", "Seele"),
    hunt=("~~der Seele ist wichtig~~", "Die Seele ist wichtig"),
    hunt_why="الألمانية: die Seele (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "depression": dict(day=5, de="die Depression", article="die", gender="die", plural="die Depressionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Depressionen (علامة -n!).",
    ar=["الاكتئاب"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["depressiv"],
    kollocation=("die Depression haben", "يملك الاكتئاب", "haben"),
    sample=("Die Depression ist schwer.", "الاكتئاب صعب."),
    gap=("Die ___ ist schwer. (الاكتئاب!)", "Depression"),
    hunt=("~~der Depression ist schwer~~", "Die Depression ist schwer"),
    hunt_why="الألمانية: die Depression (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "burnout": dict(day=5, de="das Burnout", article="das", gender="das", plural="die Burnouts",
    pluralRuleNote="محايد (das!) وجمعه die Burnouts (علامة -s!).",
    ar=["الإحتراق النفسي (الإنهاك!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["burnout"],
    kollocation=("das Burnout haben", "يملك الإنهاك", "haben"),
    sample=("Das Burnout ist schwer.", "الإنهاك صعب."),
    gap=("Das ___ ist schwer. (الإنهاك!)", "Burnout"),
    hunt=("~~der Burnout ist schwer~~", "Das Burnout ist schwer"),
    hunt_why="الألمانية: das Burnout (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wohlbefinden": dict(day=5, de="das Wohlbefinden", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Wohlbefinden.",
    ar=["الرفاهية (الراحة النفسية!)"], wordClass="noun", phoneticRisks=["v-f", "double-consonant"], grammarRisks=["needs-ein"], wordFamily=["wohl"],
    kollocation=("das Wohlbefinden haben", "يملك الراحة النفسية", "haben"),
    sample=("Das Wohlbefinden ist wichtig.", "الراحة النفسية مهمة."),
    gap=("Das ___ ist wichtig. (الراحة النفسية!)", "Wohlbefinden"),
    hunt=("~~der Wohlbefinden ist wichtig~~", "Das Wohlbefinden ist wichtig"),
    hunt_why="الألمانية: das Wohlbefinden (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schlafstoerung": dict(day=5, de="die Schlafstörung", article="die", gender="die", plural="die Schlafstörungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Schlafstörungen (علامة -n!).",
    ar=["اضطراب النوم"], wordClass="noun", phoneticRisks=["umlaut-o", "ng-velar"], grammarRisks=["needs-ein"], wordFamily=["schlafen"],
    kollocation=("die Schlafstörung haben", "يملك اضطراب النوم", "haben"),
    sample=("Die Schlafstörung ist schwer.", "اضطراب النوم صعب."),
    gap=("Die ___ ist schwer. (اضطراب النوم!)", "Schlafstörung"),
    hunt=("~~der Schlafstörung ist schwer~~", "Die Schlafstörung ist schwer"),
    hunt_why="الألمانية: die Schlafstörung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gemuet": dict(day=5, de="das Gemüt", article="das", gender="das", plural="die Gemüter",
    pluralRuleNote="محايد (das!) وجمعه die Gemüter (umlaut + er!).",
    ar=["المزاج (النفس!)"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["gemuetlich"],
    kollocation=("das Gemüt haben", "يملك المزاج", "haben"),
    sample=("Das Gemüt ist wichtig.", "المزاج مهم."),
    gap=("Das ___ ist wichtig. (المزاج!)", "Gemüt"),
    hunt=("~~der Gemüt ist wichtig~~", "Das Gemüt ist wichtig"),
    hunt_why="الألمانية: das Gemüt (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "psychotherapie": dict(day=5, de="die Psychotherapie", article="die", gender="die", plural="die Psychotherapien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Psychotherapien (علامة -n!).",
    ar=["العلاج النفسي"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["therapie"],
    kollocation=("die Psychotherapie machen", "يقوم بالعلاج النفسي", "machen"),
    sample=("Die Psychotherapie ist wichtig.", "العلاج النفسي مهم."),
    gap=("Die ___ ist wichtig. (العلاج النفسي!)", "Psychotherapie"),
    hunt=("~~der Psychotherapie ist wichtig~~", "Die Psychotherapie ist wichtig"),
    hunt_why="الألمانية: die Psychotherapie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "therapeut": dict(day=5, de="der Therapeut", article="der", gender="der", plural="die Therapeuten",
    pluralRuleNote="مذكّر (der!) وجمعه die Therapeuten (علامة -en! — n-Deklination!).",
    ar=["المعالج (النفسي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["therapie"],
    kollocation=("der Therapeut sein", "يكون المعالج", "sein"),
    sample=("Der Therapeut ist da.", "المعالج موجود."),
    gap=("Der ___ ist da. (المعالج!)", "Therapeut"),
    hunt=("~~der Therapeut ist da~~", "Der Therapeut ist da"),
    hunt_why="الألمانية: der Therapeut (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "psychologe": dict(day=5, de="der Psychologe", article="der", gender="der", plural="die Psychologen",
    pluralRuleNote="مذكّر (der!) وجمعه die Psychologen (علامة -n! — n-Deklination!).",
    ar=["عالم النفس"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["psyche"],
    kollocation=("der Psychologe sein", "يكون عالم النفس", "sein"),
    sample=("Der Psychologe ist da.", "عالم النفس موجود."),
    gap=("Der ___ ist da. (عالم النفس!)", "Psychologe"),
    hunt=("~~der Psychologe ist da~~", "Der Psychologe ist da"),
    hunt_why="الألمانية: der Psychologe (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "uebergewicht": dict(day=5, de="das Übergewicht", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Übergewicht.",
    ar=["السمنة (الوزن الزائد!)"], wordClass="noun", phoneticRisks=["umlaut-u", "w-v"], grammarRisks=["needs-ein"], wordFamily=["gewicht"],
    kollocation=("das Übergewicht haben", "يملك السمنة", "haben"),
    sample=("Das Übergewicht ist schwer.", "السمنة صعبة."),
    gap=("Das ___ ist schwer. (السمنة!)", "Übergewicht"),
    hunt=("~~der Übergewicht ist schwer~~", "Das Übergewicht ist schwer"),
    hunt_why="الألمانية: das Übergewicht (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "fitness": dict(day=5, de="die Fitness", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Fitness.",
    ar=["اللياقة (البدنية!)"], wordClass="noun", phoneticRisks=["double-consonant"], grammarRisks=["needs-ein"], wordFamily=["fit"],
    kollocation=("die Fitness haben", "يملك اللياقة", "haben"),
    sample=("Die Fitness ist wichtig.", "اللياقة مهمة."),
    gap=("Die ___ ist wichtig. (اللياقة!)", "Fitness"),
    hunt=("~~der Fitness ist wichtig~~", "Die Fitness ist wichtig"),
    hunt_why="الألمانية: die Fitness (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "blutdruck": dict(day=5, de="der Blutdruck", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Blutdruck.",
    ar=["ضغط الدم"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["blut"],
    kollocation=("der Blutdruck haben", "يملك ضغط الدم", "haben"),
    sample=("Der Blutdruck ist wichtig.", "ضغط الدم مهم."),
    gap=("Der ___ ist wichtig. (ضغط الدم!)", "Blutdruck"),
    hunt=("~~der Blutdruck ist wichtig~~", "Der Blutdruck ist wichtig"),
    hunt_why="الألمانية: der Blutdruck (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "psychisch": dict(day=5, de="psychisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (psychisch) — بلا جمع.",
    ar=["نفسي (متعلق بال psyche!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["psyche"],
    sample=("Das Problem ist psychisch.", "المشكلة نفسية."),
    gap=("Das Problem ist ___. (نفسي!)", "psychisch"),
    hunt=("~~Das Problem psychisch ist~~", "Das Problem ist psychisch"),
    hunt_why="الصفة psychisch تأتي بعد ist مباشرة! (خريطة التداخل 10-ي!)"),
  "depressiv": dict(day=5, de="depressiv", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (depressiv) — بلا جمع.",
    ar=["مكتئب (حزين!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["depression"],
    sample=("Der Mann ist depressiv.", "الرجل مكتئب."),
    gap=("Der Mann ist ___. (مكتئب!)", "depressiv"),
    hunt=("~~Der Mann depressiv ist~~", "Der Mann ist depressiv"),
    hunt_why="الصفة depressiv تأتي بعد ist مباشرة! (خريطة التداخل 10-ي!)"),
  "einschlafen": dict(day=5, de="einschlafen", article=None, gender=None, plural=None,
    pluralRuleNote="فعل منفصل (einschlafen!) — بلا جمع.",
    ar=["يغط في النوم (ينام!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["schlafen"],
    forms={"praesens3s": "schläft ein", "praeteritum": "schlief ein", "perfekt": "ist eingeschlafen"},
    sample=("Ich möchte einschlafen.", "أريد أن أغط في النوم."),
    gap=("Ich möchte ___. (أغط في النوم!)", "einschlafen"),
    hunt=("~~Ich möchte einschlafe~~", "Ich möchte einschlafen"),
    hunt_why="بعد möchte يأتي الفعل بال مصدر! «möchte einschlafen»! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 6: Hygiene und Impfung (+3) ═══
  "schutzmaske": dict(day=6, de="die Schutzmaske", article="die", gender="die", plural="die Schutzmasken",
    pluralRuleNote="مؤنثة (die!) وجمعها die Schutzmasken (علامة -n!).",
    ar=["كمامة الحماية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["maske"],
    kollocation=("die Schutzmaske tragen", "يرتدي كمامة الحماية", "tragen"),
    sample=("Die Schutzmaske ist wichtig.", "كمامة الحماية مهمة."),
    gap=("Die ___ ist wichtig. (كمامة الحماية!)", "Schutzmaske"),
    hunt=("~~der Schutzmaske ist wichtig~~", "Die Schutzmaske ist wichtig"),
    hunt_why="الألمانية: die Schutzmaske (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "maske": dict(day=6, de="die Maske", article="die", gender="die", plural="die Masken",
    pluralRuleNote="مؤنثة (die!) وجمعها die Masken (علامة -n!).",
    ar=["القناع (الكمامة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["maske"],
    kollocation=("die Maske tragen", "يرتدي القناع", "tragen"),
    sample=("Die Maske ist neu.", "القناع جديد."),
    gap=("Die ___ ist neu. (القناع!)", "Maske"),
    hunt=("~~der Maske ist neu~~", "Die Maske ist neu"),
    hunt_why="الألمانية: die Maske (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "impfen": dict(day=6, de="impfen", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (impfen) — بلا جمع.",
    ar=["يُلقّح (يُحصّن!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["impfung"],
    forms={"praesens3s": "impft", "praeteritum": "impfte", "perfekt": "hat geimpft"},
    sample=("Der Arzt impft.", "الطبيب يُلقّح."),
    gap=("Der Arzt ___. (يُلقّح!)", "impft"),
    hunt=("~~Der Arzt impfen~~", "Der Arzt impft"),
    hunt_why="الفعل مع der Arzt (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
}

if __name__ == "__main__":
    import sys
    build_words(None)
    patch_lessons()
    build_audio()
    print("DONE")
