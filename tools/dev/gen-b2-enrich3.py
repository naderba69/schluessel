# -*- coding: utf-8 -*-
"""D612 · توسعة المحتوى B2 — b2-u3 «Technik und Bildung» (3→18/6 = +78!) · RUN ONCE!"""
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
        day = f"b2-u3-d{w['day']}"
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
        doc["unit"] = 3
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
        lid = f"b2-u3-d{day}"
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
                "textDe": text, "priority": "P2", "lessonRefs": [f"b2-u3-d{w['day']}"], **m,
            })
            added += 1
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"word audio: +{added} (القديم لم يُمس)")


THEMA = "Technik und Bildung"

SPEAK_MODEL = {
    1: ["Heute haben wir viele neue Wörter zur Ausbildung: Dozent, Master und Bachelor.",
        "Der Dozent ist wichtig. Der Master ist gut. Die Ausbildung ist wichtig."],
    2: ["Heute haben wir viele neue Wörter zum Lernen: Lehrbuch, Kreide und Lehren.",
        "Das Lehrbuch ist wichtig. Die Kreide ist weiß. Das Lernen ist gut."],
    3: ["Heute haben wir viele neue Wörter zur Technik: Werkzeug, Schraube und Funktion.",
        "Das Werkzeug ist wichtig. Die Schraube ist klein. Die Funktion ist gut."],
    4: ["Heute haben wir viele neue Wörter zur modernen Welt: Software, Server und Smartphone.",
        "Die Software ist wichtig. Das Smartphone ist klein. Der Server ist wichtig."],
    5: ["Heute haben wir viele neue Wörter zur Schule und Forschung: Forscher, Labor und Klassenzimmer.",
        "Der Forscher ist wichtig. Das Labor ist groß. Das Klassenzimmer ist klein."],
    6: ["Heute haben wir drei neue Wörter: geistig, Lehrmaterial und Hochschulreife.",
        "Das Lehrmaterial ist wichtig. Der Mensch ist geistig aktiv. Die Hochschulreife ist gut."],
}

CRITERIA_FIX = {
    f"b2-u3-d{d}": [("كلمات اليوم الثلاث كلها", "كلمات اليوم الثمانية عشرة كلها")] for d in range(1, 6)
}
CRITERIA_FIX["b2-u3-d6"] = [("كلمات اليوم الثلاث كلها", "كلمات اليوم الست كلها")]

