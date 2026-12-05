# -*- coding: utf-8 -*-
"""D613 · توسعة المحتوى B2 — b2-u4 «Medien» (3→18/6 = +78!) · RUN ONCE!"""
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
        day = f"b2-u4-d{w['day']}"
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
        lid = f"b2-u4-d{day}"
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
                "textDe": text, "priority": "P2", "lessonRefs": [f"b2-u4-d{w['day']}"], **m,
            })
            added += 1
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"word audio: +{added} (القديم لم يُمس)")


THEMA = "Medien"

SPEAK_MODEL = {
    1: ["Heute haben wir viele neue Wörter zur Presse: Journalistin, Schlagzeile und Redakteur.",
        "Die Schlagzeile ist wichtig. Der Redakteur ist wichtig. Die Nachrichten sind neu."],
    2: ["Heute haben wir viele neue Wörter zum Radio: Radiosender, Nachrichtensendung und Fernsehprogramm.",
        "Der Radiosender ist wichtig. Die Nachrichtensendung ist gut. Das Fernsehprogramm ist neu."],
    3: ["Heute haben wir viele neue Wörter zum Film: Drehbuch, Regie und Song.",
        "Das Drehbuch ist wichtig. Die Regie ist gut. Der Song ist schön."],
    4: ["Heute haben wir viele neue Wörter zu den Medien: Podcast, Forum und Streaming.",
        "Der Podcast ist wichtig. Das Forum ist groß. Das Streaming ist neu."],
    5: ["Heute haben wir viele neue Wörter zur Meinung: Debatte, Lob und Tadel.",
        "Die Debatte ist wichtig. Das Lob ist gut. Der Tadel ist schlecht."],
    6: ["Heute haben wir drei neue Wörter: Fakt, Image und Verbreitung.",
        "Der Fakt ist wichtig. Das Image ist gut. Die Verbreitung ist groß."],
}

CRITERIA_FIX = {
    f"b2-u4-d{d}": [("كلمات اليوم الثلاث كلها", "كلمات اليوم الثمانية عشرة كلها")] for d in range(1, 6)
}
CRITERIA_FIX["b2-u4-d6"] = [("كلمات اليوم الثلاث كلها", "كلمات اليوم الست كلها")]