WORDS = {
  # ═══ اليوم 1: Ausbildung und Studium (+15) ═══
  "dozent": dict(day=1, de="der Dozent", article="der", gender="der", plural="die Dozenten",
    pluralRuleNote="مذكّر (der!) وجمعه die Dozenten (علامة -en! — n-Deklination!).",
    ar=["المحاضر (في الجامعة!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["dozentin"],
    kollocation=("der Dozent zeigen", "المحاضر يُظهر", "zeigen"),
    sample=("Der Dozent ist wichtig.", "المحاضر مهم."),
    gap=("Der ___ ist wichtig. (المحاضر!)", "Dozent"),
    hunt=("~~der Dozent ist wichtig~~", "Der Dozent ist wichtig"),
    hunt_why="الألمانية: der Dozent (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "abschlussarbeit": dict(day=1, de="die Abschlussarbeit", article="die", gender="die", plural="die Abschlussarbeiten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Abschlussarbeiten (علامة -n!).",
    ar=["العمل النهائي (رسالة التخرّج!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["abschluss"],
    kollocation=("die Abschlussarbeit schreiben", "يكتب العمل النهائي", "schreiben"),
    sample=("Die Abschlussarbeit ist wichtig.", "العمل النهائي مهم."),
    gap=("Die ___ ist wichtig. (العمل النهائي!)", "Abschlussarbeit"),
    hunt=("~~der Abschlussarbeit ist wichtig~~", "Die Abschlussarbeit ist wichtig"),
    hunt_why="الألمانية: die Abschlussarbeit (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "master": dict(day=1, de="der Master", article="der", gender="der", plural="die Master",
    pluralRuleNote="مذكّر (der!) وجمعه die Master (علامة «-» = مطابق!).",
    ar=["الماجستير"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["studium"],
    kollocation=("der Master haben", "يملك الماجستير", "haben"),
    sample=("Der Master ist gut.", "الماجستير جيد."),
    gap=("Der ___ ist gut. (الماجستير!)", "Master"),
    hunt=("~~der Master ist gut~~", "Der Master ist gut"),
    hunt_why="الألمانية: der Master (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "bachelor": dict(day=1, de="der Bachelor", article="der", gender="der", plural="die Bachelor",
    pluralRuleNote="مذكّر (der!) وجمعه die Bachelor (علامة «-» = مطابق!).",
    ar=["البكالوريوس (الدرجة الأولى!)"], wordClass="noun", phoneticRisks=["ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["studium"],
    kollocation=("der Bachelor haben", "يملك البكالوريوس", "haben"),
    sample=("Der Bachelor ist gut.", "البكالوريوس جيد."),
    gap=("Der ___ ist gut. (البكالوريوس!)", "Bachelor"),
    hunt=("~~der Bachelor ist gut~~", "Der Bachelor ist gut"),
    hunt_why="الألمانية: der Bachelor (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "promotion": dict(day=1, de="die Promotion", article="die", gender="die", plural="die Promotionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Promotionen (علامة -n!).",
    ar=["الدكتوراه (الترقّي العلمي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["promovieren"],
    kollocation=("die Promotion haben", "يملك الدكتوراه", "haben"),
    sample=("Die Promotion ist wichtig.", "الدكتوراه مهمة."),
    gap=("Die ___ ist wichtig. (الدكتوراه!)", "Promotion"),
    hunt=("~~der Promotion ist wichtig~~", "Die Promotion ist wichtig"),
    hunt_why="الألمانية: die Promotion (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "bildungssystem": dict(day=1, de="das Bildungssystem", article="das", gender="das", plural="die Bildungssysteme",
    pluralRuleNote="محايد (das!) وجمعه die Bildungssysteme (علامة -e!).",
    ar=["النظام التعليمي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bildung"],
    kollocation=("das Bildungssystem haben", "يملك النظام التعليمي", "haben"),
    sample=("Das Bildungssystem ist wichtig.", "النظام التعليمي مهم."),
    gap=("Das ___ ist wichtig. (النظام التعليمي!)", "Bildungssystem"),
    hunt=("~~der Bildungssystem ist wichtig~~", "Das Bildungssystem ist wichtig"),
    hunt_why="الألمانية: das Bildungssystem (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schulsystem": dict(day=1, de="das Schulsystem", article="das", gender="das", plural="die Schulsysteme",
    pluralRuleNote="محايد (das!) وجمعه die Schulsysteme (علامة -e!).",
    ar=["نظام المدارس"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("das Schulsystem haben", "يملك نظام المدارس", "haben"),
    sample=("Das Schulsystem ist wichtig.", "نظام المدارس مهم."),
    gap=("Das ___ ist wichtig. (نظام المدارس!)", "Schulsystem"),
    hunt=("~~der Schulsystem ist wichtig~~", "Das Schulsystem ist wichtig"),
    hunt_why="الألمانية: das Schulsystem (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gymnasium": dict(day=1, de="das Gymnasium", article="das", gender="das", plural="die Gymnasien",
    pluralRuleNote="محايد (das!) وجمعه die Gymnasien (علامة -ien!).",
    ar=["الثانوية (المدرسة العليا!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("das Gymnasium besuchen", "يزور الثانوية", "besuchen"),
    sample=("Das Gymnasium ist wichtig.", "الثانوية مهمة."),
    gap=("Das ___ ist wichtig. (الثانوية!)", "Gymnasium"),
    hunt=("~~der Gymnasium ist wichtig~~", "Das Gymnasium ist wichtig"),
    hunt_why="الألمانية: das Gymnasium (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "realschule": dict(day=1, de="die Realschule", article="die", gender="die", plural="die Realschulen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Realschulen (علامة -n!).",
    ar=["المدرسة المتوسطة (الإعدادية!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("die Realschule besuchen", "يزور المدرسة المتوسطة", "besuchen"),
    sample=("Die Realschule ist wichtig.", "المدرسة المتوسطة مهمة."),
    gap=("Die ___ ist wichtig. (المدرسة المتوسطة!)", "Realschule"),
    hunt=("~~der Realschule ist wichtig~~", "Die Realschule ist wichtig"),
    hunt_why="الألمانية: die Realschule (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hauptschule": dict(day=1, de="die Hauptschule", article="die", gender="die", plural="die Hauptschulen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Hauptschulen (علامة -n!).",
    ar=["المدرسة الأساسية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("die Hauptschule besuchen", "يزور المدرسة الأساسية", "besuchen"),
    sample=("Die Hauptschule ist wichtig.", "المدرسة الأساسية مهمة."),
    gap=("Die ___ ist wichtig. (المدرسة الأساسية!)", "Hauptschule"),
    hunt=("~~der Hauptschule ist wichtig~~", "Die Hauptschule ist wichtig"),
    hunt_why="الألمانية: die Hauptschule (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "berufsschule": dict(day=1, de="die Berufsschule", article="die", gender="die", plural="die Berufsschulen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Berufsschulen (علامة -n!).",
    ar=["مدرسة المهن (التكوين المهني!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["beruf"],
    kollocation=("die Berufsschule besuchen", "يزور مدرسة المهن", "besuchen"),
    sample=("Die Berufsschule ist wichtig.", "مدرسة المهن مهمة."),
    gap=("Die ___ ist wichtig. (مدرسة المهن!)", "Berufsschule"),
    hunt=("~~der Berufsschule ist wichtig~~", "Die Berufsschule ist wichtig"),
    hunt_why="الألمانية: die Berufsschule (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "fernstudium": dict(day=1, de="das Fernstudium", article="das", gender="das", plural="die Fernstudien",
    pluralRuleNote="محايد (das!) وجمعه die Fernstudien (علامة -ien!).",
    ar=["الدراسة عن بعد"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["studium"],
    kollocation=("das Fernstudium machen", "يقوم بالدراسة عن بعد", "machen"),
    sample=("Das Fernstudium ist gut.", "الدراسة عن بعد جيدة."),
    gap=("Das ___ ist gut. (الدراسة عن بعد!)", "Fernstudium"),
    hunt=("~~der Fernstudium ist gut~~", "Das Fernstudium ist gut"),
    hunt_why="الألمانية: das Fernstudium (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "qualifizierung": dict(day=1, de="die Qualifizierung", article="die", gender="die", plural="die Qualifizierungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Qualifizierungen (علامة -n!).",
    ar=["التأهيل (التكوين!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["qualifizieren"],
    kollocation=("die Qualifizierung haben", "يملك التأهيل", "haben"),
    sample=("Die Qualifizierung ist wichtig.", "التأهيل مهم."),
    gap=("Die ___ ist wichtig. (التأهيل!)", "Qualifizierung"),
    hunt=("~~der Qualifizierung ist wichtig~~", "Die Qualifizierung ist wichtig"),
    hunt_why="الألمانية: die Qualifizierung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "fakultaet": dict(day=1, de="die Fakultät", article="die", gender="die", plural="die Fakultäten",
    pluralRuleNote="مؤنثة (die! -ität!) وجمعها die Fakultäten (علامة -n!).",
    ar=["الكلية (القسم الجامعي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["fach"],
    kollocation=("die Fakultät haben", "يملك الكلية", "haben"),
    sample=("Die Fakultät ist wichtig.", "الكلية مهمة."),
    gap=("Die ___ ist wichtig. (الكلية!)", "Fakultät"),
    hunt=("~~der Fakultät ist wichtig~~", "Die Fakultät ist wichtig"),
    hunt_why="الألمانية: die Fakultät (die! -ität!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "curriculum": dict(day=1, de="das Curriculum", article="das", gender="das", plural="die Curricula",
    pluralRuleNote="محايد (das!) وجمعه die Curricula (لاتيني!).",
    ar=["المنهج الدراسي (البرنامج!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["lehrplan"],
    kollocation=("das Curriculum haben", "يملك المنهج الدراسي", "haben"),
    sample=("Das Curriculum ist wichtig.", "المنهج الدراسي مهم."),
    gap=("Das ___ ist wichtig. (المنهج الدراسي!)", "Curriculum"),
    hunt=("~~der Curriculum ist wichtig~~", "Das Curriculum ist wichtig"),
    hunt_why="الألمانية: das Curriculum (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 2: Lernen und Lehren (+15) ═══
  "lehrbuch": dict(day=2, de="das Lehrbuch", article="das", gender="das", plural="die Lehrbücher",
    pluralRuleNote="محايد (das!) وجمعه die Lehrbücher (umlaut + علامة -er!).",
    ar=["كتاب المدرسة (الكتاب التعليمي!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["buch"],
    kollocation=("das Lehrbuch lesen", "يقرأ كتاب المدرسة", "lesen"),
    sample=("Das Lehrbuch ist wichtig.", "كتاب المدرسة مهم."),
    gap=("Das ___ ist wichtig. (كتاب المدرسة!)", "Lehrbuch"),
    hunt=("~~der Lehrbuch ist wichtig~~", "Das Lehrbuch ist wichtig"),
    hunt_why="الألمانية: das Lehrbuch (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schulbuch": dict(day=2, de="das Schulbuch", article="das", gender="das", plural="die Schulbücher",
    pluralRuleNote="محايد (das!) وجمعه die Schulbücher (umlaut + علامة -er!).",
    ar=["كتاب المدرسة (المقرّر!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("das Schulbuch lesen", "يقرأ كتاب المدرسة", "lesen"),
    sample=("Das Schulbuch ist neu.", "كتاب المدرسة جديد."),
    gap=("Das ___ ist neu. (كتاب المدرسة!)", "Schulbuch"),
    hunt=("~~der Schulbuch ist neu~~", "Das Schulbuch ist neu"),
    hunt_why="الألمانية: das Schulbuch (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kreide": dict(day=2, de="die Kreide", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Kreide.",
    ar=["الطباشير"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["tafel"],
    kollocation=("die Kreide haben", "يملك الطباشير", "haben"),
    sample=("Die Kreide ist weiß.", "الطباشير بيضاء."),
    gap=("Die ___ ist weiß. (الطباشير!)", "Kreide"),
    hunt=("~~der Kreide ist weiß~~", "Die Kreide ist weiß"),
    hunt_why="الألمانية: die Kreide (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "feder": dict(day=2, de="die Feder", article="die", gender="die", plural="die Federn",
    pluralRuleNote="مؤنثة (die!) وجمعها die Federn (علامة -n!).",
    ar=["القلم (الريشة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schreiben"],
    kollocation=("die Feder haben", "يملك القلم", "haben"),
    sample=("Die Feder ist wichtig.", "القلم مهم."),
    gap=("Die ___ ist wichtig. (القلم!)", "Feder"),
    hunt=("~~der Feder ist wichtig~~", "Die Feder ist wichtig"),
    hunt_why="الألمانية: die Feder (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "lehrreich": dict(day=2, de="lehrreich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (lehrreich) — بلا جمع.",
    ar=["مفيد (تعليمي!)"], wordClass="adjective", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["lehren"],
    sample=("Das Buch ist lehrreich.", "الكتاب مفيد."),
    gap=("Das Buch ist ___. (مفيد!)", "lehrreich"),
    hunt=("~~Das Buch ist lehrreiches~~", "Das Buch ist lehrreich"),
    hunt_why="الصفة lehrreich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "lehrplan": dict(day=2, de="der Lehrplan", article="der", gender="der", plural="die Lehrpläne",
    pluralRuleNote="مذكّر (der!) وجمعه die Lehrpläne (umlaut + علامة -e!).",
    ar=["المنهج (خطة التدريس!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["lehren"],
    kollocation=("der Lehrplan haben", "يملك المنهج", "haben"),
    sample=("Der Lehrplan ist wichtig.", "المنهج مهم."),
    gap=("Der ___ ist wichtig. (المنهج!)", "Lehrplan"),
    hunt=("~~der Lehrplan ist wichtig~~", "Der Lehrplan ist wichtig"),
    hunt_why="الألمانية: der Lehrplan (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "lernstoff": dict(day=2, de="der Lernstoff", article="der", gender="der", plural="die Lernstoffe",
    pluralRuleNote="مذكّر (der!) وجمعه die Lernstoffe (علامة -e!).",
    ar=["المادة التعليمية (المنهاج!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["lernen"],
    kollocation=("der Lernstoff lesen", "يقرأ المادة التعليمية", "lesen"),
    sample=("Der Lernstoff ist wichtig.", "المادة التعليمية مهمة."),
    gap=("Der ___ ist wichtig. (المادة التعليمية!)", "Lernstoff"),
    hunt=("~~der Lernstoff ist wichtig~~", "Der Lernstoff ist wichtig"),
    hunt_why="الألمانية: der Lernstoff (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "lehren": dict(day=2, de="lehren", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (lehren) — بلا جمع.",
    ar=["يُدرّس (يعلّم!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["lehrer"],
    forms={"praesens3s": "lehrt", "praeteritum": "lehrte", "perfekt": "hat gelehrt"},
    sample=("Der Dozent lehrt.", "المحاضر يُدرّس."),
    gap=("Der Dozent ___. (يُدرّس!)", "lehrt"),
    hunt=("~~Der Dozent lehren~~", "Der Dozent lehrt"),
    hunt_why="الفعل مع der Dozent (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "ausbilden": dict(day=2, de="ausbilden", article=None, gender=None, plural=None,
    pluralRuleNote="فعل منفصل (aus|bilden) — بلا جمع.",
    ar=["يُدرِّب (يؤهّل!)"], wordClass="verb", phoneticRisks=[], grammarRisks=["trennbar"], wordFamily=["ausbildung"],
    forms={"praesens3s": "bildet aus", "praeteritum": "bildete aus", "perfekt": "hat ausgebildet"},
    sample=("Der Lehrer bildet aus.", "المعلّم يُدرِّب."),
    gap=("Der Lehrer ___. (يُدرِّب!)", "bildet aus"),
    hunt=("~~Der Lehrer ausbildet~~", "Der Lehrer bildet aus"),
    hunt_why="الفعل المنفصل aus|bilden ينفصل في الجملة! der Lehrer bildet aus. (خريطة التداخل 10-ي!)"),
  "bilden": dict(day=2, de="bilden", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (bilden) — بلا جمع.",
    ar=["يُشكّل (يُنشئ!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["bildung"],
    forms={"praesens3s": "bildet", "praeteritum": "bildete", "perfekt": "hat gebildet"},
    sample=("Der Kurs bildet.", "الدورة تُشكّل."),
    gap=("Der Kurs ___. (يُشكّل!)", "bildet"),
    hunt=("~~Der Kurs bilden~~", "Der Kurs bildet"),
    hunt_why="الفعل مع der Kurs (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "begabung": dict(day=2, de="die Begabung", article="die", gender="die", plural="die Begabungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Begabungen (علامة -n!).",
    ar=["الموهبة (الاستعداد!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["begabt"],
    kollocation=("die Begabung haben", "يملك الموهبة", "haben"),
    sample=("Die Begabung ist wichtig.", "الموهبة مهمة."),
    gap=("Die ___ ist wichtig. (الموهبة!)", "Begabung"),
    hunt=("~~der Begabung ist wichtig~~", "Die Begabung ist wichtig"),
    hunt_why="الألمانية: die Begabung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "talentiert": dict(day=2, de="talentiert", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (talentiert) — بلا جمع.",
    ar=["موهوب"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["talent"],
    sample=("Der Schüler ist talentiert.", "التلميذ موهوب."),
    gap=("Der Schüler ist ___. (موهوب!)", "talentiert"),
    hunt=("~~Der Schüler ist talentiertes~~", "Der Schüler ist talentiert"),
    hunt_why="الصفة talentiert تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "begabt": dict(day=2, de="begabt", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (begabt) — بلا جمع.",
    ar=["موهوب (مُوهَب!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["begabung"],
    sample=("Das Kind ist begabt.", "الطفل موهوب."),
    gap=("Das Kind ist ___. (موهوب!)", "begabt"),
    hunt=("~~Das Kind ist begabtes~~", "Das Kind ist begabt"),
    hunt_why="الصفة begabt تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "klugheit": dict(day=2, de="die Klugheit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -heit!) ويُستعمل عادةً بلا جمع: die Klugheit.",
    ar=["الذكاء (الفطنة!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["klug"],
    kollocation=("die Klugheit haben", "يملك الذكاء", "haben"),
    sample=("Die Klugheit ist wichtig.", "الذكاء مهم."),
    gap=("Die ___ ist wichtig. (الذكاء!)", "Klugheit"),
    hunt=("~~der Klugheit ist wichtig~~", "Die Klugheit ist wichtig"),
    hunt_why="الألمانية: die Klugheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wissensdurst": dict(day=2, de="der Wissensdurst", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Wissensdurst.",
    ar=["العطش للمعرفة"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["wissen"],
    kollocation=("der Wissensdurst haben", "يملك العطش للمعرفة", "haben"),
    sample=("Der Wissensdurst ist groß.", "العطش للمعرفة كبير."),
    gap=("Der ___ ist groß. (العطش للمعرفة!)", "Wissensdurst"),
    hunt=("~~der Wissensdurst ist groß~~", "Der Wissensdurst ist groß"),
    hunt_why="الألمانية: der Wissensdurst (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 3: Technik und Werkstatt (+15) ═══
  "elektriker": dict(day=3, de="der Elektriker", article="der", gender="der", plural="die Elektriker",
    pluralRuleNote="مذكّر (der!) وجمعه die Elektriker (علامة «-» = مطابق!) — والمؤنث die Elektrikerin.",
    ar=["الكهربائي (العامل!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["elektrisch"],
    kollocation=("der Elektriker helfen", "الكهربائي يساعد", "helfen"),
    sample=("Der Elektriker hilft.", "الكهربائي يساعد."),
    gap=("Der ___ hilft. (الكهربائي!)", "Elektriker"),
    hunt=("~~der Elektriker hilft~~", "Der Elektriker hilft"),
    hunt_why="الألمانية: der Elektriker (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "elektronik": dict(day=3, de="die Elektronik", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Elektronik.",
    ar=["الإلكترونيات"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["elektrisch"],
    kollocation=("die Elektronik haben", "يملك الإلكترونيات", "haben"),
    sample=("Die Elektronik ist wichtig.", "الإلكترونيات مهمة."),
    gap=("Die ___ ist wichtig. (الإلكترونيات!)", "Elektronik"),
    hunt=("~~der Elektronik ist wichtig~~", "Die Elektronik ist wichtig"),
    hunt_why="الألمانية: die Elektronik (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "elektrisch": dict(day=3, de="elektrisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (elektrisch) — بلا جمع.",
    ar=["كهربائي (متعلق بالكهرباء!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["elektronik"],
    sample=("Die Maschine ist elektrisch.", "الآلة كهربائية."),
    gap=("Die Maschine ist ___. (كهربائية!)", "elektrisch"),
    hunt=("~~Die Maschine ist elektrisches~~", "Die Maschine ist elektrisch"),
    hunt_why="الصفة elektrisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "magnet": dict(day=3, de="der Magnet", article="der", gender="der", plural="die Magneten",
    pluralRuleNote="مذكّر (der!) وجمعه die Magneten (علامة -en! — n-Deklination!).",
    ar=["المغناطيس"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["magnetisch"],
    kollocation=("der Magnet haben", "يملك المغناطيس", "haben"),
    sample=("Der Magnet ist stark.", "المغناطيس قوي."),
    gap=("Der ___ ist stark. (المغناطيس!)", "Magnet"),
    hunt=("~~der Magnet ist stark~~", "Der Magnet ist stark"),
    hunt_why="الألمانية: der Magnet (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "schaltung": dict(day=3, de="die Schaltung", article="die", gender="die", plural="die Schaltungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Schaltungen (علامة -n!).",
    ar=["الدائرة (الدائرة الكهربائية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schalten"],
    kollocation=("die Schaltung haben", "يملك الدائرة", "haben"),
    sample=("Die Schaltung ist wichtig.", "الدائرة مهمة."),
    gap=("Die ___ ist wichtig. (الدائرة!)", "Schaltung"),
    hunt=("~~der Schaltung ist wichtig~~", "Die Schaltung ist wichtig"),
    hunt_why="الألمانية: die Schaltung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schraube": dict(day=3, de="die Schraube", article="die", gender="die", plural="die Schrauben",
    pluralRuleNote="مؤنثة (die!) وجمعها die Schrauben (علامة -n!).",
    ar=["البرغي (المسمار!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schrauben"],
    kollocation=("die Schraube haben", "يملك البرغي", "haben"),
    sample=("Die Schraube ist klein.", "البرغي صغير."),
    gap=("Die ___ ist klein. (البرغي!)", "Schraube"),
    hunt=("~~der Schraube ist klein~~", "Die Schraube ist klein"),
    hunt_why="الألمانية: die Schraube (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "werkzeug": dict(day=3, de="das Werkzeug", article="das", gender="das", plural="die Werkzeuge",
    pluralRuleNote="محايد (das!) وجمعه die Werkzeuge (علامة -e!).",
    ar=["الأداة (الأدوات!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["werk"],
    kollocation=("das Werkzeug haben", "يملك الأداة", "haben"),
    sample=("Das Werkzeug ist wichtig.", "الأداة مهمة."),
    gap=("Das ___ ist wichtig. (الأداة!)", "Werkzeug"),
    hunt=("~~der Werkzeug ist wichtig~~", "Das Werkzeug ist wichtig"),
    hunt_why="الألمانية: das Werkzeug (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "montieren": dict(day=3, de="montieren", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (montieren) — بلا جمع.",
    ar=["يُركّب (يُجمّع!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["montage"],
    forms={"praesens3s": "montiert", "praeteritum": "montierte", "perfekt": "hat montiert"},
    sample=("Der Elektriker montiert.", "الكهربائي يُركّب."),
    gap=("Der Elektriker ___. (يُركّب!)", "montiert"),
    hunt=("~~Der Elektriker montieren~~", "Der Elektriker montiert"),
    hunt_why="الفعل مع der Elektriker (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "konstruieren": dict(day=3, de="konstruieren", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (konstruieren) — بلا جمع.",
    ar=["يُصمّم (يبني هندسياً!)"], wordClass="verb", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["konstruktion"],
    forms={"praesens3s": "konstruiert", "praeteritum": "konstruierte", "perfekt": "hat konstruiert"},
    sample=("Der Ingenieur konstruiert.", "المهندس يُصمّم."),
    gap=("Der Ingenieur ___. (يُصمّم!)", "konstruiert"),
    hunt=("~~Der Ingenieur konstruieren~~", "Der Ingenieur konstruiert"),
    hunt_why="الفعل مع der Ingenieur (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "konstruktion": dict(day=3, de="die Konstruktion", article="die", gender="die", plural="die Konstruktionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Konstruktionen (علامة -n!).",
    ar=["التصميم (البناء الهندسي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["konstruieren"],
    kollocation=("die Konstruktion haben", "يملك التصميم", "haben"),
    sample=("Die Konstruktion ist wichtig.", "التصميم مهم."),
    gap=("Die ___ ist wichtig. (التصميم!)", "Konstruktion"),
    hunt=("~~der Konstruktion ist wichtig~~", "Die Konstruktion ist wichtig"),
    hunt_why="الألمانية: die Konstruktion (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "funktion": dict(day=3, de="die Funktion", article="die", gender="die", plural="die Funktionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Funktionen (علامة -n!).",
    ar=["الوظيفة (العملية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["funktionieren"],
    kollocation=("die Funktion haben", "يملك الوظيفة", "haben"),
    sample=("Die Funktion ist wichtig.", "الوظيفة مهمة."),
    gap=("Die ___ ist wichtig. (الوظيفة!)", "Funktion"),
    hunt=("~~der Funktion ist wichtig~~", "Die Funktion ist wichtig"),
    hunt_why="الألمانية: die Funktion (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gebrauch": dict(day=3, de="der Gebrauch", article="der", gender="der", plural="die Gebräuche",
    pluralRuleNote="مذكّر (der!) وجمعه die Gebräuche (umlaut + علامة -e!).",
    ar=["الاستعمال (الاستخدام!)"], wordClass="noun", phoneticRisks=["ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["brauchen"],
    kollocation=("der Gebrauch machen", "يقوم بالاستعمال", "machen"),
    sample=("Der Gebrauch ist wichtig.", "الاستعمال مهم."),
    gap=("Der ___ ist wichtig. (الاستعمال!)", "Gebrauch"),
    hunt=("~~der Gebrauch ist wichtig~~", "Der Gebrauch ist wichtig"),
    hunt_why="الألمانية: der Gebrauch (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "bedienung": dict(day=3, de="die Bedienung", article="die", gender="die", plural="die Bedienungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Bedienungen (علامة -n!).",
    ar=["التشغيل (الاستخدام التقني!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bedienen"],
    kollocation=("die Bedienung machen", "يقوم بالتشغيل", "machen"),
    sample=("Die Bedienung ist einfach.", "التشغيل سهل."),
    gap=("Die ___ ist einfach. (التشغيل!)", "Bedienung"),
    hunt=("~~der Bedienung ist einfach~~", "Die Bedienung ist einfach"),
    hunt_why="الألمانية: die Bedienung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "technisch": dict(day=3, de="technisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (technisch) — بلا جمع.",
    ar=["تقني (فني!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["technik"],
    sample=("Das Problem ist technisch.", "المشكلة تقنية."),
    gap=("Das Problem ist ___. (تقنية!)", "technisch"),
    hunt=("~~Das Problem ist technisches~~", "Das Problem ist technisch"),
    hunt_why="الصفة technisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "fortschrittlich": dict(day=3, de="fortschrittlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (fortschrittlich) — بلا جمع.",
    ar=["متقدّم (عصري!)"], wordClass="adjective", phoneticRisks=["v-f"], grammarRisks=[], wordFamily=["fortschritt"],
    sample=("Die Technik ist fortschrittlich.", "التقنية متقدمة."),
    gap=("Die Technik ist ___. (متقدمة!)", "fortschrittlich"),
    hunt=("~~Die Technik ist fortschrittliches~~", "Die Technik ist fortschrittlich"),
    hunt_why="الصفة fortschrittlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 4: Digitale Welt (+15) ═══
  "taschenrechner": dict(day=4, de="der Taschenrechner", article="der", gender="der", plural="die Taschenrechner",
    pluralRuleNote="مذكّر (der!) وجمعه die Taschenrechner (علامة «-» = مطابق!).",
    ar=["الآلة الحاسبة"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["rechnen"],
    kollocation=("der Taschenrechner haben", "يملك الآلة الحاسبة", "haben"),
    sample=("Der Taschenrechner ist wichtig.", "الآلة الحاسبة مهمة."),
    gap=("Der ___ ist wichtig. (الآلة الحاسبة!)", "Taschenrechner"),
    hunt=("~~der Taschenrechner ist wichtig~~", "Der Taschenrechner ist wichtig"),
    hunt_why="الألمانية: der Taschenrechner (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "tastatur": dict(day=4, de="die Tastatur", article="die", gender="die", plural="die Tastaturen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Tastaturen (علامة -n!).",
    ar=["لوحة المفاتيح"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["taste"],
    kollocation=("die Tastatur haben", "يملك لوحة المفاتيح", "haben"),
    sample=("Die Tastatur ist wichtig.", "لوحة المفاتيح مهمة."),
    gap=("Die ___ ist wichtig. (لوحة المفاتيح!)", "Tastatur"),
    hunt=("~~der Tastatur ist wichtig~~", "Die Tastatur ist wichtig"),
    hunt_why="الألمانية: die Tastatur (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "scanner": dict(day=4, de="der Scanner", article="der", gender="der", plural="die Scanner",
    pluralRuleNote="مذكّر (der!) وجمعه die Scanner (علامة «-» = مطابق!).",
    ar=["الماسح (جهاز المسح!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["scannen"],
    kollocation=("der Scanner haben", "يملك الماسح", "haben"),
    sample=("Der Scanner ist wichtig.", "الماسح مهم."),
    gap=("Der ___ ist wichtig. (الماسح!)", "Scanner"),
    hunt=("~~der Scanner ist wichtig~~", "Der Scanner ist wichtig"),
    hunt_why="الألمانية: der Scanner (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "smartphone": dict(day=4, de="das Smartphone", article="das", gender="das", plural="die Smartphones",
    pluralRuleNote="محايد (das!) وجمعه die Smartphones (علامة -s!).",
    ar=["الهاتف الذكي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["handy"],
    kollocation=("das Smartphone haben", "يملك الهاتف الذكي", "haben"),
    sample=("Das Smartphone ist klein.", "الهاتف الذكي صغير."),
    gap=("Das ___ ist klein. (الهاتف الذكي!)", "Smartphone"),
    hunt=("~~der Smartphone ist klein~~", "Das Smartphone ist klein"),
    hunt_why="الألمانية: das Smartphone (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "software": dict(day=4, de="die Software", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Software.",
    ar=["البرمجيات (البرنامج!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["programm"],
    kollocation=("die Software haben", "يملك البرمجيات", "haben"),
    sample=("Die Software ist wichtig.", "البرمجيات مهمة."),
    gap=("Die ___ ist wichtig. (البرمجيات!)", "Software"),
    hunt=("~~der Software ist wichtig~~", "Die Software ist wichtig"),
    hunt_why="الألمانية: die Software (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hardware": dict(day=4, de="die Hardware", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Hardware.",
    ar=["الأجهزة (العتاد!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["programm"],
    kollocation=("die Hardware haben", "يملك الأجهزة", "haben"),
    sample=("Die Hardware ist wichtig.", "الأجهزة مهمة."),
    gap=("Die ___ ist wichtig. (الأجهزة!)", "Hardware"),
    hunt=("~~der Hardware ist wichtig~~", "Die Hardware ist wichtig"),
    hunt_why="الألمانية: die Hardware (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "server": dict(day=4, de="der Server", article="der", gender="der", plural="die Server",
    pluralRuleNote="مذكّر (der!) وجمعه die Server (علامة «-» = مطابق!).",
    ar=["الخادم (السيرفر!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["netz"],
    kollocation=("der Server haben", "يملك الخادم", "haben"),
    sample=("Der Server ist wichtig.", "الخادم مهم."),
    gap=("Der ___ ist wichtig. (الخادم!)", "Server"),
    hunt=("~~der Server ist wichtig~~", "Der Server ist wichtig"),
    hunt_why="الألمانية: der Server (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "cloud": dict(day=4, de="die Cloud", article="die", gender="die", plural="die Clouds",
    pluralRuleNote="مؤنثة (die!) وجمعها die Clouds (علامة -s!).",
    ar=["السحابة (التخزين السحابي!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["daten"],
    kollocation=("die Cloud haben", "يملك السحابة", "haben"),
    sample=("Die Cloud ist wichtig.", "السحابة مهمة."),
    gap=("Die ___ ist wichtig. (السحابة!)", "Cloud"),
    hunt=("~~der Cloud ist wichtig~~", "Die Cloud ist wichtig"),
    hunt_why="الألمانية: die Cloud (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wlan": dict(day=4, de="das WLAN", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das WLAN.",
    ar=["الشبكة اللاسلكية (الواي فاي!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["netz"],
    kollocation=("das WLAN haben", "يملك الشبكة اللاسلكية", "haben"),
    sample=("Das WLAN ist wichtig.", "الشبكة اللاسلكية مهمة."),
    gap=("Das ___ ist wichtig. (الشبكة اللاسلكية!)", "WLAN"),
    hunt=("~~der WLAN ist wichtig~~", "Das WLAN ist wichtig"),
    hunt_why="الألمانية: das WLAN (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "chat": dict(day=4, de="der Chat", article="der", gender="der", plural="die Chats",
    pluralRuleNote="مذكّر (der!) وجمعه die Chats (علامة -s!).",
    ar=["المحادثة (الدردشة!)"], wordClass="noun", phoneticRisks=["ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["sprechen"],
    kollocation=("der Chat haben", "يملك المحادثة", "haben"),
    sample=("Der Chat ist schnell.", "المحادثة سريعة."),
    gap=("Der ___ ist schnell. (المحادثة!)", "Chat"),
    hunt=("~~der Chat ist schnell~~", "Der Chat ist schnell"),
    hunt_why="الألمانية: der Chat (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "onlinekurs": dict(day=4, de="der Onlinekurs", article="der", gender="der", plural="die Onlinekurse",
    pluralRuleNote="مذكّر (der!) وجمعه die Onlinekurse (علامة -e!).",
    ar=["الدورة الإلكترونية"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["kurs"],
    kollocation=("der Onlinekurs machen", "يقوم بالدورة الإلكترونية", "machen"),
    sample=("Der Onlinekurs ist gut.", "الدورة الإلكترونية جيدة."),
    gap=("Der ___ ist gut. (الدورة الإلكترونية!)", "Onlinekurs"),
    hunt=("~~der Onlinekurs ist gut~~", "Der Onlinekurs ist gut"),
    hunt_why="الألمانية: der Onlinekurs (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "lernplattform": dict(day=4, de="die Lernplattform", article="die", gender="die", plural="die Lernplattformen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Lernplattformen (علامة -n!).",
    ar=["منصة التعلّم"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["lernen"],
    kollocation=("die Lernplattform haben", "يملك منصة التعلّم", "haben"),
    sample=("Die Lernplattform ist gut.", "منصة التعلّم جيدة."),
    gap=("Die ___ ist gut. (منصة التعلّم!)", "Lernplattform"),
    hunt=("~~der Lernplattform ist gut~~", "Die Lernplattform ist gut"),
    hunt_why="الألمانية: die Lernplattform (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "lernsoftware": dict(day=4, de="die Lernsoftware", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Lernsoftware.",
    ar=["برمجيات التعلّم"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["lernen"],
    kollocation=("die Lernsoftware haben", "يملك برمجيات التعلّم", "haben"),
    sample=("Die Lernsoftware ist gut.", "برمجيات التعلّم جيدة."),
    gap=("Die ___ ist gut. (برمجيات التعلّم!)", "Lernsoftware"),
    hunt=("~~der Lernsoftware ist gut~~", "Die Lernsoftware ist gut"),
    hunt_why="الألمانية: die Lernsoftware (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "theoretisch": dict(day=4, de="theoretisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (theoretisch) — بلا جمع.",
    ar=["نظري"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["theorie"],
    sample=("Das Wissen ist theoretisch.", "المعرفة نظرية."),
    gap=("Das Wissen ist ___. (نظرية!)", "theoretisch"),
    hunt=("~~Das Wissen ist theoretisches~~", "Das Wissen ist theoretisch"),
    hunt_why="الصفة theoretisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "wissenschaftlich": dict(day=4, de="wissenschaftlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (wissenschaftlich) — بلا جمع.",
    ar=["علمي"], wordClass="adjective", phoneticRisks=["v-f"], grammarRisks=[], wordFamily=["wissenschaft"],
    sample=("Die Arbeit ist wissenschaftlich.", "العمل علمي."),
    gap=("Die Arbeit ist ___. (علمي!)", "wissenschaftlich"),
    hunt=("~~Die Arbeit ist wissenschaftliches~~", "Die Arbeit ist wissenschaftlich"),
    hunt_why="الصفة wissenschaftlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 5: Schule und Wissenschaft (+15) ═══
  "forscher": dict(day=5, de="der Forscher", article="der", gender="der", plural="die Forscher",
    pluralRuleNote="مذكّر (der!) وجمعه die Forscher (علامة «-» = مطابق!) — والمؤنث die Forscherin.",
    ar=["الباحث"], wordClass="noun", phoneticRisks=["ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["forschung"],
    kollocation=("der Forscher suchen", "الباحث يبحث", "suchen"),
    sample=("Der Forscher ist wichtig.", "الباحث مهم."),
    gap=("Der ___ ist wichtig. (الباحث!)", "Forscher"),
    hunt=("~~der Forscher ist wichtig~~", "Der Forscher ist wichtig"),
    hunt_why="الألمانية: der Forscher (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "labor": dict(day=5, de="das Labor", article="das", gender="das", plural="die Labore",
    pluralRuleNote="محايد (das!) وجمعه die Labore (علامة -e!).",
    ar=["المختبر"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["forschung"],
    kollocation=("das Labor haben", "يملك المختبر", "haben"),
    sample=("Das Labor ist groß.", "المختبر كبير."),
    gap=("Das ___ ist groß. (المختبر!)", "Labor"),
    hunt=("~~der Labor ist groß~~", "Das Labor ist groß"),
    hunt_why="الألمانية: das Labor (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "patent": dict(day=5, de="das Patent", article="das", gender="das", plural="die Patente",
    pluralRuleNote="محايد (das!) وجمعه die Patente (علامة -e!).",
    ar=["براءة الاختراع"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["erfindung"],
    kollocation=("das Patent haben", "يملك براءة الاختراع", "haben"),
    sample=("Das Patent ist wichtig.", "براءة الاختراع مهمة."),
    gap=("Das ___ ist wichtig. (براءة الاختراع!)", "Patent"),
    hunt=("~~der Patent ist wichtig~~", "Das Patent ist wichtig"),
    hunt_why="الألمانية: das Patent (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "forschungsprojekt": dict(day=5, de="das Forschungsprojekt", article="das", gender="das", plural="die Forschungsprojekte",
    pluralRuleNote="محايد (das!) وجمعه die Forschungsprojekte (علامة -e!).",
    ar=["مشروع البحث"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["forschung"],
    kollocation=("das Forschungsprojekt machen", "يقوم بمشروع البحث", "machen"),
    sample=("Das Forschungsprojekt ist wichtig.", "مشروع البحث مهم."),
    gap=("Das ___ ist wichtig. (مشروع البحث!)", "Forschungsprojekt"),
    hunt=("~~der Forschungsprojekt ist wichtig~~", "Das Forschungsprojekt ist wichtig"),
    hunt_why="الألمانية: das Forschungsprojekt (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schuljahr": dict(day=5, de="das Schuljahr", article="das", gender="das", plural="die Schuljahre",
    pluralRuleNote="محايد (das!) وجمعه die Schuljahre (علامة -e!).",
    ar=["السنة الدراسية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("das Schuljahr haben", "يملك السنة الدراسية", "haben"),
    sample=("Das Schuljahr ist lang.", "السنة الدراسية طويلة."),
    gap=("Das ___ ist lang. (السنة الدراسية!)", "Schuljahr"),
    hunt=("~~der Schuljahr ist lang~~", "Das Schuljahr ist lang"),
    hunt_why="الألمانية: das Schuljahr (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schulweg": dict(day=5, de="der Schulweg", article="der", gender="der", plural="die Schulwege",
    pluralRuleNote="مذكّر (der!) وجمعه die Schulwege (علامة -e!).",
    ar=["الطريق إلى المدرسة"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("der Schulweg haben", "يملك الطريق إلى المدرسة", "haben"),
    sample=("Der Schulweg ist lang.", "الطريق إلى المدرسة طويل."),
    gap=("Der ___ ist lang. (الطريق إلى المدرسة!)", "Schulweg"),
    hunt=("~~der Schulweg ist lang~~", "Der Schulweg ist lang"),
    hunt_why="الألمانية: der Schulweg (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "schulhof": dict(day=5, de="der Schulhof", article="der", gender="der", plural="die Schulhöfe",
    pluralRuleNote="مذكّر (der!) وجمعه die Schulhöfe (umlaut + علامة -e!).",
    ar=["فناء المدرسة"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schule"],
    kollocation=("der Schulhof haben", "يملك فناء المدرسة", "haben"),
    sample=("Der Schulhof ist groß.", "فناء المدرسة كبير."),
    gap=("Der ___ ist groß. (فناء المدرسة!)", "Schulhof"),
    hunt=("~~der Schulhof ist groß~~", "Der Schulhof ist groß"),
    hunt_why="الألمانية: der Schulhof (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "klassenzimmer": dict(day=5, de="das Klassenzimmer", article="das", gender="das", plural="die Klassenzimmer",
    pluralRuleNote="محايد (das!) وجمعه die Klassenzimmer (علامة «-» = مطابق!).",
    ar=["الفصل الدراسي"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["klasse"],
    kollocation=("das Klassenzimmer haben", "يملك الفصل الدراسي", "haben"),
    sample=("Das Klassenzimmer ist klein.", "الفصل الدراسي صغير."),
    gap=("Das ___ ist klein. (الفصل الدراسي!)", "Klassenzimmer"),
    hunt=("~~der Klassenzimmer ist klein~~", "Das Klassenzimmer ist klein"),
    hunt_why="الألمانية: das Klassenzimmer (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "versetzung": dict(day=5, de="die Versetzung", article="die", gender="die", plural="die Versetzungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Versetzungen (علامة -n!).",
    ar=["الترقية (الانتقال للسنة الموالية!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["versetzen"],
    kollocation=("die Versetzung haben", "يملك الترقية", "haben"),
    sample=("Die Versetzung ist wichtig.", "الترقية مهمة."),
    gap=("Die ___ ist wichtig. (الترقية!)", "Versetzung"),
    hunt=("~~der Versetzung ist wichtig~~", "Die Versetzung ist wichtig"),
    hunt_why="الألمانية: die Versetzung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "abschlussfeier": dict(day=5, de="die Abschlussfeier", article="die", gender="die", plural="die Abschlussfeiern",
    pluralRuleNote="مؤنثة (die!) وجمعها die Abschlussfeiern (علامة -n!).",
    ar=["حفل التخرّج"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["abschluss"],
    kollocation=("die Abschlussfeier haben", "يملك حفل التخرّج", "haben"),
    sample=("Die Abschlussfeier ist schön.", "حفل التخرّج جميل."),
    gap=("Die ___ ist schön. (حفل التخرّج!)", "Abschlussfeier"),
    hunt=("~~der Abschlussfeier ist schön~~", "Die Abschlussfeier ist schön"),
    hunt_why="الألمانية: die Abschlussfeier (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "unterrichtszeit": dict(day=5, de="die Unterrichtszeit", article="die", gender="die", plural="die Unterrichtszeiten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Unterrichtszeiten (علامة -n!).",
    ar=["وقت الدرس"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["unterricht"],
    kollocation=("die Unterrichtszeit haben", "يملك وقت الدرس", "haben"),
    sample=("Die Unterrichtszeit ist wichtig.", "وقت الدرس مهم."),
    gap=("Die ___ ist wichtig. (وقت الدرس!)", "Unterrichtszeit"),
    hunt=("~~der Unterrichtszeit ist wichtig~~", "Die Unterrichtszeit ist wichtig"),
    hunt_why="الألمانية: die Unterrichtszeit (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "bildungschance": dict(day=5, de="die Bildungschance", article="die", gender="die", plural="die Bildungschancen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Bildungschancen (علامة -n!).",
    ar=["الفرصة التعليمية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bildung"],
    kollocation=("die Bildungschance haben", "يملك الفرصة التعليمية", "haben"),
    sample=("Die Bildungschance ist wichtig.", "الفرصة التعليمية مهمة."),
    gap=("Die ___ ist wichtig. (الفرصة التعليمية!)", "Bildungschance"),
    hunt=("~~der Bildungschance ist wichtig~~", "Die Bildungschance ist wichtig"),
    hunt_why="الألمانية: die Bildungschance (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wissensgesellschaft": dict(day=5, de="die Wissensgesellschaft", article="die", gender="die", plural="die Wissensgesellschaften",
    pluralRuleNote="مؤنثة (die!) وجمعها die Wissensgesellschaften (علامة -n!).",
    ar=["مجتمع المعرفة"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["wissen"],
    kollocation=("die Wissensgesellschaft haben", "يملك مجتمع المعرفة", "haben"),
    sample=("Die Wissensgesellschaft ist wichtig.", "مجتمع المعرفة مهم."),
    gap=("Die ___ ist wichtig. (مجتمع المعرفة!)", "Wissensgesellschaft"),
    hunt=("~~der Wissensgesellschaft ist wichtig~~", "Die Wissensgesellschaft ist wichtig"),
    hunt_why="الألمانية: die Wissensgesellschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "lebenslang": dict(day=5, de="lebenslang", article=None, gender=None, plural=None,
    pluralRuleNote="ظرف/صفة (lebenslang) — بلا جمع.",
    ar=["طوال الحياة (مدى الحياة!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["leben"],
    sample=("Das Lernen ist lebenslang.", "التعلّم مدى الحياة."),
    gap=("Das Lernen ist ___. (مدى الحياة!)", "lebenslang"),
    hunt=("~~Das Lernen ist lebenslanges~~", "Das Lernen ist lebenslang"),
    hunt_why="الصفة lebenslang تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "weiterlernen": dict(day=5, de="weiterlernen", article=None, gender=None, plural=None,
    pluralRuleNote="فعل منفصل (weiter|lernen) — بلا جمع.",
    ar=["يواصل التعلّم"], wordClass="verb", phoneticRisks=[], grammarRisks=["trennbar"], wordFamily=["lernen"],
    forms={"praesens3s": "lernt weiter", "praeteritum": "lernte weiter", "perfekt": "hat weitergelernt"},
    sample=("Der Mann lernt weiter.", "الرجل يواصل التعلّم."),
    gap=("Der Mann ___. (يواصل التعلّم!)", "lernt weiter"),
    hunt=("~~Der Mann weiterlernt~~", "Der Mann lernt weiter"),
    hunt_why="الفعل المنفصل weiter|lernen ينفصل في الجملة! Der Mann lernt weiter. (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 6: Geist und Bildung (+3) ═══
  "geistig": dict(day=6, de="geistig", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (geistig) — بلا جمع.",
    ar=["ذهني (عقلي!)"], wordClass="adjective", phoneticRisks=["z"], grammarRisks=[], wordFamily=["geist"],
    sample=("Der Mensch ist geistig aktiv.", "الإنسان نشط ذهنياً."),
    gap=("Der Mensch ist ___ aktiv. (ذهنياً!)", "geistig"),
    hunt=("~~Der Mensch ist geistiges aktiv~~", "Der Mensch ist geistig aktiv"),
    hunt_why="الصفة geistig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "lehrmaterial": dict(day=6, de="das Lehrmaterial", article="das", gender="das", plural="die Lehrmaterialien",
    pluralRuleNote="محايد (das!) وجمعه die Lehrmaterialien (علامة -ien!).",
    ar=["المواد التعليمية"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["lehren"],
    kollocation=("das Lehrmaterial haben", "يملك المواد التعليمية", "haben"),
    sample=("Das Lehrmaterial ist wichtig.", "المواد التعليمية مهمة."),
    gap=("Das ___ ist wichtig. (المواد التعليمية!)", "Lehrmaterial"),
    hunt=("~~der Lehrmaterial ist wichtig~~", "Das Lehrmaterial ist wichtig"),
    hunt_why="الألمانية: das Lehrmaterial (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hochschulreife": dict(day=6, de="die Hochschulreife", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Hochschulreife.",
    ar=["الأهلية الجامعية (شهادة الالتحاق!)"], wordClass="noun", phoneticRisks=["ch-ich-laut","r-uvular"], grammarRisks=["needs-ein"], wordFamily=["hochschule"],
    kollocation=("die Hochschulreife haben", "يملك الأهلية الجامعية", "haben"),
    sample=("Die Hochschulreife ist wichtig.", "الأهلية الجامعية مهمة."),
    gap=("Die ___ ist wichtig. (الأهلية الجامعية!)", "Hochschulreife"),
    hunt=("~~der Hochschulreife ist wichtig~~", "Die Hochschulreife ist wichtig"),
    hunt_why="الألمانية: die Hochschulreife (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
}



if __name__ == "__main__":
    import sys
    build_words(None)
    patch_lessons()
    build_audio()
    print("DONE")