WORDS = {
  # ═══ اليوم 1: Presse und Zeitung (+15) ═══
  "journalistin": dict(day=1, de="die Journalistin", article="die", gender="die", plural="die Journalistinnen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Journalistinnen (علامة -n!) — المذكّر der Journalist.",
    ar=["الصحفية (المراسلة!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["journalist"],
    kollocation=("die Journalistin suchen", "الصحفية تبحث", "suchen"),
    sample=("Die Journalistin ist wichtig.", "الصحفية مهمة."),
    gap=("Die ___ ist wichtig. (الصحفية!)", "Journalistin"),
    hunt=("~~der Journalistin ist wichtig~~", "Die Journalistin ist wichtig"),
    hunt_why="الألمانية: die Journalistin (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "berichterstattung": dict(day=1, de="die Berichterstattung", article="die", gender="die", plural="die Berichterstattungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Berichterstattungen (علامة -n!).",
    ar=["التغطية (الإعلامية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bericht"],
    kollocation=("die Berichterstattung haben", "يملك التغطية", "haben"),
    sample=("Die Berichterstattung ist wichtig.", "التغطية مهمة."),
    gap=("Die ___ ist wichtig. (التغطية!)", "Berichterstattung"),
    hunt=("~~der Berichterstattung ist wichtig~~", "Die Berichterstattung ist wichtig"),
    hunt_why="الألمانية: die Berichterstattung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "nachrichten": dict(day=1, de="die Nachrichten", article="die", gender="die", plural="-",
    pluralRuleNote="اسم جمع دائم (die!) — die Nachrichten بلا مفرد في الاستعمال.",
    ar=["الأخبار"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["nachricht"],
    kollocation=("die Nachrichten lesen", "يقرأ الأخبار", "lesen"),
    sample=("Die Nachrichten sind neu.", "الأخبار جديدة."),
    gap=("Die ___ sind neu. (الأخبار!)", "Nachrichten"),
    hunt=("~~der Nachrichten sind neu~~", "Die Nachrichten sind neu"),
    hunt_why="الألمانية: die Nachrichten (die! اسم جمع!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schlagzeile": dict(day=1, de="die Schlagzeile", article="die", gender="die", plural="die Schlagzeilen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Schlagzeilen (علامة -n!).",
    ar=["العنوان الرئيسي (الصيحة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schlagen"],
    kollocation=("die Schlagzeile lesen", "يقرأ العنوان الرئيسي", "lesen"),
    sample=("Die Schlagzeile ist groß.", "العنوان الرئيسي كبير."),
    gap=("Die ___ ist groß. (العنوان الرئيسي!)", "Schlagzeile"),
    hunt=("~~der Schlagzeile ist groß~~", "Die Schlagzeile ist groß"),
    hunt_why="الألمانية: die Schlagzeile (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kolumne": dict(day=1, de="die Kolumne", article="die", gender="die", plural="die Kolumnen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Kolumnen (علامة -n!).",
    ar=["العمود (الرأسي — في الصحافة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kolumnist"],
    kollocation=("die Kolumne lesen", "يقرأ العمود", "lesen"),
    sample=("Die Kolumne ist gut.", "العمود جيد."),
    gap=("Die ___ ist gut. (العمود!)", "Kolumne"),
    hunt=("~~der Kolumne ist gut~~", "Die Kolumne ist gut"),
    hunt_why="الألمانية: die Kolumne (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "leserbrief": dict(day=1, de="der Leserbrief", article="der", gender="der", plural="die Leserbriefe",
    pluralRuleNote="مذكّر (der!) وجمعه die Leserbriefe (علامة -e!).",
    ar=["رسالة القارئ"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["lesen"],
    kollocation=("der Leserbrief lesen", "يقرأ رسالة القارئ", "lesen"),
    sample=("Der Leserbrief ist wichtig.", "رسالة القارئ مهمة."),
    gap=("Der ___ ist wichtig. (رسالة القارئ!)", "Leserbrief"),
    hunt=("~~der Leserbrief ist wichtig~~", "Der Leserbrief ist wichtig"),
    hunt_why="الألمانية: der Leserbrief (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "druckerei": dict(day=1, de="die Druckerei", article="die", gender="die", plural="die Druckereien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Druckereien (علامة -n!).",
    ar=["المطبعة"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["drucken"],
    kollocation=("die Druckerei haben", "يملك المطبعة", "haben"),
    sample=("Die Druckerei ist groß.", "المطبعة كبيرة."),
    gap=("Die ___ ist groß. (المطبعة!)", "Druckerei"),
    hunt=("~~der Druckerei ist groß~~", "Die Druckerei ist groß"),
    hunt_why="الألمانية: die Druckerei (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "auflage": dict(day=1, de="die Auflage", article="die", gender="die", plural="die Auflagen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Auflagen (علامة -n!).",
    ar=["الطبعة (العدد المطبوع!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["auflegen"],
    kollocation=("die Auflage haben", "يملك الطبعة", "haben"),
    sample=("Die Auflage ist groß.", "الطبعة كبيرة."),
    gap=("Die ___ ist groß. (الطبعة!)", "Auflage"),
    hunt=("~~der Auflage ist groß~~", "Die Auflage ist groß"),
    hunt_why="الألمانية: die Auflage (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "redakteur": dict(day=1, de="der Redakteur", article="der", gender="der", plural="die Redakteure",
    pluralRuleNote="مذكّر (der!) وجمعه die Redakteure (علامة -e!) — والمؤنث die Redakteurin.",
    ar=["المحرر (في الصحافة!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["redaktion"],
    kollocation=("der Redakteur schreiben", "المحرر يكتب", "schreiben"),
    sample=("Der Redakteur ist wichtig.", "المحرر مهم."),
    gap=("Der ___ ist wichtig. (المحرر!)", "Redakteur"),
    hunt=("~~der Redakteur ist wichtig~~", "Der Redakteur ist wichtig"),
    hunt_why="الألمانية: der Redakteur (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "chefredakteur": dict(day=1, de="der Chefredakteur", article="der", gender="der", plural="die Chefredakteure",
    pluralRuleNote="مذكّر (der!) وجمعه die Chefredakteure (علامة -e!) — والمؤنث die Chefredakteurin.",
    ar=["رئيس التحرير"], wordClass="noun", phoneticRisks=["ch-ich-laut","r-uvular"], grammarRisks=["needs-ein"], wordFamily=["redakteur"],
    kollocation=("der Chefredakteur schreiben", "رئيس التحرير يكتب", "schreiben"),
    sample=("Der Chefredakteur ist wichtig.", "رئيس التحرير مهم."),
    gap=("Der ___ ist wichtig. (رئيس التحرير!)", "Chefredakteur"),
    hunt=("~~der Chefredakteur ist wichtig~~", "Der Chefredakteur ist wichtig"),
    hunt_why="الألمانية: der Chefredakteur (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "korrespondent": dict(day=1, de="der Korrespondent", article="der", gender="der", plural="die Korrespondenten",
    pluralRuleNote="مذكّر (der!) وجمعه die Korrespondenten (علامة -en! — n-Deklination!) — والمؤنث die Korrespondentin.",
    ar=["المراسل (المحفوظ!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["korrespondieren"],
    kollocation=("der Korrespondent suchen", "المراسل يبحث", "suchen"),
    sample=("Der Korrespondent ist wichtig.", "المراسل مهم."),
    gap=("Der ___ ist wichtig. (المراسل!)", "Korrespondent"),
    hunt=("~~der Korrespondent ist wichtig~~", "Der Korrespondent ist wichtig"),
    hunt_why="الألمانية: der Korrespondent (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "eilmeldung": dict(day=1, de="die Eilmeldung", article="die", gender="die", plural="die Eilmeldungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Eilmeldungen (علامة -n!).",
    ar=["الخبر العاجل"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["melden"],
    kollocation=("die Eilmeldung lesen", "يقرأ الخبر العاجل", "lesen"),
    sample=("Die Eilmeldung ist wichtig.", "الخبر العاجل مهم."),
    gap=("Die ___ ist wichtig. (الخبر العاجل!)", "Eilmeldung"),
    hunt=("~~der Eilmeldung ist wichtig~~", "Die Eilmeldung ist wichtig"),
    hunt_why="الألمانية: die Eilmeldung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hintergrundbericht": dict(day=1, de="der Hintergrundbericht", article="der", gender="der", plural="die Hintergrundberichte",
    pluralRuleNote="مذكّر (der!) وجمعه die Hintergrundberichte (علامة -e!).",
    ar=["التقرير التحليلي (خلفية!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["bericht"],
    kollocation=("der Hintergrundbericht lesen", "يقرأ التقرير التحليلي", "lesen"),
    sample=("Der Hintergrundbericht ist wichtig.", "التقرير التحليلي مهم."),
    gap=("Der ___ ist wichtig. (التقرير التحليلي!)", "Hintergrundbericht"),
    hunt=("~~der Hintergrundbericht ist wichtig~~", "Der Hintergrundbericht ist wichtig"),
    hunt_why="الألمانية: der Hintergrundbericht (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "tageszeitung": dict(day=1, de="die Tageszeitung", article="die", gender="die", plural="die Tageszeitungen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Tageszeitungen (علامة -n!).",
    ar=["الجريدة اليومية"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["zeitung"],
    kollocation=("die Tageszeitung lesen", "يقرأ الجريدة اليومية", "lesen"),
    sample=("Die Tageszeitung ist neu.", "الجريدة اليومية جديدة."),
    gap=("Die ___ ist neu. (الجريدة اليومية!)", "Tageszeitung"),
    hunt=("~~der Tageszeitung ist neu~~", "Die Tageszeitung ist neu"),
    hunt_why="الألمانية: die Tageszeitung (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wochenzeitung": dict(day=1, de="die Wochenzeitung", article="die", gender="die", plural="die Wochenzeitungen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Wochenzeitungen (علامة -n!).",
    ar=["الجريدة الأسبوعية"], wordClass="noun", phoneticRisks=["v-f","z"], grammarRisks=["needs-ein"], wordFamily=["zeitung"],
    kollocation=("die Wochenzeitung lesen", "يقرأ الجريدة الأسبوعية", "lesen"),
    sample=("Die Wochenzeitung ist gut.", "الجريدة الأسبوعية جيدة."),
    gap=("Die ___ ist gut. (الجريدة الأسبوعية!)", "Wochenzeitung"),
    hunt=("~~der Wochenzeitung ist gut~~", "Die Wochenzeitung ist gut"),
    hunt_why="الألمانية: die Wochenzeitung (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 2: Fernsehen und Radio (+15) ═══
  "nachrichtensendung": dict(day=2, de="die Nachrichtensendung", article="die", gender="die", plural="die Nachrichtensendungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Nachrichtensendungen (علامة -n!).",
    ar=["نشرة الأخبار"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["nachrichten"],
    kollocation=("die Nachrichtensendung sehen", "يشاهد نشرة الأخبار", "sehen"),
    sample=("Die Nachrichtensendung ist wichtig.", "نشرة الأخبار مهمة."),
    gap=("Die ___ ist wichtig. (نشرة الأخبار!)", "Nachrichtensendung"),
    hunt=("~~der Nachrichtensendung ist wichtig~~", "Die Nachrichtensendung ist wichtig"),
    hunt_why="الألمانية: die Nachrichtensendung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "radiosender": dict(day=2, de="der Radiosender", article="der", gender="der", plural="die Radiosender",
    pluralRuleNote="مذكّر (der!) وجمعه die Radiosender (علامة «-» = مطابق!).",
    ar=["محطة الراديو"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["radio"],
    kollocation=("der Radiosender hören", "يستمع لمحطة الراديو", "hören"),
    sample=("Der Radiosender ist gut.", "محطة الراديو جيدة."),
    gap=("Der ___ ist gut. (محطة الراديو!)", "Radiosender"),
    hunt=("~~der Radiosender ist gut~~", "Der Radiosender ist gut"),
    hunt_why="الألمانية: der Radiosender (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "fernsehprogramm": dict(day=2, de="das Fernsehprogramm", article="das", gender="das", plural="die Fernsehprogramme",
    pluralRuleNote="محايد (das!) وجمعه die Fernsehprogramme (علامة -e!).",
    ar=["برنامج التلفزيون"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["fernsehen"],
    kollocation=("das Fernsehprogramm sehen", "يشاهد برنامج التلفزيون", "sehen"),
    sample=("Das Fernsehprogramm ist neu.", "برنامج التلفزيون جديد."),
    gap=("Das ___ ist neu. (برنامج التلفزيون!)", "Fernsehprogramm"),
    hunt=("~~der Fernsehprogramm ist neu~~", "Das Fernsehprogramm ist neu"),
    hunt_why="الألمانية: das Fernsehprogramm (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "fernsehshow": dict(day=2, de="die Fernsehshow", article="die", gender="die", plural="die Fernsehshows",
    pluralRuleNote="مؤنثة (die!) وجمعها die Fernsehshows (علامة -s!).",
    ar=["البرنامج التلفزيوني (الشو!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["fernsehen"],
    kollocation=("die Fernsehshow sehen", "يشاهد البرنامج التلفزيوني", "sehen"),
    sample=("Die Fernsehshow ist gut.", "البرنامج التلفزيوني جيد."),
    gap=("Die ___ ist gut. (البرنامج التلفزيوني!)", "Fernsehshow"),
    hunt=("~~der Fernsehshow ist gut~~", "Die Fernsehshow ist gut"),
    hunt_why="الألمانية: die Fernsehshow (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "dokumentation": dict(day=2, de="die Dokumentation", article="die", gender="die", plural="die Dokumentationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Dokumentationen (علامة -n!).",
    ar=["الوثائقي (الفيلم التسجيلي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["dokumentieren"],
    kollocation=("die Dokumentation sehen", "يشاهد الوثائقي", "sehen"),
    sample=("Die Dokumentation ist wichtig.", "الوثائقي مهم."),
    gap=("Die ___ ist wichtig. (الوثائقي!)", "Dokumentation"),
    hunt=("~~der Dokumentation ist wichtig~~", "Die Dokumentation ist wichtig"),
    hunt_why="الألمانية: die Dokumentation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hoerspiel": dict(day=2, de="das Hörspiel", article="das", gender="das", plural="die Hörspiele",
    pluralRuleNote="محايد (das!) وجمعه die Hörspiele (علامة -e!).",
    ar=["المسرحية الإذاعية (التمثيل الصوتي!)"], wordClass="noun", phoneticRisks=["umlaut-o"], grammarRisks=["needs-ein"], wordFamily=["hoeren"],
    kollocation=("das Hörspiel hören", "يستمع للمسرحية الإذاعية", "hören"),
    sample=("Das Hörspiel ist gut.", "المسرحية الإذاعية جيدة."),
    gap=("Das ___ ist gut. (المسرحية الإذاعية!)", "Hörspiel"),
    hunt=("~~der Hörspiel ist gut~~", "Das Hörspiel ist gut"),
    hunt_why="الألمانية: das Hörspiel (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "tonstudio": dict(day=2, de="das Tonstudio", article="das", gender="das", plural="die Tonstudios",
    pluralRuleNote="محايد (das!) وجمعه die Tonstudios (علامة -s!).",
    ar=["الاستوديو الصوتي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["ton"],
    kollocation=("das Tonstudio haben", "يملك الاستوديو الصوتي", "haben"),
    sample=("Das Tonstudio ist wichtig.", "الاستوديو الصوتي مهم."),
    gap=("Das ___ ist wichtig. (الاستوديو الصوتي!)", "Tonstudio"),
    hunt=("~~der Tonstudio ist wichtig~~", "Das Tonstudio ist wichtig"),
    hunt_why="الألمانية: das Tonstudio (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hoerbuch": dict(day=2, de="das Hörbuch", article="das", gender="das", plural="die Hörbücher",
    pluralRuleNote="محايد (das!) وجمعه die Hörbücher (umlaut + علامة -er!).",
    ar=["الكتاب الصوتي"], wordClass="noun", phoneticRisks=["umlaut-o","ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["hoeren"],
    kollocation=("das Hörbuch hören", "يستمع للكتاب الصوتي", "hören"),
    sample=("Das Hörbuch ist gut.", "الكتاب الصوتي جيد."),
    gap=("Das ___ ist gut. (الكتاب الصوتي!)", "Hörbuch"),
    hunt=("~~der Hörbuch ist gut~~", "Das Hörbuch ist gut"),
    hunt_why="الألمانية: das Hörbuch (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "untertitel": dict(day=2, de="der Untertitel", article="der", gender="der", plural="die Untertitel",
    pluralRuleNote="مذكّر (der!) وجمعه die Untertitel (علامة «-» = مطابق!).",
    ar=["الترجمة المكتوبة (الترجمة السفلية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["titel"],
    kollocation=("der Untertitel lesen", "يقرأ الترجمة المكتوبة", "lesen"),
    sample=("Der Untertitel ist wichtig.", "الترجمة المكتوبة مهمة."),
    gap=("Der ___ ist wichtig. (الترجمة المكتوبة!)", "Untertitel"),
    hunt=("~~der Untertitel ist wichtig~~", "Der Untertitel ist wichtig"),
    hunt_why="الألمانية: der Untertitel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "schnitt": dict(day=2, de="der Schnitt", article="der", gender="der", plural="die Schnitte",
    pluralRuleNote="مذكّر (der!) وجمعه die Schnitte (علامة -e!).",
    ar=["المونتاج (القطع!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schneiden"],
    kollocation=("der Schnitt machen", "يقوم بالمونتاج", "machen"),
    sample=("Der Schnitt ist wichtig.", "المونتاج مهم."),
    gap=("Der ___ ist wichtig. (المونتاج!)", "Schnitt"),
    hunt=("~~der Schnitt ist wichtig~~", "Der Schnitt ist wichtig"),
    hunt_why="الألمانية: der Schnitt (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "kameramann": dict(day=2, de="der Kameramann", article="der", gender="der", plural="die Kameraleute",
    pluralRuleNote="مذكّر (der!) وجمعه die Kameraleute (شاذ — die Leute!) — والمؤنث die Kamerafrau.",
    ar=["مصوّر الكاميرا"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kamera"],
    kollocation=("der Kameramann sehen", "مصوّر الكاميرا يرى", "sehen"),
    sample=("Der Kameramann ist wichtig.", "مصوّر الكاميرا مهم."),
    gap=("Der ___ ist wichtig. (مصوّر الكاميرا!)", "Kameramann"),
    hunt=("~~der Kameramann ist wichtig~~", "Der Kameramann ist wichtig"),
    hunt_why="الألمانية: der Kameramann (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "werbeblock": dict(day=2, de="der Werbeblock", article="der", gender="der", plural="die Werbeblöcke",
    pluralRuleNote="مذكّر (der!) وجمعه die Werbeblöcke (umlaut + علامة -e!).",
    ar=["الفاصل الإعلاني"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["werbung"],
    kollocation=("der Werbeblock sehen", "يشاهد الفاصل الإعلاني", "sehen"),
    sample=("Der Werbeblock ist lang.", "الفاصل الإعلاني طويل."),
    gap=("Der ___ ist lang. (الفاصل الإعلاني!)", "Werbeblock"),
    hunt=("~~der Werbeblock ist lang~~", "Der Werbeblock ist lang"),
    hunt_why="الألمانية: der Werbeblock (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "werbeflaeche": dict(day=2, de="die Werbefläche", article="die", gender="die", plural="die Werbeflächen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Werbeflächen (علامة -n!).",
    ar=["المساحة الإعلانية"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["werbung"],
    kollocation=("die Werbefläche haben", "يملك المساحة الإعلانية", "haben"),
    sample=("Die Werbefläche ist groß.", "المساحة الإعلانية كبيرة."),
    gap=("Die ___ ist groß. (المساحة الإعلانية!)", "Werbefläche"),
    hunt=("~~der Werbefläche ist groß~~", "Die Werbefläche ist groß"),
    hunt_why="الألمانية: die Werbefläche (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "werbefilm": dict(day=2, de="der Werbefilm", article="der", gender="der", plural="die Werbefilme",
    pluralRuleNote="مذكّر (der!) وجمعه die Werbefilme (علامة -e!).",
    ar=["الفيلم الإعلاني"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["werbung"],
    kollocation=("der Werbefilm sehen", "يشاهد الفيلم الإعلاني", "sehen"),
    sample=("Der Werbefilm ist kurz.", "الفيلم الإعلاني قصير."),
    gap=("Der ___ ist kurz. (الفيلم الإعلاني!)", "Werbefilm"),
    hunt=("~~der Werbefilm ist kurz~~", "Der Werbefilm ist kurz"),
    hunt_why="الألمانية: der Werbefilm (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "werbezeit": dict(day=2, de="die Werbezeit", article="die", gender="die", plural="die Werbezeiten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Werbezeiten (علامة -n!).",
    ar=["وقت الإعلانات"], wordClass="noun", phoneticRisks=["v-f","z"], grammarRisks=["needs-ein"], wordFamily=["werbung"],
    kollocation=("die Werbezeit haben", "يملك وقت الإعلانات", "haben"),
    sample=("Die Werbezeit ist lang.", "وقت الإعلانات طويل."),
    gap=("Die ___ ist lang. (وقت الإعلانات!)", "Werbezeit"),
    hunt=("~~der Werbezeit ist lang~~", "Die Werbezeit ist lang"),
    hunt_why="الألمانية: die Werbezeit (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 3: Film und Musik (+15) ═══
  "drehbuch": dict(day=3, de="das Drehbuch", article="das", gender="das", plural="die Drehbücher",
    pluralRuleNote="محايد (das!) وجمعه die Drehbücher (umlaut + علامة -er!).",
    ar=["النص السينمائي (السيناريو!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["buch"],
    kollocation=("das Drehbuch lesen", "يقرأ النص السينمائي", "lesen"),
    sample=("Das Drehbuch ist wichtig.", "النص السينمائي مهم."),
    gap=("Das ___ ist wichtig. (النص السينمائي!)", "Drehbuch"),
    hunt=("~~der Drehbuch ist wichtig~~", "Das Drehbuch ist wichtig"),
    hunt_why="الألمانية: das Drehbuch (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "regie": dict(day=3, de="die Regie", article="die", gender="die", plural="die Regien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Regien (علامة -n!).",
    ar=["الإخراج (الإخراج السينمائي!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["regisseur"],
    kollocation=("die Regie machen", "يقوم بالإخراج", "machen"),
    sample=("Die Regie ist wichtig.", "الإخراج مهم."),
    gap=("Die ___ ist wichtig. (الإخراج!)", "Regie"),
    hunt=("~~der Regie ist wichtig~~", "Die Regie ist wichtig"),
    hunt_why="الألمانية: die Regie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "regisseur": dict(day=3, de="der Regisseur", article="der", gender="der", plural="die Regisseure",
    pluralRuleNote="مذكّر (der!) وجمعه die Regisseure (علامة -e!) — والمؤنث die Regisseurin.",
    ar=["المخرج (السينمائي!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["regie"],
    kollocation=("der Regisseur machen", "المخرج يعمل", "machen"),
    sample=("Der Regisseur ist wichtig.", "المخرج مهم."),
    gap=("Der ___ ist wichtig. (المخرج!)", "Regisseur"),
    hunt=("~~der Regisseur ist wichtig~~", "Der Regisseur ist wichtig"),
    hunt_why="الألمانية: der Regisseur (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "darsteller": dict(day=3, de="der Darsteller", article="der", gender="der", plural="die Darsteller",
    pluralRuleNote="مذكّر (der!) وجمعه die Darsteller (علامة «-» = مطابق!) — والمؤنث die Darstellerin.",
    ar=["الممثّل (الأداء!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["darstellen"],
    kollocation=("der Darsteller spielen", "الممثّل يمثّل", "spielen"),
    sample=("Der Darsteller ist wichtig.", "الممثّل مهم."),
    gap=("Der ___ ist wichtig. (الممثّل!)", "Darsteller"),
    hunt=("~~der Darsteller ist wichtig~~", "Der Darsteller ist wichtig"),
    hunt_why="الألمانية: der Darsteller (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "premiere": dict(day=3, de="die Premiere", article="die", gender="die", plural="die Premieren",
    pluralRuleNote="مؤنثة (die!) وجمعها die Premieren (علامة -n!).",
    ar=["العرض الأول"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["premieren"],
    kollocation=("die Premiere haben", "يملك العرض الأول", "haben"),
    sample=("Die Premiere ist wichtig.", "العرض الأول مهم."),
    gap=("Die ___ ist wichtig. (العرض الأول!)", "Premiere"),
    hunt=("~~der Premiere ist wichtig~~", "Die Premiere ist wichtig"),
    hunt_why="الألمانية: die Premiere (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schauspiel": dict(day=3, de="das Schauspiel", article="das", gender="das", plural="die Schauspiele",
    pluralRuleNote="محايد (das!) وجمعه die Schauspiele (علامة -e!).",
    ar=["المسرحية (العمل المسرحي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["spielen"],
    kollocation=("das Schauspiel sehen", "يشاهد المسرحية", "sehen"),
    sample=("Das Schauspiel ist schön.", "المسرحية جميلة."),
    gap=("Das ___ ist schön. (المسرحية!)", "Schauspiel"),
    hunt=("~~der Schauspiel ist schön~~", "Das Schauspiel ist schön"),
    hunt_why="الألمانية: das Schauspiel (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kuenstler": dict(day=3, de="der Künstler", article="der", gender="der", plural="die Künstler",
    pluralRuleNote="مذكّر (der!) وجمعه die Künstler (علامة «-» = مطابق!) — والمؤنث die Künstlerin.",
    ar=["الفنان"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["kunst"],
    kollocation=("der Künstler machen", "الفنان يعمل", "machen"),
    sample=("Der Künstler ist wichtig.", "الفنان مهم."),
    gap=("Der ___ ist wichtig. (الفنان!)", "Künstler"),
    hunt=("~~der Künstler ist wichtig~~", "Der Künstler ist wichtig"),
    hunt_why="الألمانية: der Künstler (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "kuenstlerisch": dict(day=3, de="künstlerisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (künstlerisch) — بلا جمع.",
    ar=["فني (إبداعي!)"], wordClass="adjective", phoneticRisks=["umlaut-u"], grammarRisks=[], wordFamily=["kuenstler"],
    sample=("Die Arbeit ist künstlerisch.", "العمل فني."),
    gap=("Die Arbeit ist ___. (فني!)", "künstlerisch"),
    hunt=("~~Die Arbeit ist künstlerisches~~", "Die Arbeit ist künstlerisch"),
    hunt_why="الصفة künstlerisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "song": dict(day=3, de="der Song", article="der", gender="der", plural="die Songs",
    pluralRuleNote="مذكّر (der!) وجمعه die Songs (علامة -s!).",
    ar=["الأغنية (السونغ!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["lied"],
    kollocation=("der Song hören", "يستمع للأغنية", "hören"),
    sample=("Der Song ist schön.", "الأغنية جميلة."),
    gap=("Der ___ ist schön. (الأغنية!)", "Song"),
    hunt=("~~der Song ist schön~~", "Der Song ist schön"),
    hunt_why="الألمانية: der Song (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "album": dict(day=3, de="das Album", article="das", gender="das", plural="die Alben",
    pluralRuleNote="محايد (das!) وجمعه die Alben (علامة -n!).",
    ar=["الألبوم"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["lied"],
    kollocation=("das Album hören", "يستمع للألبوم", "hören"),
    sample=("Das Album ist gut.", "الألبوم جيد."),
    gap=("Das ___ ist gut. (الألبوم!)", "Album"),
    hunt=("~~der Album ist gut~~", "Das Album ist gut"),
    hunt_why="الألمانية: das Album (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "playlist": dict(day=3, de="die Playlist", article="die", gender="die", plural="die Playlists",
    pluralRuleNote="مؤنثة (die!) وجمعها die Playlists (علامة -s!).",
    ar=["قائمة التشغيل"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["lied"],
    kollocation=("die Playlist hören", "يستمع لقائمة التشغيل", "hören"),
    sample=("Die Playlist ist gut.", "قائمة التشغيل جيدة."),
    gap=("Die ___ ist gut. (قائمة التشغيل!)", "Playlist"),
    hunt=("~~der Playlist ist gut~~", "Die Playlist ist gut"),
    hunt_why="الألمانية: die Playlist (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "filmen": dict(day=3, de="filmen", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (filmen) — بلا جمع.",
    ar=["يُصوّر (يسجّل فيديو!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["film"],
    forms={"praesens3s": "filmt", "praeteritum": "filmte", "perfekt": "hat gefilmt"},
    sample=("Der Kameramann filmt.", "مصوّر الكاميرا يُصوّر."),
    gap=("Der Kameramann ___. (يُصوّر!)", "filmt"),
    hunt=("~~Der Kameramann filmen~~", "Der Kameramann filmt"),
    hunt_why="الفعل مع der Kameramann (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "drehen": dict(day=3, de="drehen", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (drehen) — بلا جمع.",
    ar=["يُصوّر (يُنتج فيلماً!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["drehbuch"],
    forms={"praesens3s": "dreht", "praeteritum": "drehte", "perfekt": "hat gedreht"},
    sample=("Der Regisseur dreht.", "المخرج يُصوّر."),
    gap=("Der Regisseur ___. (يُصوّر!)", "dreht"),
    hunt=("~~Der Regisseur drehen~~", "Der Regisseur dreht"),
    hunt_why="الفعل مع der Regisseur (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "sponsor": dict(day=3, de="der Sponsor", article="der", gender="der", plural="die Sponsoren",
    pluralRuleNote="مذكّر (der!) وجمعه die Sponsoren (علامة -en! — n-Deklination!) — والمؤنث die Sponsorin.",
    ar=["الراعي (الجهة الممولة!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["sponsoring"],
    kollocation=("der Sponsor haben", "يملك الراعي", "haben"),
    sample=("Der Sponsor ist wichtig.", "الراعي مهم."),
    gap=("Der ___ ist wichtig. (الراعي!)", "Sponsor"),
    hunt=("~~der Sponsor ist wichtig~~", "Der Sponsor ist wichtig"),
    hunt_why="الألمانية: der Sponsor (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "finanzierung": dict(day=3, de="die Finanzierung", article="die", gender="die", plural="die Finanzierungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Finanzierungen (علامة -n!).",
    ar=["التمويل"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["finanzen"],
    kollocation=("die Finanzierung haben", "يملك التمويل", "haben"),
    sample=("Die Finanzierung ist wichtig.", "التمويل مهم."),
    gap=("Die ___ ist wichtig. (التمويل!)", "Finanzierung"),
    hunt=("~~der Finanzierung ist wichtig~~", "Die Finanzierung ist wichtig"),
    hunt_why="الألمانية: die Finanzierung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 4: Internet und digitale Medien (+15) ═══
  "livestream": dict(day=4, de="der Livestream", article="der", gender="der", plural="die Livestreams",
    pluralRuleNote="مذكّر (der!) وجمعه die Livestreams (علامة -s!).",
    ar=["البث المباشر"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["streamen"],
    kollocation=("der Livestream sehen", "يشاهد البث المباشر", "sehen"),
    sample=("Der Livestream ist neu.", "البث المباشر جديد."),
    gap=("Der ___ ist neu. (البث المباشر!)", "Livestream"),
    hunt=("~~der Livestream ist neu~~", "Der Livestream ist neu"),
    hunt_why="الألمانية: der Livestream (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "streamen": dict(day=4, de="streamen", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (streamen) — بلا جمع.",
    ar=["يُبثّ (يعرض عبر الإنترنت!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["livestream"],
    forms={"praesens3s": "streamt", "praeteritum": "streamte", "perfekt": "hat gestreamt"},
    sample=("Der Sender streamt.", "المحطة تُبثّ."),
    gap=("Der Sender ___. (يُبثّ!)", "streamt"),
    hunt=("~~Der Sender streamen~~", "Der Sender streamt"),
    hunt_why="الفعل مع der Sender (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "streaming": dict(day=4, de="das Streaming", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Streaming.",
    ar=["البث (التدفق!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["streamen"],
    kollocation=("das Streaming haben", "يملك البث", "haben"),
    sample=("Das Streaming ist neu.", "البث جديد."),
    gap=("Das ___ ist neu. (البث!)", "Streaming"),
    hunt=("~~der Streaming ist neu~~", "Das Streaming ist neu"),
    hunt_why="الألمانية: das Streaming (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "podcast": dict(day=4, de="der Podcast", article="der", gender="der", plural="die Podcasts",
    pluralRuleNote="مذكّر (der!) وجمعه die Podcasts (علامة -s!).",
    ar=["البودكاست (التسجيل الصوتي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["hoeren"],
    kollocation=("der Podcast hören", "يستمع للبودكاست", "hören"),
    sample=("Der Podcast ist gut.", "البودكاست جيد."),
    gap=("Der ___ ist gut. (البودكاست!)", "Podcast"),
    hunt=("~~der Podcast ist gut~~", "Der Podcast ist gut"),
    hunt_why="الألمانية: der Podcast (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "forum": dict(day=4, de="das Forum", article="das", gender="das", plural="die Foren",
    pluralRuleNote="محايد (das!) وجمعه die Foren (لاتيني!).",
    ar=["المنتدى (النقاش!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["diskussion"],
    kollocation=("das Forum haben", "يملك المنتدى", "haben"),
    sample=("Das Forum ist groß.", "المنتدى كبير."),
    gap=("Das ___ ist groß. (المنتدى!)", "Forum"),
    hunt=("~~der Forum ist groß~~", "Das Forum ist groß"),
    hunt_why="الألمانية: das Forum (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "medienkonsum": dict(day=4, de="der Medienkonsum", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Medienkonsum.",
    ar=["استهلاك الإعلام"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["medien"],
    kollocation=("der Medienkonsum haben", "يملك استهلاك الإعلام", "haben"),
    sample=("Der Medienkonsum ist hoch.", "استهلاك الإعلام مرتفع."),
    gap=("Der ___ ist hoch. (استهلاك الإعلام!)", "Medienkonsum"),
    hunt=("~~der Medienkonsum ist hoch~~", "Der Medienkonsum ist hoch"),
    hunt_why="الألمانية: der Medienkonsum (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "medienwelt": dict(day=4, de="die Medienwelt", article="die", gender="die", plural="die Medienwelten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Medienwelten (علامة -n!).",
    ar=["عالم الإعلام"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["medien"],
    kollocation=("die Medienwelt sehen", "يرى عالم الإعلام", "sehen"),
    sample=("Die Medienwelt ist groß.", "عالم الإعلام كبير."),
    gap=("Die ___ ist groß. (عالم الإعلام!)", "Medienwelt"),
    hunt=("~~der Medienwelt ist groß~~", "Die Medienwelt ist groß"),
    hunt_why="الألمانية: die Medienwelt (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "medienfreiheit": dict(day=4, de="die Medienfreiheit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -heit!) ويُستعمل عادةً بلا جمع: die Medienfreiheit.",
    ar=["حرية الإعلام"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["medien"],
    kollocation=("die Medienfreiheit schützen", "يحمي حرية الإعلام", "schützen"),
    sample=("Die Medienfreiheit ist wichtig.", "حرية الإعلام مهمة."),
    gap=("Die ___ ist wichtig. (حرية الإعلام!)", "Medienfreiheit"),
    hunt=("~~der Medienfreiheit ist wichtig~~", "Die Medienfreiheit ist wichtig"),
    hunt_why="الألمانية: die Medienfreiheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "informationsfreiheit": dict(day=4, de="die Informationsfreiheit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -heit!) ويُستعمل عادةً بلا جمع: die Informationsfreiheit.",
    ar=["حرية المعلومات"], wordClass="noun", phoneticRisks=["v-f","z"], grammarRisks=["needs-ein"], wordFamily=["information"],
    kollocation=("die Informationsfreiheit schützen", "يحمي حرية المعلومات", "schützen"),
    sample=("Die Informationsfreiheit ist wichtig.", "حرية المعلومات مهمة."),
    gap=("Die ___ ist wichtig. (حرية المعلومات!)", "Informationsfreiheit"),
    hunt=("~~der Informationsfreiheit ist wichtig~~", "Die Informationsfreiheit ist wichtig"),
    hunt_why="الألمانية: die Informationsfreiheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "journalismus": dict(day=4, de="der Journalismus", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Journalismus.",
    ar=["الصحافة (المهنة!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["journalist"],
    kollocation=("der Journalismus machen", "يقوم بالصحافة", "machen"),
    sample=("Der Journalismus ist wichtig.", "الصحافة مهمة."),
    gap=("Der ___ ist wichtig. (الصحافة!)", "Journalismus"),
    hunt=("~~der Journalismus ist wichtig~~", "Der Journalismus ist wichtig"),
    hunt_why="الألمانية: der Journalismus (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "medienwissenschaft": dict(day=4, de="die Medienwissenschaft", article="die", gender="die", plural="die Medienwissenschaften",
    pluralRuleNote="مؤنثة (die!) وجمعها die Medienwissenschaften (علامة -n!).",
    ar=["علم الإعلام"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["medien"],
    kollocation=("die Medienwissenschaft haben", "يملك علم الإعلام", "haben"),
    sample=("Die Medienwissenschaft ist wichtig.", "علم الإعلام مهم."),
    gap=("Die ___ ist wichtig. (علم الإعلام!)", "Medienwissenschaft"),
    hunt=("~~der Medienwissenschaft ist wichtig~~", "Die Medienwissenschaft ist wichtig"),
    hunt_why="الألمانية: die Medienwissenschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "agentur": dict(day=4, de="die Agentur", article="die", gender="die", plural="die Agenturen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Agenturen (علامة -n!).",
    ar=["الوكالة (الإعلامية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["agent"],
    kollocation=("die Agentur haben", "يملك الوكالة", "haben"),
    sample=("Die Agentur ist wichtig.", "الوكالة مهمة."),
    gap=("Die ___ ist wichtig. (الوكالة!)", "Agentur"),
    hunt=("~~der Agentur ist wichtig~~", "Die Agentur ist wichtig"),
    hunt_why="الألمانية: die Agentur (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "archiv": dict(day=4, de="das Archiv", article="das", gender="das", plural="die Archive",
    pluralRuleNote="محايد (das!) وجمعه die Archive (علامة -e!).",
    ar=["الأرشيف (السجل!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["archivieren"],
    kollocation=("das Archiv haben", "يملك الأرشيف", "haben"),
    sample=("Das Archiv ist groß.", "الأرشيف كبير."),
    gap=("Das ___ ist groß. (الأرشيف!)", "Archiv"),
    hunt=("~~der Archiv ist groß~~", "Das Archiv ist groß"),
    hunt_why="الألمانية: das Archiv (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "datenbank": dict(day=4, de="die Datenbank", article="die", gender="die", plural="die Datenbanken",
    pluralRuleNote="مؤنثة (die!) وجمعها die Datenbanken (علامة -n!).",
    ar=["قاعدة البيانات"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["daten"],
    kollocation=("die Datenbank haben", "يملك قاعدة البيانات", "haben"),
    sample=("Die Datenbank ist wichtig.", "قاعدة البيانات مهمة."),
    gap=("Die ___ ist wichtig. (قاعدة البيانات!)", "Datenbank"),
    hunt=("~~der Datenbank ist wichtig~~", "Die Datenbank ist wichtig"),
    hunt_why="الألمانية: die Datenbank (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "mikrofon": dict(day=4, de="das Mikrofon", article="das", gender="das", plural="die Mikrofone",
    pluralRuleNote="محايد (das!) وجمعه die Mikrofone (علامة -e!).",
    ar=["الميكروفون"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["ton"],
    kollocation=("das Mikrofon haben", "يملك الميكروفون", "haben"),
    sample=("Das Mikrofon ist wichtig.", "الميكروفون مهم."),
    gap=("Das ___ ist wichtig. (الميكروفون!)", "Mikrofon"),
    hunt=("~~der Mikrofon ist wichtig~~", "Das Mikrofon ist wichtig"),
    hunt_why="الألمانية: das Mikrofon (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 5: Meinung und Wahrheit (+15) ═══
  "debatte": dict(day=5, de="die Debatte", article="die", gender="die", plural="die Debatten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Debatten (علامة -n!).",
    ar=["النقاش (المناظرة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["diskutieren"],
    kollocation=("die Debatte haben", "يملك النقاش", "haben"),
    sample=("Die Debatte ist wichtig.", "النقاش مهم."),
    gap=("Die ___ ist wichtig. (النقاش!)", "Debatte"),
    hunt=("~~der Debatte ist wichtig~~", "Die Debatte ist wichtig"),
    hunt_why="الألمانية: die Debatte (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "lob": dict(day=5, de="das Lob", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Lob.",
    ar=["المديح (الثناء!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["loben"],
    kollocation=("das Lob haben", "يملك المديح", "haben"),
    sample=("Das Lob ist gut.", "المديح جيد."),
    gap=("Das ___ ist gut. (المديح!)", "Lob"),
    hunt=("~~der Lob ist gut~~", "Das Lob ist gut"),
    hunt_why="الألمانية: das Lob (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "tadel": dict(day=5, de="der Tadel", article="der", gender="der", plural="die Tadel",
    pluralRuleNote="مذكّر (der!) وجمعه die Tadel (علامة «-» = مطابق!).",
    ar=["اللوم (التوبيخ!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["tadeln"],
    kollocation=("der Tadel haben", "يملك اللوم", "haben"),
    sample=("Der Tadel ist schlecht.", "اللوم سيء."),
    gap=("Der ___ ist schlecht. (اللوم!)", "Tadel"),
    hunt=("~~der Tadel ist schlecht~~", "Der Tadel ist schlecht"),
    hunt_why="الألمانية: der Tadel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "meinungsfreiheit": dict(day=5, de="die Meinungsfreiheit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -heit!) ويُستعمل عادةً بلا جمع: die Meinungsfreiheit.",
    ar=["حرية الرأي"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["meinung"],
    kollocation=("die Meinungsfreiheit schützen", "يحمي حرية الرأي", "schützen"),
    sample=("Die Meinungsfreiheit ist wichtig.", "حرية الرأي مهمة."),
    gap=("Die ___ ist wichtig. (حرية الرأي!)", "Meinungsfreiheit"),
    hunt=("~~der Meinungsfreiheit ist wichtig~~", "Die Meinungsfreiheit ist wichtig"),
    hunt_why="الألمانية: die Meinungsfreiheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "pressefreiheit": dict(day=5, de="die Pressefreiheit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -heit!) ويُستعمل عادةً بلا جمع: die Pressefreiheit.",
    ar=["حرية الصحافة"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["presse"],
    kollocation=("die Pressefreiheit schützen", "يحمي حرية الصحافة", "schützen"),
    sample=("Die Pressefreiheit ist wichtig.", "حرية الصحافة مهمة."),
    gap=("Die ___ ist wichtig. (حرية الصحافة!)", "Pressefreiheit"),
    hunt=("~~der Pressefreiheit ist wichtig~~", "Die Pressefreiheit ist wichtig"),
    hunt_why="الألمانية: die Pressefreiheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "manipulation": dict(day=5, de="die Manipulation", article="die", gender="die", plural="die Manipulationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Manipulationen (علامة -n!).",
    ar=["التلاعب (التضليل!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["manipulieren"],
    kollocation=("die Manipulation sehen", "يرى التلاعب", "sehen"),
    sample=("Die Manipulation ist schlecht.", "التلاعب سيء."),
    gap=("Die ___ ist schlecht. (التلاعب!)", "Manipulation"),
    hunt=("~~der Manipulation ist schlecht~~", "Die Manipulation ist schlecht"),
    hunt_why="الألمانية: die Manipulation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "objektiv": dict(day=5, de="objektiv", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (objektiv) — بلا جمع.",
    ar=["موضوعي (محايد!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["objekt"],
    sample=("Der Bericht ist objektiv.", "التقرير موضوعي."),
    gap=("Der Bericht ist ___. (موضوعي!)", "objektiv"),
    hunt=("~~Der Bericht ist objektives~~", "Der Bericht ist objektiv"),
    hunt_why="الصفة objektiv تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "subjektiv": dict(day=5, de="subjektiv", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (subjektiv) — بلا جمع.",
    ar=["ذاتي (شخصي!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["subjekt"],
    sample=("Die Meinung ist subjektiv.", "الرأي ذاتي."),
    gap=("Die Meinung ist ___. (ذاتي!)", "subjektiv"),
    hunt=("~~Die Meinung ist subjektives~~", "Die Meinung ist subjektiv"),
    hunt_why="الصفة subjektiv تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "neutral": dict(day=5, de="neutral", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (neutral) — بلا جمع.",
    ar=["محايد (بلا انحياز!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["neutralitaet"],
    sample=("Der Bericht ist neutral.", "التقرير محايد."),
    gap=("Der Bericht ist ___. (محايد!)", "neutral"),
    hunt=("~~Der Bericht ist neutrales~~", "Der Bericht ist neutral"),
    hunt_why="الصفة neutral تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "parteiisch": dict(day=5, de="parteiisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (parteiisch) — بلا جمع.",
    ar=["متحيّز (منحاز!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["partei"],
    sample=("Der Bericht ist parteiisch.", "التقرير متحيّز."),
    gap=("Der Bericht ist ___. (متحيّز!)", "parteiisch"),
    hunt=("~~Der Bericht ist parteiisches~~", "Der Bericht ist parteiisch"),
    hunt_why="الصفة parteiisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "einseitig": dict(day=5, de="einseitig", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (einseitig) — بلا جمع.",
    ar=["أحادي الجانب (متحيّز!)"], wordClass="adjective", phoneticRisks=["ig-ending"], grammarRisks=[], wordFamily=["seite"],
    sample=("Der Bericht ist einseitig.", "التقرير أحادي الجانب."),
    gap=("Der Bericht ist ___. (أحادي الجانب!)", "einseitig"),
    hunt=("~~Der Bericht ist einseitiges~~", "Der Bericht ist einseitig"),
    hunt_why="الصفة einseitig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "vielseitig": dict(day=5, de="vielseitig", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (vielseitig) — بلا جمع.",
    ar=["متعدد الجوانب (شامل!)"], wordClass="adjective", phoneticRisks=["ig-ending"], grammarRisks=[], wordFamily=["seite"],
    sample=("Der Bericht ist vielseitig.", "التقرير متعدد الجوانب."),
    gap=("Der Bericht ist ___. (متعدد الجوانب!)", "vielseitig"),
    hunt=("~~Der Bericht ist vielseitiges~~", "Der Bericht ist vielseitig"),
    hunt_why="الصفة vielseitig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "skandal": dict(day=5, de="der Skandal", article="der", gender="der", plural="die Skandale",
    pluralRuleNote="مذكّر (der!) وجمعه die Skandale (علامة -e!).",
    ar=["الفضيحة"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["skandaloes"],
    kollocation=("der Skandal sehen", "يرى الفضيحة", "sehen"),
    sample=("Der Skandal ist schlecht.", "الفضيحة سيئة."),
    gap=("Der ___ ist schlecht. (الفضيحة!)", "Skandal"),
    hunt=("~~der Skandal ist schlecht~~", "Der Skandal ist schlecht"),
    hunt_why="الألمانية: der Skandal (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "aufdeckung": dict(day=5, de="die Aufdeckung", article="die", gender="die", plural="die Aufdeckungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Aufdeckungen (علامة -n!).",
    ar=["الكشف (الفضح!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["aufdecken"],
    kollocation=("die Aufdeckung sehen", "يرى الكشف", "sehen"),
    sample=("Die Aufdeckung ist wichtig.", "الكشف مهم."),
    gap=("Die ___ ist wichtig. (الكشف!)", "Aufdeckung"),
    hunt=("~~der Aufdeckung ist wichtig~~", "Die Aufdeckung ist wichtig"),
    hunt_why="الألمانية: die Aufdeckung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "propaganda": dict(day=5, de="die Propaganda", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Propaganda.",
    ar=["الدعاية (التضليل!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["propagieren"],
    kollocation=("die Propaganda sehen", "يرى الدعاية", "sehen"),
    sample=("Die Propaganda ist schlecht.", "الدعاية سيئة."),
    gap=("Die ___ ist schlecht. (الدعاية!)", "Propaganda"),
    hunt=("~~der Propaganda ist schlecht~~", "Die Propaganda ist schlecht"),
    hunt_why="الألمانية: die Propaganda (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 6: Fakt und Image (+3) ═══
  "fakt": dict(day=6, de="der Fakt", article="der", gender="der", plural="die Fakten",
    pluralRuleNote="مذكّر (der!) وجمعه die Fakten (علامة -en! — n-Deklination!).",
    ar=["الحقيقة (الواقعة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["faktisch"],
    kollocation=("der Fakt haben", "يملك الحقيقة", "haben"),
    sample=("Der Fakt ist wichtig.", "الحقيقة مهمة."),
    gap=("Der ___ ist wichtig. (الحقيقة!)", "Fakt"),
    hunt=("~~der Fakt ist wichtig~~", "Der Fakt ist wichtig"),
    hunt_why="الألمانية: der Fakt (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "image": dict(day=6, de="das Image", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Image.",
    ar=["الصورة (الهوية العامة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["image"],
    kollocation=("das Image haben", "يملك الصورة", "haben"),
    sample=("Das Image ist wichtig.", "الصورة مهمة."),
    gap=("Das ___ ist wichtig. (الصورة!)", "Image"),
    hunt=("~~der Image ist wichtig~~", "Das Image ist wichtig"),
    hunt_why="الألمانية: das Image (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "verbreitung": dict(day=6, de="die Verbreitung", article="die", gender="die", plural="die Verbreitungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Verbreitungen (علامة -n!).",
    ar=["الانتشار (التعميم!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["verbreiten"],
    kollocation=("die Verbreitung haben", "يملك الانتشار", "haben"),
    sample=("Die Verbreitung ist groß.", "الانتشار كبير."),
    gap=("Die ___ ist groß. (الانتشار!)", "Verbreitung"),
    hunt=("~~der Verbreitung ist groß~~", "Die Verbreitung ist groß"),
    hunt_why="الألمانية: die Verbreitung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
}


if __name__ == "__main__":
    import sys
    build_words(None)
    patch_lessons()
    build_audio()
    print("DONE")
