# -*- coding: utf-8 -*-
"""D614 · توسعة المحتوى B2 — b2-u4 «Medien» (3→18/6 = +78!) · RUN ONCE!"""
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
        day = f"b2-u5-d{w['day']}"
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
        lid = f"b2-u5-d{day}"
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
                "textDe": text, "priority": "P2", "lessonRefs": [f"b2-u5-d{w['day']}"], **m,
            })
            added += 1
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"word audio: +{added} (القديم لم يُمس)")


THEMA = "Wirtschaft"

SPEAK_MODEL = {
    1: ["Heute haben wir viele neue Wörter zur Wirtschaft: Wirtschaftswachstum, Inflation und Rezession.",
        "Das Wirtschaftswachstum ist wichtig. Die Inflation ist hoch. Die Rezession ist schwer."],
    2: ["Heute haben wir viele neue Wörter zum Geld: Währung, Zentralbank und Bankkonto.",
        "Die Währung ist stabil. Die Zentralbank ist wichtig. Das Bankkonto ist neu."],
    3: ["Heute haben wir viele neue Wörter zum Handel: Export, Import und Embargo.",
        "Der Export ist wichtig. Der Import ist groß. Das Embargo ist schwer."],
    4: ["Heute haben wir viele neue Wörter zum Unternehmen: Gründung, Aktie und Börse.",
        "Die Gründung ist wichtig. Die Aktie ist gut. Die Börse ist offen."],
    5: ["Heute haben wir viele neue Wörter zur Arbeit: Mindestlohn, Gewerkschaft und Streik.",
        "Der Mindestlohn ist fair. Die Gewerkschaft ist wichtig. Der Streik ist laut."],
    6: ["Heute haben wir drei neue Wörter: Marketing, Kaufkraft und Logistik.",
        "Das Marketing ist wichtig. Die Kaufkraft ist groß. Die Logistik ist gut."],
}

CRITERIA_FIX = {
    f"b2-u5-d{d}": [("كلمات اليوم الثلاث كلها", "كلمات اليوم الثمانية عشرة كلها")] for d in range(1, 6)
}
CRITERIA_FIX["b2-u5-d6"] = [("كلمات اليوم الثلاث كلها", "كلمات اليوم الست كلها")]

WORDS = {
  # ═══ اليوم 1: Wirtschaft und Wachstum (+15) ═══
  "wirtschaftswachstum": dict(day=1, de="das Wirtschaftswachstum", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Wirtschaftswachstum.",
    ar=["النمو الاقتصادي"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["wirtschaft"],
    kollocation=("das Wirtschaftswachstum haben", "يملك النمو الاقتصادي", "haben"),
    sample=("Das Wirtschaftswachstum ist wichtig.", "النمو الاقتصادي مهم."),
    gap=("Das ___ ist wichtig. (النمو الاقتصادي!)", "Wirtschaftswachstum"),
    hunt=("~~der Wirtschaftswachstum ist wichtig~~", "Das Wirtschaftswachstum ist wichtig"),
    hunt_why="الألمانية: das Wirtschaftswachstum (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wirtschaftskrise": dict(day=1, de="die Wirtschaftskrise", article="die", gender="die", plural="die Wirtschaftskrisen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Wirtschaftskrisen (علامة -n!).",
    ar=["الأزمة الاقتصادية"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["krise"],
    kollocation=("die Wirtschaftskrise sehen", "يرى الأزمة الاقتصادية", "sehen"),
    sample=("Die Wirtschaftskrise ist schwer.", "الأزمة الاقتصادية صعبة."),
    gap=("Die ___ ist schwer. (الأزمة الاقتصادية!)", "Wirtschaftskrise"),
    hunt=("~~der Wirtschaftskrise ist schwer~~", "Die Wirtschaftskrise ist schwer"),
    hunt_why="الألمانية: die Wirtschaftskrise (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wirtschaftspolitik": dict(day=1, de="die Wirtschaftspolitik", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Wirtschaftspolitik.",
    ar=["السياسة الاقتصادية"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["politik"],
    kollocation=("die Wirtschaftspolitik machen", "يقوم بالسياسة الاقتصادية", "machen"),
    sample=("Die Wirtschaftspolitik ist wichtig.", "السياسة الاقتصادية مهمة."),
    gap=("Die ___ ist wichtig. (السياسة الاقتصادية!)", "Wirtschaftspolitik"),
    hunt=("~~der Wirtschaftspolitik ist wichtig~~", "Die Wirtschaftspolitik ist wichtig"),
    hunt_why="الألمانية: die Wirtschaftspolitik (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wirtschaftssystem": dict(day=1, de="das Wirtschaftssystem", article="das", gender="das", plural="die Wirtschaftssysteme",
    pluralRuleNote="محايد (das!) وجمعه die Wirtschaftssysteme (علامة -e!).",
    ar=["النظام الاقتصادي"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["system"],
    kollocation=("das Wirtschaftssystem haben", "يملك النظام الاقتصادي", "haben"),
    sample=("Das Wirtschaftssystem ist komplex.", "النظام الاقتصادي معقّد."),
    gap=("Das ___ ist komplex. (النظام الاقتصادي!)", "Wirtschaftssystem"),
    hunt=("~~der Wirtschaftssystem ist komplex~~", "Das Wirtschaftssystem ist komplex"),
    hunt_why="الألمانية: das Wirtschaftssystem (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "volkswirtschaft": dict(day=1, de="die Volkswirtschaft", article="die", gender="die", plural="die Volkswirtschaften",
    pluralRuleNote="مؤنثة (die!) وجمعها die Volkswirtschaften (علامة -n!).",
    ar=["الاقتصاد الوطني"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["wirtschaft"],
    kollocation=("die Volkswirtschaft haben", "يملك الاقتصاد الوطني", "haben"),
    sample=("Die Volkswirtschaft ist stark.", "الاقتصاد الوطني قوي."),
    gap=("Die ___ ist stark. (الاقتصاد الوطني!)", "Volkswirtschaft"),
    hunt=("~~der Volkswirtschaft ist stark~~", "Die Volkswirtschaft ist stark"),
    hunt_why="الألمانية: die Volkswirtschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "betriebswirtschaft": dict(day=1, de="die Betriebswirtschaft", article="die", gender="die", plural="die Betriebswirtschaften",
    pluralRuleNote="مؤنثة (die!) وجمعها die Betriebswirtschaften (علامة -n!).",
    ar=["إدارة الأعمال"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["betrieb"],
    kollocation=("die Betriebswirtschaft haben", "يملك إدارة الأعمال", "haben"),
    sample=("Die Betriebswirtschaft ist wichtig.", "إدارة الأعمال مهمة."),
    gap=("Die ___ ist wichtig. (إدارة الأعمال!)", "Betriebswirtschaft"),
    hunt=("~~der Betriebswirtschaft ist wichtig~~", "Die Betriebswirtschaft ist wichtig"),
    hunt_why="الألمانية: die Betriebswirtschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "marktwirtschaft": dict(day=1, de="die Marktwirtschaft", article="die", gender="die", plural="die Marktwirtschaften",
    pluralRuleNote="مؤنثة (die!) وجمعها die Marktwirtschaften (علامة -n!).",
    ar=["اقتصاد السوق"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["markt"],
    kollocation=("die Marktwirtschaft haben", "يملك اقتصاد السوق", "haben"),
    sample=("Die Marktwirtschaft ist frei.", "اقتصاد السوق حر."),
    gap=("Die ___ ist frei. (اقتصاد السوق!)", "Marktwirtschaft"),
    hunt=("~~der Marktwirtschaft ist frei~~", "Die Marktwirtschaft ist frei"),
    hunt_why="الألمانية: die Marktwirtschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "inflation": dict(day=1, de="die Inflation", article="die", gender="die", plural="die Inflationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Inflationen (علامة -n!).",
    ar=["التضخم (الاقتصادي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["inflationaer"],
    kollocation=("die Inflation haben", "يملك التضخم", "haben"),
    sample=("Die Inflation ist hoch.", "التضخم مرتفع."),
    gap=("Die ___ ist hoch. (التضخم!)", "Inflation"),
    hunt=("~~der Inflation ist hoch~~", "Die Inflation ist hoch"),
    hunt_why="الألمانية: die Inflation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "deflation": dict(day=1, de="die Deflation", article="die", gender="die", plural="die Deflationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Deflationen (علامة -n!).",
    ar=["الانكماش (الاقتصادي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["deflationaer"],
    kollocation=("die Deflation haben", "يملك الانكماش", "haben"),
    sample=("Die Deflation ist schlecht.", "الانكماش سيء."),
    gap=("Die ___ ist schlecht. (الانكماش!)", "Deflation"),
    hunt=("~~der Deflation ist schlecht~~", "Die Deflation ist schlecht"),
    hunt_why="الألمانية: die Deflation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "rezession": dict(day=1, de="die Rezession", article="die", gender="die", plural="die Rezessionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Rezessionen (علامة -n!).",
    ar=["الركود (الاقتصادي!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["rezessiv"],
    kollocation=("die Rezession sehen", "يرى الركود", "sehen"),
    sample=("Die Rezession ist schwer.", "الركود صعب."),
    gap=("Die ___ ist schwer. (الركود!)", "Rezession"),
    hunt=("~~der Rezession ist schwer~~", "Die Rezession ist schwer"),
    hunt_why="الألمانية: die Rezession (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "konjunktur": dict(day=1, de="die Konjunktur", article="die", gender="die", plural="die Konjunkturen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Konjunkturen (علامة -n!).",
    ar=["النشاط الاقتصادي (الرواج!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["konjunkturell"],
    kollocation=("die Konjunktur haben", "يملك النشاط الاقتصادي", "haben"),
    sample=("Die Konjunktur ist gut.", "النشاط الاقتصادي جيد."),
    gap=("Die ___ ist gut. (النشاط الاقتصادي!)", "Konjunktur"),
    hunt=("~~der Konjunktur ist gut~~", "Die Konjunktur ist gut"),
    hunt_why="الألمانية: die Konjunktur (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wirtschaftslage": dict(day=1, de="die Wirtschaftslage", article="die", gender="die", plural="die Wirtschaftslagen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Wirtschaftslagen (علامة -n!).",
    ar=["الوضع الاقتصادي"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["lage"],
    kollocation=("die Wirtschaftslage sehen", "يرى الوضع الاقتصادي", "sehen"),
    sample=("Die Wirtschaftslage ist stabil.", "الوضع الاقتصادي مستقر."),
    gap=("Die ___ ist stabil. (الوضع الاقتصادي!)", "Wirtschaftslage"),
    hunt=("~~der Wirtschaftslage ist stabil~~", "Die Wirtschaftslage ist stabil"),
    hunt_why="الألمانية: die Wirtschaftslage (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wirtschaftszweig": dict(day=1, de="der Wirtschaftszweig", article="der", gender="der", plural="die Wirtschaftszweige",
    pluralRuleNote="مذكّر (der!) وجمعه die Wirtschaftszweige (علامة -e!).",
    ar=["الفرع الاقتصادي"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["zweig"],
    kollocation=("der Wirtschaftszweig haben", "يملك الفرع الاقتصادي", "haben"),
    sample=("Der Wirtschaftszweig ist wichtig.", "الفرع الاقتصادي مهم."),
    gap=("Der ___ ist wichtig. (الفرع الاقتصادي!)", "Wirtschaftszweig"),
    hunt=("~~der Wirtschaftszweig ist wichtig~~", "Der Wirtschaftszweig ist wichtig"),
    hunt_why="الألمانية: der Wirtschaftszweig (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "wirtschaftsordnung": dict(day=1, de="die Wirtschaftsordnung", article="die", gender="die", plural="die Wirtschaftsordnungen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Wirtschaftsordnungen (علامة -n!).",
    ar=["النظام الاقتصادي (الترتيب!)"], wordClass="noun", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["ordnung"],
    kollocation=("die Wirtschaftsordnung haben", "يملك النظام الاقتصادي", "haben"),
    sample=("Die Wirtschaftsordnung ist klar.", "النظام الاقتصادي واضح."),
    gap=("Die ___ ist klar. (النظام الاقتصادي!)", "Wirtschaftsordnung"),
    hunt=("~~der Wirtschaftsordnung ist klar~~", "Die Wirtschaftsordnung ist klar"),
    hunt_why="الألمانية: die Wirtschaftsordnung (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wirtschaftlich": dict(day=1, de="wirtschaftlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (wirtschaftlich) — بلا جمع.",
    ar=["اقتصادي (متعلق بالاقتصاد!)"], wordClass="adjective", phoneticRisks=["w-v", "ch-ach-laut"], grammarRisks=[], wordFamily=["wirtschaft"],
    sample=("Die Lage ist wirtschaftlich gut.", "الوضع اقتصادياً جيد."),
    gap=("Die Lage ist ___ gut. (اقتصادياً!)", "wirtschaftlich"),
    hunt=("~~Die Lage ist wirtschaftliches gut~~", "Die Lage ist wirtschaftlich gut"),
    hunt_why="الصفة wirtschaftlich تبقى كما هي! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 2: Geld und Banken (+15) ═══
  "waehrung": dict(day=2, de="die Währung", article="die", gender="die", plural="die Währungen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Währungen (علامة -n!).",
    ar=["العملة (النقود!)"], wordClass="noun", phoneticRisks=["w-v", "umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["waehren"],
    kollocation=("die Währung haben", "يملك العملة", "haben"),
    sample=("Die Währung ist stabil.", "العملة مستقرة."),
    gap=("Die ___ ist stabil. (العملة!)", "Währung"),
    hunt=("~~der Währung ist stabil~~", "Die Währung ist stabil"),
    hunt_why="الألمانية: die Währung (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wechselkurs": dict(day=2, de="der Wechselkurs", article="der", gender="der", plural="die Wechselkurse",
    pluralRuleNote="مذكّر (der!) وجمعه die Wechselkurse (علامة -e!).",
    ar=["سعر الصرف"], wordClass="noun", phoneticRisks=["w-v", "r-uvular"], grammarRisks=["needs-ein"], wordFamily=["wechseln"],
    kollocation=("der Wechselkurs haben", "يملك سعر الصرف", "haben"),
    sample=("Der Wechselkurs ist gut.", "سعر الصرف جيد."),
    gap=("Der ___ ist gut. (سعر الصرف!)", "Wechselkurs"),
    hunt=("~~der Wechselkurs ist gut~~", "Der Wechselkurs ist gut"),
    hunt_why="الألمانية: der Wechselkurs (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "zentralbank": dict(day=2, de="die Zentralbank", article="die", gender="die", plural="die Zentralbanken",
    pluralRuleNote="مؤنثة (die!) وجمعها die Zentralbanken (علامة -n!).",
    ar=["البنك المركزي"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["zentral"],
    kollocation=("die Zentralbank haben", "يملك البنك المركزي", "haben"),
    sample=("Die Zentralbank ist wichtig.", "البنك المركزي مهم."),
    gap=("Die ___ ist wichtig. (البنك المركزي!)", "Zentralbank"),
    hunt=("~~der Zentralbank ist wichtig~~", "Die Zentralbank ist wichtig"),
    hunt_why="الألمانية: die Zentralbank (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "geldpolitik": dict(day=2, de="die Geldpolitik", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Geldpolitik.",
    ar=["السياسة النقدية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["politik"],
    kollocation=("die Geldpolitik machen", "يقوم بالسياسة النقدية", "machen"),
    sample=("Die Geldpolitik ist wichtig.", "السياسة النقدية مهمة."),
    gap=("Die ___ ist wichtig. (السياسة النقدية!)", "Geldpolitik"),
    hunt=("~~der Geldpolitik ist wichtig~~", "Die Geldpolitik ist wichtig"),
    hunt_why="الألمانية: die Geldpolitik (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "bankkonto": dict(day=2, de="das Bankkonto", article="das", gender="das", plural="die Bankkonten",
    pluralRuleNote="محايد (das!) وجمعه die Bankkonten (لاتيني -o→en! — n-Deklination!).",
    ar=["الحساب البنكي"], wordClass="noun", phoneticRisks=["double-consonant"], grammarRisks=["needs-ein"], wordFamily=["konto"],
    kollocation=("das Bankkonto haben", "يملك الحساب البنكي", "haben"),
    sample=("Das Bankkonto ist wichtig.", "الحساب البنكي مهم."),
    gap=("Das ___ ist wichtig. (الحساب البنكي!)", "Bankkonto"),
    hunt=("~~der Bankkonto ist wichtig~~", "Das Bankkonto ist wichtig"),
    hunt_why="الألمانية: das Bankkonto (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "finanzamt": dict(day=2, de="das Finanzamt", article="das", gender="das", plural="die Finanzämter",
    pluralRuleNote="محايد (das!) وجمعه die Finanzämter (umlaut + er!).",
    ar=["مصلحة الضرائب (المالية!)"], wordClass="noun", phoneticRisks=["z", "umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["finanz"],
    kollocation=("das Finanzamt haben", "يملك مصلحة الضرائب", "haben"),
    sample=("Das Finanzamt ist wichtig.", "مصلحة الضرائب مهمة."),
    gap=("Das ___ ist wichtig. (مصلحة الضرائب!)", "Finanzamt"),
    hunt=("~~der Finanzamt ist wichtig~~", "Das Finanzamt ist wichtig"),
    hunt_why="الألمانية: das Finanzamt (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schuldner": dict(day=2, de="der Schuldner", article="der", gender="der", plural="die Schuldner",
    pluralRuleNote="مذكّر (der!) وجمعه die Schuldner (علامة «-» = مطابق!).",
    ar=["المدين (المُقرض!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schuld"],
    kollocation=("der Schuldner haben", "يملك المدين", "haben"),
    sample=("Der Schuldner ist der Mann.", "المدين هو الرجل."),
    gap=("Der ___ ist der Mann. (المدين!)", "Schuldner"),
    hunt=("~~der Schuldner ist der Mann~~", "Der Schuldner ist der Mann"),
    hunt_why="الألمانية: der Schuldner (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "glaeubiger": dict(day=2, de="der Gläubiger", article="der", gender="der", plural="die Gläubiger",
    pluralRuleNote="مذكّر (der!) وجمعه die Gläubiger (علامة «-» = مطابق!).",
    ar=["الدائن (الدائنة!)"], wordClass="noun", phoneticRisks=["ig-ending", "umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["glauben"],
    kollocation=("der Gläubiger haben", "يملك الدائن", "haben"),
    sample=("Der Gläubiger ist der Mann.", "الدائن هو الرجل."),
    gap=("Der ___ ist der Mann. (الدائن!)", "Gläubiger"),
    hunt=("~~der Gläubiger ist der Mann~~", "Der Gläubiger ist der Mann"),
    hunt_why="الألمانية: der Gläubiger (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "insolvenz": dict(day=2, de="die Insolvenz", article="die", gender="die", plural="die Insolvenzen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Insolvenzen (علامة -n!).",
    ar=["الإفلاس (الإعسار!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["insolvent"],
    kollocation=("die Insolvenz haben", "يملك الإفلاس", "haben"),
    sample=("Die Insolvenz ist schwer.", "الإفلاس صعب."),
    gap=("Die ___ ist schwer. (الإفلاس!)", "Insolvenz"),
    hunt=("~~der Insolvenz ist schwer~~", "Die Insolvenz ist schwer"),
    hunt_why="الألمانية: die Insolvenz (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "bankrott": dict(day=2, de="der Bankrott", article="der", gender="der", plural="die Bankrotte",
    pluralRuleNote="مذكّر (der!) وجمعه die Bankrotte (علامة -e!).",
    ar=["الإفلاس (الانهيار!)"], wordClass="noun", phoneticRisks=["double-consonant"], grammarRisks=["needs-ein"], wordFamily=["bankrott"],
    kollocation=("der Bankrott sehen", "يرى الإفلاس", "sehen"),
    sample=("Der Bankrott ist schwer.", "الإفلاس صعب."),
    gap=("Der ___ ist schwer. (الإفلاس!)", "Bankrott"),
    hunt=("~~der Bankrott ist schwer~~", "Der Bankrott ist schwer"),
    hunt_why="الألمانية: der Bankrott (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "wertpapier": dict(day=2, de="das Wertpapier", article="das", gender="das", plural="die Wertpapiere",
    pluralRuleNote="محايد (das!) وجمعه die Wertpapiere (علامة -e!).",
    ar=["الورقة المالية (السند!)"], wordClass="noun", phoneticRisks=["w-v", "v-f"], grammarRisks=["needs-ein"], wordFamily=["wert"],
    kollocation=("das Wertpapier haben", "يملك الورقة المالية", "haben"),
    sample=("Das Wertpapier ist wichtig.", "الورقة المالية مهمة."),
    gap=("Das ___ ist wichtig. (الورقة المالية!)", "Wertpapier"),
    hunt=("~~der Wertpapier ist wichtig~~", "Das Wertpapier ist wichtig"),
    hunt_why="الألمانية: das Wertpapier (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "vermoegen": dict(day=2, de="das Vermögen", article="das", gender="das", plural="die Vermögen",
    pluralRuleNote="محايد (das!) وجمعه die Vermögen (علامة «-» = مطابق!).",
    ar=["الثروة (المال!)"], wordClass="noun", phoneticRisks=["v-f", "umlaut-o"], grammarRisks=["needs-ein"], wordFamily=["vermoegen"],
    kollocation=("das Vermögen haben", "يملك الثروة", "haben"),
    sample=("Das Vermögen ist groß.", "الثروة كبيرة."),
    gap=("Das ___ ist groß. (الثروة!)", "Vermögen"),
    hunt=("~~der Vermögen ist groß~~", "Das Vermögen ist groß"),
    hunt_why="الألمانية: das Vermögen (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "erbschaft": dict(day=2, de="die Erbschaft", article="die", gender="die", plural="die Erbschaften",
    pluralRuleNote="مؤنثة (die!) وجمعها die Erbschaften (علامة -n!).",
    ar=["الإرث (الميراث!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["erben"],
    kollocation=("die Erbschaft haben", "يملك الإرث", "haben"),
    sample=("Die Erbschaft ist wichtig.", "الإرث مهم."),
    gap=("Die ___ ist wichtig. (الإرث!)", "Erbschaft"),
    hunt=("~~der Erbschaft ist wichtig~~", "Die Erbschaft ist wichtig"),
    hunt_why="الألمانية: die Erbschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "sozialabgabe": dict(day=2, de="die Sozialabgabe", article="die", gender="die", plural="die Sozialabgaben",
    pluralRuleNote="مؤنثة (die!) وجمعها die Sozialabgaben (علامة -n!).",
    ar=["الرسوم الاجتماعية (الاقتطاعات!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["abgabe"],
    kollocation=("die Sozialabgabe haben", "يملك الرسوم الاجتماعية", "haben"),
    sample=("Die Sozialabgabe ist hoch.", "الرسوم الاجتماعية مرتفعة."),
    gap=("Die ___ ist hoch. (الرسوم الاجتماعية!)", "Sozialabgabe"),
    hunt=("~~der Sozialabgabe ist hoch~~", "Die Sozialabgabe ist hoch"),
    hunt_why="الألمانية: die Sozialabgabe (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "oekonomisch": dict(day=2, de="ökonomisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (ökonomisch) — بلا جمع.",
    ar=["اقتصادي (نفعي!)"], wordClass="adjective", phoneticRisks=["umlaut-o", "ch-ich-laut"], grammarRisks=[], wordFamily=["oekonomie"],
    sample=("Die Lösung ist ökonomisch.", "الحل اقتصادي."),
    gap=("Die Lösung ist ___. (اقتصادي!)", "ökonomisch"),
    hunt=("~~Die Lösung ist ökonomisches~~", "Die Lösung ist ökonomisch"),
    hunt_why="الصفة ökonomisch تبقى كما هي! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 3: Handel (+15) ═══
  "export": dict(day=3, de="der Export", article="der", gender="der", plural="die Exporte",
    pluralRuleNote="مذكّر (der!) وجمعه die Exporte (علامة -e!).",
    ar=["التصدير (الصادرات!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["exportieren"],
    kollocation=("der Export machen", "يقوم بالتصدير", "machen"),
    sample=("Der Export ist wichtig.", "التصدير مهم."),
    gap=("Der ___ ist wichtig. (التصدير!)", "Export"),
    hunt=("~~der Export ist wichtig~~", "Der Export ist wichtig"),
    hunt_why="الألمانية: der Export (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "import": dict(day=3, de="der Import", article="der", gender="der", plural="die Importe",
    pluralRuleNote="مذكّر (der!) وجمعه die Importe (علامة -e!).",
    ar=["الاستيراد (الواردات!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["importieren"],
    kollocation=("der Import machen", "يقوم بالاستيراد", "machen"),
    sample=("Der Import ist wichtig.", "الاستيراد مهم."),
    gap=("Der ___ ist wichtig. (الاستيراد!)", "Import"),
    hunt=("~~der Import ist wichtig~~", "Der Import ist wichtig"),
    hunt_why="الألمانية: der Import (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "exporteur": dict(day=3, de="der Exporteur", article="der", gender="der", plural="die Exporteure",
    pluralRuleNote="مذكّر (der!) وجمعه die Exporteure (علامة -e!).",
    ar=["المصدّر (تاجر الصادرات!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["export"],
    kollocation=("der Exporteur haben", "يملك المصدّر", "haben"),
    sample=("Der Exporteur ist wichtig.", "المصدّر مهم."),
    gap=("Der ___ ist wichtig. (المصدّر!)", "Exporteur"),
    hunt=("~~der Exporteur ist wichtig~~", "Der Exporteur ist wichtig"),
    hunt_why="الألمانية: der Exporteur (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "importeur": dict(day=3, de="der Importeur", article="der", gender="der", plural="die Importeure",
    pluralRuleNote="مذكّر (der!) وجمعه die Importeure (علامة -e!).",
    ar=["المستورد (تاجر الواردات!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["import"],
    kollocation=("der Importeur haben", "يملك المستورد", "haben"),
    sample=("Der Importeur ist wichtig.", "المستورد مهم."),
    gap=("Der ___ ist wichtig. (المستورد!)", "Importeur"),
    hunt=("~~der Importeur ist wichtig~~", "Der Importeur ist wichtig"),
    hunt_why="الألمانية: der Importeur (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "handelspartner": dict(day=3, de="der Handelspartner", article="der", gender="der", plural="die Handelspartner",
    pluralRuleNote="مذكّر (der!) وجمعه die Handelspartner (علامة «-» = مطابق!).",
    ar=["الشريك التجاري"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["handel"],
    kollocation=("der Handelspartner haben", "يملك الشريك التجاري", "haben"),
    sample=("Der Handelspartner ist wichtig.", "الشريك التجاري مهم."),
    gap=("Der ___ ist wichtig. (الشريك التجاري!)", "Handelspartner"),
    hunt=("~~der Handelspartner ist wichtig~~", "Der Handelspartner ist wichtig"),
    hunt_why="الألمانية: der Handelspartner (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "handelsbilanz": dict(day=3, de="die Handelsbilanz", article="die", gender="die", plural="die Handelsbilanzen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Handelsbilanzen (علامة -n!).",
    ar=["الميزان التجاري"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["bilanz"],
    kollocation=("die Handelsbilanz haben", "يملك الميزان التجاري", "haben"),
    sample=("Die Handelsbilanz ist wichtig.", "الميزان التجاري مهم."),
    gap=("Die ___ ist wichtig. (الميزان التجاري!)", "Handelsbilanz"),
    hunt=("~~der Handelsbilanz ist wichtig~~", "Die Handelsbilanz ist wichtig"),
    hunt_why="الألمانية: die Handelsbilanz (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "aussenhandel": dict(day=3, de="der Außenhandel", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Außenhandel.",
    ar=["التجارة الخارجية"], wordClass="noun", phoneticRisks=["auslaut-d"], grammarRisks=["needs-ein"], wordFamily=["handel"],
    kollocation=("der Außenhandel haben", "يملك التجارة الخارجية", "haben"),
    sample=("Der Außenhandel ist wichtig.", "التجارة الخارجية مهمة."),
    gap=("Der ___ ist wichtig. (التجارة الخارجية!)", "Außenhandel"),
    hunt=("~~der Außenhandel ist wichtig~~", "Der Außenhandel ist wichtig"),
    hunt_why="الألمانية: der Außenhandel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "einzelhandel": dict(day=3, de="der Einzelhandel", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Einzelhandel.",
    ar=["تجارة التجزئة"], wordClass="noun", phoneticRisks=["auslaut-d"], grammarRisks=["needs-ein"], wordFamily=["handel"],
    kollocation=("der Einzelhandel haben", "يملك تجارة التجزئة", "haben"),
    sample=("Der Einzelhandel ist wichtig.", "تجارة التجزئة مهمة."),
    gap=("Der ___ ist wichtig. (تجارة التجزئة!)", "Einzelhandel"),
    hunt=("~~der Einzelhandel ist wichtig~~", "Der Einzelhandel ist wichtig"),
    hunt_why="الألمانية: der Einzelhandel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "handelsabkommen": dict(day=3, de="das Handelsabkommen", article="das", gender="das", plural="die Handelsabkommen",
    pluralRuleNote="محايد (das!) وجمعه die Handelsabkommen (علامة «-» = مطابق!).",
    ar=["الاتفاق التجاري"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["abkommen"],
    kollocation=("das Handelsabkommen schließen", "يبرم الاتفاق التجاري", "schließen"),
    sample=("Das Handelsabkommen ist wichtig.", "الاتفاق التجاري مهم."),
    gap=("Das ___ ist wichtig. (الاتفاق التجاري!)", "Handelsabkommen"),
    hunt=("~~der Handelsabkommen ist wichtig~~", "Das Handelsabkommen ist wichtig"),
    hunt_why="الألمانية: das Handelsabkommen (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "embargo": dict(day=3, de="das Embargo", article="das", gender="das", plural="die Embargos",
    pluralRuleNote="محايد (das!) وجمعه die Embargos (علامة -s!).",
    ar=["الحظر (التجاري!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["embargo"],
    kollocation=("das Embargo haben", "يملك الحظر", "haben"),
    sample=("Das Embargo ist schwer.", "الحظر صعب."),
    gap=("Das ___ ist schwer. (الحظر!)", "Embargo"),
    hunt=("~~der Embargo ist schwer~~", "Das Embargo ist schwer"),
    hunt_why="الألمانية: das Embargo (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "sanktion": dict(day=3, de="die Sanktion", article="die", gender="die", plural="die Sanktionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Sanktionen (علامة -n!).",
    ar=["العقوبة (التدبير!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["sanktionieren"],
    kollocation=("die Sanktion beschließen", "يقرّ العقوبة", "schließen"),
    sample=("Die Sanktion ist schwer.", "العقوبة صعبة."),
    gap=("Die ___ ist schwer. (العقوبة!)", "Sanktion"),
    hunt=("~~der Sanktion ist schwer~~", "Die Sanktion ist schwer"),
    hunt_why="الألمانية: die Sanktion (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "lieferant": dict(day=3, de="der Lieferant", article="der", gender="der", plural="die Lieferanten",
    pluralRuleNote="مذكّر (der!) وجمعه die Lieferanten (علامة -en! — n-Deklination!).",
    ar=["المورّد (المزوّد!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["lieferung"],
    kollocation=("der Lieferant haben", "يملك المورّد", "haben"),
    sample=("Der Lieferant ist wichtig.", "المورّد مهم."),
    gap=("Der ___ ist wichtig. (المورّد!)", "Lieferant"),
    hunt=("~~der Lieferant ist wichtig~~", "Der Lieferant ist wichtig"),
    hunt_why="الألمانية: der Lieferant (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "exportieren": dict(day=3, de="exportieren", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (exportieren) — بلا جمع.",
    ar=["يُصدّر (يبيع للخارج!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["export"],
    forms={"praesens3s": "exportiert", "praeteritum": "exportierte", "perfekt": "hat exportiert"},
    sample=("Das Land exportiert.", "البلد يُصدّر."),
    gap=("Das Land ___. (يُصدّر!)", "exportiert"),
    hunt=("~~Das Land exportieren~~", "Das Land exportiert"),
    hunt_why="الفعل مع das Land (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "importieren": dict(day=3, de="importieren", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (importieren) — بلا جمع.",
    ar=["يستورد (يشتري من الخارج!)"], wordClass="verb", phoneticRisks=[], grammarRisks=[], wordFamily=["import"],
    forms={"praesens3s": "importiert", "praeteritum": "importierte", "perfekt": "hat importiert"},
    sample=("Das Land importiert.", "البلد يستورد."),
    gap=("Das Land ___. (يستورد!)", "importiert"),
    hunt=("~~Das Land importieren~~", "Das Land importiert"),
    hunt_why="الفعل مع das Land (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "profitabel": dict(day=3, de="profitabel", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (profitabel) — بلا جمع.",
    ar=["مربح (نافع!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["profit"],
    sample=("Das Geschäft ist profitabel.", "الصفقة مربحة."),
    gap=("Das Geschäft ist ___. (مربح!)", "profitabel"),
    hunt=("~~Das Geschäft ist profitables~~", "Das Geschäft ist profitabel"),
    hunt_why="الصفة profitabel تبقى كما هي! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 4: Unternehmen (+15) ═══
  "gruendung": dict(day=4, de="die Gründung", article="die", gender="die", plural="die Gründungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Gründungen (علامة -n!).",
    ar=["التأسيس (الإنشاء!)"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["gruenden"],
    kollocation=("die Gründung machen", "يقوم بالتأسيس", "machen"),
    sample=("Die Gründung ist wichtig.", "التأسيس مهم."),
    gap=("Die ___ ist wichtig. (التأسيس!)", "Gründung"),
    hunt=("~~der Gründung ist wichtig~~", "Die Gründung ist wichtig"),
    hunt_why="الألمانية: die Gründung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "geschaeftsfuehrer": dict(day=4, de="der Geschäftsführer", article="der", gender="der", plural="die Geschäftsführer",
    pluralRuleNote="مذكّر (der!) وجمعه die Geschäftsführer (علامة «-» = مطابق!).",
    ar=["المدير العام (رب العمل!)"], wordClass="noun", phoneticRisks=["v-f", "umlaut-a", "umlaut-u", "r-uvular"], grammarRisks=["needs-ein"], wordFamily=["geschaeft"],
    kollocation=("der Geschäftsführer sein", "يكون المدير العام", "sein"),
    sample=("Der Geschäftsführer ist da.", "المدير العام موجود."),
    gap=("Der ___ ist da. (المدير العام!)", "Geschäftsführer"),
    hunt=("~~der Geschäftsführer ist da~~", "Der Geschäftsführer ist da"),
    hunt_why="الألمانية: der Geschäftsführer (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "vorstand": dict(day=4, de="der Vorstand", article="der", gender="der", plural="die Vorstände",
    pluralRuleNote="مذكّر (der!) وجمعه die Vorstände (umlaut + e!).",
    ar=["مجلس الإدارة"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["vorstehen"],
    kollocation=("der Vorstand sein", "يكون مجلس الإدارة", "sein"),
    sample=("Der Vorstand ist da.", "مجلس الإدارة موجود."),
    gap=("Der ___ ist da. (مجلس الإدارة!)", "Vorstand"),
    hunt=("~~der Vorstand ist da~~", "Der Vorstand ist da"),
    hunt_why="الألمانية: der Vorstand (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "aktie": dict(day=4, de="die Aktie", article="die", gender="die", plural="die Aktien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Aktien (علامة -n!).",
    ar=["السهم (المالي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["aktien"],
    kollocation=("die Aktie haben", "يملك السهم", "haben"),
    sample=("Die Aktie ist wichtig.", "السهم مهم."),
    gap=("Die ___ ist wichtig. (السهم!)", "Aktie"),
    hunt=("~~der Aktie ist wichtig~~", "Die Aktie ist wichtig"),
    hunt_why="الألمانية: die Aktie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "aktienmarkt": dict(day=4, de="der Aktienmarkt", article="der", gender="der", plural="die Aktienmärkte",
    pluralRuleNote="مذكّر (der!) وجمعه die Aktienmärkte (umlaut + e!).",
    ar=["سوق الأسهم"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["aktie"],
    kollocation=("der Aktienmarkt haben", "يملك سوق الأسهم", "haben"),
    sample=("Der Aktienmarkt ist wichtig.", "سوق الأسهم مهم."),
    gap=("Der ___ ist wichtig. (سوق الأسهم!)", "Aktienmarkt"),
    hunt=("~~der Aktienmarkt ist wichtig~~", "Der Aktienmarkt ist wichtig"),
    hunt_why="الألمانية: der Aktienmarkt (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "boerse": dict(day=4, de="die Börse", article="die", gender="die", plural="die Börsen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Börsen (علامة -n!).",
    ar=["البورصة"], wordClass="noun", phoneticRisks=["umlaut-o"], grammarRisks=["needs-ein"], wordFamily=["boerse"],
    kollocation=("die Börse haben", "يملك البورصة", "haben"),
    sample=("Die Börse ist wichtig.", "البورصة مهمة."),
    gap=("Die ___ ist wichtig. (البورصة!)", "Börse"),
    hunt=("~~der Börse ist wichtig~~", "Die Börse ist wichtig"),
    hunt_why="الألمانية: die Börse (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "investition": dict(day=4, de="die Investition", article="die", gender="die", plural="die Investitionen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Investitionen (علامة -n!).",
    ar=["الاستثمار (الاستثمارية!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["investieren"],
    kollocation=("die Investition machen", "يقوم بالاستثمار", "machen"),
    sample=("Die Investition ist wichtig.", "الاستثمار مهم."),
    gap=("Die ___ ist wichtig. (الاستثمار!)", "Investition"),
    hunt=("~~der Investition ist wichtig~~", "Die Investition ist wichtig"),
    hunt_why="الألمانية: die Investition (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "buchhaltung": dict(day=4, de="die Buchhaltung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Buchhaltung.",
    ar=["المحاسبة (الدفاتر!)"], wordClass="noun", phoneticRisks=["ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["buch"],
    kollocation=("die Buchhaltung haben", "يملك المحاسبة", "haben"),
    sample=("Die Buchhaltung ist wichtig.", "المحاسبة مهمة."),
    gap=("Die ___ ist wichtig. (المحاسبة!)", "Buchhaltung"),
    hunt=("~~der Buchhaltung ist wichtig~~", "Die Buchhaltung ist wichtig"),
    hunt_why="الألمانية: die Buchhaltung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "umsatz": dict(day=4, de="der Umsatz", article="der", gender="der", plural="die Umsätze",
    pluralRuleNote="مذكّر (der!) وجمعه die Umsätze (umlaut + e!).",
    ar=["رقم الأعمال (المبيعات!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["umsatz"],
    kollocation=("der Umsatz haben", "يملك رقم الأعمال", "haben"),
    sample=("Der Umsatz ist hoch.", "رقم الأعمال مرتفع."),
    gap=("Der ___ ist hoch. (رقم الأعمال!)", "Umsatz"),
    hunt=("~~der Umsatz ist hoch~~", "Der Umsatz ist hoch"),
    hunt_why="الألمانية: der Umsatz (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "eigenkapital": dict(day=4, de="das Eigenkapital", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Eigenkapital.",
    ar=["رأس المال (الذاتي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kapital"],
    kollocation=("das Eigenkapital haben", "يملك رأس المال", "haben"),
    sample=("Das Eigenkapital ist wichtig.", "رأس المال مهم."),
    gap=("Das ___ ist wichtig. (رأس المال!)", "Eigenkapital"),
    hunt=("~~der Eigenkapital ist wichtig~~", "Das Eigenkapital ist wichtig"),
    hunt_why="الألمانية: das Eigenkapital (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "investor": dict(day=4, de="der Investor", article="der", gender="der", plural="die Investoren",
    pluralRuleNote="مذكّر (der!) وجمعه die Investoren (علامة -en! — n-Deklination!).",
    ar=["المستثمر"], wordClass="noun", phoneticRisks=["v-f", "r-uvular"], grammarRisks=["needs-ein"], wordFamily=["investieren"],
    kollocation=("der Investor haben", "يملك المستثمر", "haben"),
    sample=("Der Investor ist wichtig.", "المستثمر مهم."),
    gap=("Der ___ ist wichtig. (المستثمر!)", "Investor"),
    hunt=("~~der Investor ist wichtig~~", "Der Investor ist wichtig"),
    hunt_why="الألمانية: der Investor (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "geschaeftsjahr": dict(day=4, de="das Geschäftsjahr", article="das", gender="das", plural="die Geschäftsjahre",
    pluralRuleNote="محايد (das!) وجمعه die Geschäftsjahre (علامة -e!).",
    ar=["السنة المالية"], wordClass="noun", phoneticRisks=["v-f", "umlaut-a", "r-uvular"], grammarRisks=["needs-ein"], wordFamily=["jahr"],
    kollocation=("das Geschäftsjahr haben", "يملك السنة المالية", "haben"),
    sample=("Das Geschäftsjahr ist wichtig.", "السنة المالية مهمة."),
    gap=("Das ___ ist wichtig. (السنة المالية!)", "Geschäftsjahr"),
    hunt=("~~der Geschäftsjahr ist wichtig~~", "Das Geschäftsjahr ist wichtig"),
    hunt_why="الألمانية: das Geschäftsjahr (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kundenservice": dict(day=4, de="der Kundenservice", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Kundenservice.",
    ar=["خدمة الزبائن"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kunde"],
    kollocation=("der Kundenservice haben", "يملك خدمة الزبائن", "haben"),
    sample=("Der Kundenservice ist gut.", "خدمة الزبائن جيدة."),
    gap=("Der ___ ist gut. (خدمة الزبائن!)", "Kundenservice"),
    hunt=("~~der Kundenservice ist gut~~", "Der Kundenservice ist gut"),
    hunt_why="الألمانية: der Kundenservice (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "investieren": dict(day=4, de="investieren", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (investieren) — بلا جمع.",
    ar=["يستثمر (يضع المال!)"], wordClass="verb", phoneticRisks=["v-f"], grammarRisks=[], wordFamily=["investition"],
    forms={"praesens3s": "investiert", "praeteritum": "investierte", "perfekt": "hat investiert"},
    sample=("Das Land investiert.", "البلد يستثمر."),
    gap=("Das Land ___. (يستثمر!)", "investiert"),
    hunt=("~~Das Land investieren~~", "Das Land investiert"),
    hunt_why="الفعل مع das Land (he/she/it) يأخذ -t! (خريطة التداخل 10-ي!)"),
  "rentabel": dict(day=4, de="rentabel", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (rentabel) — بلا جمع.",
    ar=["مُربح (قابل للربح!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["rente"],
    sample=("Das Geschäft ist rentabel.", "الصفقة مربحة."),
    gap=("Das Geschäft ist ___. (مُربح!)", "rentabel"),
    hunt=("~~Das Geschäft ist rentables~~", "Das Geschäft ist rentabel"),
    hunt_why="الصفة rentabel تبقى كما هي! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 5: Arbeit und Soziales (+15) ═══
  "mindestlohn": dict(day=5, de="der Mindestlohn", article="der", gender="der", plural="die Mindestlöhne",
    pluralRuleNote="مذكّر (der!) وجمعه die Mindestlöhne (umlaut + e!).",
    ar=["الحد الأدنى للأجور"], wordClass="noun", phoneticRisks=["ng-velar"], grammarRisks=["needs-ein"], wordFamily=["lohn"],
    kollocation=("der Mindestlohn haben", "يملك الحد الأدنى للأجور", "haben"),
    sample=("Der Mindestlohn ist fair.", "الحد الأدنى للأجور عادل."),
    gap=("Der ___ ist fair. (الحد الأدنى للأجور!)", "Mindestlohn"),
    hunt=("~~der Mindestlohn ist fair~~", "Der Mindestlohn ist fair"),
    hunt_why="الألمانية: der Mindestlohn (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "tarifvertrag": dict(day=5, de="der Tarifvertrag", article="der", gender="der", plural="die Tarifverträge",
    pluralRuleNote="مذكّر (der!) وجمعه die Tarifverträge (umlaut + e!).",
    ar=["العقد الجماعي (الاتفاقي!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["vertrag"],
    kollocation=("der Tarifvertrag schließen", "يبرم العقد الجماعي", "schließen"),
    sample=("Der Tarifvertrag ist wichtig.", "العقد الجماعي مهم."),
    gap=("Der ___ ist wichtig. (العقد الجماعي!)", "Tarifvertrag"),
    hunt=("~~der Tarifvertrag ist wichtig~~", "Der Tarifvertrag ist wichtig"),
    hunt_why="الألمانية: der Tarifvertrag (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "betriebsrat": dict(day=5, de="der Betriebsrat", article="der", gender="der", plural="die Betriebsräte",
    pluralRuleNote="مذكّر (der!) وجمعه die Betriebsräte (umlaut + e!).",
    ar=["مجلس العمال (المصنع!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["betrieb"],
    kollocation=("der Betriebsrat haben", "يملك مجلس العمال", "haben"),
    sample=("Der Betriebsrat ist wichtig.", "مجلس العمال مهم."),
    gap=("Der ___ ist wichtig. (مجلس العمال!)", "Betriebsrat"),
    hunt=("~~der Betriebsrat ist wichtig~~", "Der Betriebsrat ist wichtig"),
    hunt_why="الألمانية: der Betriebsrat (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "sozialversicherung": dict(day=5, de="die Sozialversicherung", article="die", gender="die", plural="die Sozialversicherungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Sozialversicherungen (علامة -n!).",
    ar=["التأمين الاجتماعي"], wordClass="noun", phoneticRisks=["z", "v-f"], grammarRisks=["needs-ein"], wordFamily=["versicherung"],
    kollocation=("die Sozialversicherung haben", "يملك التأمين الاجتماعي", "haben"),
    sample=("Die Sozialversicherung ist wichtig.", "التأمين الاجتماعي مهم."),
    gap=("Die ___ ist wichtig. (التأمين الاجتماعي!)", "Sozialversicherung"),
    hunt=("~~der Sozialversicherung ist wichtig~~", "Die Sozialversicherung ist wichtig"),
    hunt_why="الألمانية: die Sozialversicherung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "sozialstaat": dict(day=5, de="der Sozialstaat", article="der", gender="der", plural="die Sozialstaaten",
    pluralRuleNote="مذكّر (der!) وجمعه die Sozialstaaten (علامة -en! — n-Deklination!).",
    ar=["الدولة الاجتماعية"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["staat"],
    kollocation=("der Sozialstaat haben", "يملك الدولة الاجتماعية", "haben"),
    sample=("Der Sozialstaat ist wichtig.", "الدولة الاجتماعية مهمة."),
    gap=("Der ___ ist wichtig. (الدولة الاجتماعية!)", "Sozialstaat"),
    hunt=("~~der Sozialstaat ist wichtig~~", "Der Sozialstaat ist wichtig"),
    hunt_why="الألمانية: der Sozialstaat (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "sozialamt": dict(day=5, de="das Sozialamt", article="das", gender="das", plural="die Sozialämter",
    pluralRuleNote="محايد (das!) وجمعه die Sozialämter (umlaut + er!).",
    ar=["مصلحة الرعاية الاجتماعية"], wordClass="noun", phoneticRisks=["z", "umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["amt"],
    kollocation=("das Sozialamt haben", "يملك مصلحة الرعاية", "haben"),
    sample=("Das Sozialamt ist wichtig.", "مصلحة الرعاية مهمة."),
    gap=("Das ___ ist wichtig. (مصلحة الرعاية!)", "Sozialamt"),
    hunt=("~~der Sozialamt ist wichtig~~", "Das Sozialamt ist wichtig"),
    hunt_why="الألمانية: das Sozialamt (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wohlfahrt": dict(day=5, de="die Wohlfahrt", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Wohlfahrt.",
    ar=["الرعاية (الرفاهية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["wohl"],
    kollocation=("die Wohlfahrt haben", "يملك الرعاية", "haben"),
    sample=("Die Wohlfahrt ist wichtig.", "الرعاية مهمة."),
    gap=("Die ___ ist wichtig. (الرعاية!)", "Wohlfahrt"),
    hunt=("~~der Wohlfahrt ist wichtig~~", "Die Wohlfahrt ist wichtig"),
    hunt_why="الألمانية: die Wohlfahrt (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "stiftung": dict(day=5, de="die Stiftung", article="die", gender="die", plural="die Stiftungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Stiftungen (علامة -n!).",
    ar=["المؤسسة (الوقف!)"], wordClass="noun", phoneticRisks=["sp-st-initial"], grammarRisks=["needs-ein"], wordFamily=["stiften"],
    kollocation=("die Stiftung haben", "يملك المؤسسة", "haben"),
    sample=("Die Stiftung ist wichtig.", "المؤسسة مهمة."),
    gap=("Die ___ ist wichtig. (المؤسسة!)", "Stiftung"),
    hunt=("~~der Stiftung ist wichtig~~", "Die Stiftung ist wichtig"),
    hunt_why="الألمانية: die Stiftung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "dienstleistung": dict(day=5, de="die Dienstleistung", article="die", gender="die", plural="die Dienstleistungen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Dienstleistungen (علامة -n!).",
    ar=["الخدمة (الخدمة المقدمة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["dienst"],
    kollocation=("die Dienstleistung bieten", "يقدّم الخدمة", "bieten"),
    sample=("Die Dienstleistung ist gut.", "الخدمة جيدة."),
    gap=("Die ___ ist gut. (الخدمة!)", "Dienstleistung"),
    hunt=("~~der Dienstleistung ist gut~~", "Die Dienstleistung ist gut"),
    hunt_why="الألمانية: die Dienstleistung (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "altersarmut": dict(day=5, de="die Altersarmut", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Altersarmut.",
    ar=["فقر الشيخوخة (السن!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["armut"],
    kollocation=("die Altersarmut haben", "يملك فقر الشيخوخة", "haben"),
    sample=("Die Altersarmut ist schwer.", "فقر الشيخوخة صعب."),
    gap=("Die ___ ist schwer. (فقر الشيخوخة!)", "Altersarmut"),
    hunt=("~~der Altersarmut ist schwer~~", "Die Altersarmut ist schwer"),
    hunt_why="الألمانية: die Altersarmut (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "armutsquote": dict(day=5, de="die Armutsquote", article="die", gender="die", plural="die Armutsquoten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Armutsquoten (علامة -n!).",
    ar=["معدل الفقر"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["quote"],
    kollocation=("die Armutsquote haben", "يملك معدل الفقر", "haben"),
    sample=("Die Armutsquote ist hoch.", "معدل الفقر مرتفع."),
    gap=("Die ___ ist hoch. (معدل الفقر!)", "Armutsquote"),
    hunt=("~~der Armutsquote ist hoch~~", "Die Armutsquote ist hoch"),
    hunt_why="الألمانية: die Armutsquote (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "existenzminimum": dict(day=5, de="das Existenzminimum", article="das", gender="das", plural="die Existenzminima",
    pluralRuleNote="محايد (das!) وجمعه die Existenzminima (لاتيني -um→a!).",
    ar=["حد الكفالة (الحد الأدنى للعيش!)"], wordClass="noun", phoneticRisks=["z", "double-consonant"], grammarRisks=["needs-ein"], wordFamily=["existenz"],
    kollocation=("das Existenzminimum haben", "يملك حد الكفالة", "haben"),
    sample=("Das Existenzminimum ist wichtig.", "حد الكفالة مهم."),
    gap=("Das ___ ist wichtig. (حد الكفالة!)", "Existenzminimum"),
    hunt=("~~der Existenzminimum ist wichtig~~", "Das Existenzminimum ist wichtig"),
    hunt_why="الألمانية: das Existenzminimum (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "umverteilung": dict(day=5, de="die Umverteilung", article="die", gender="die", plural="die Umverteilungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Umverteilungen (علامة -n!).",
    ar=["إعادة التوزيع"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["verteilen"],
    kollocation=("die Umverteilung machen", "يقوم بإعادة التوزيع", "machen"),
    sample=("Die Umverteilung ist wichtig.", "إعادة التوزيع مهمة."),
    gap=("Die ___ ist wichtig. (إعادة التوزيع!)", "Umverteilung"),
    hunt=("~~der Umverteilung ist wichtig~~", "Die Umverteilung ist wichtig"),
    hunt_why="الألمانية: die Umverteilung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "streiken": dict(day=5, de="streiken", article=None, gender=None, plural=None,
    pluralRuleNote="فعل (streiken) — بلا جمع.",
    ar=["يُضرب (يهدّد بالإضراب!)"], wordClass="verb", phoneticRisks=["sp-st-initial"], grammarRisks=[], wordFamily=["streik"],
    forms={"praesens3s": "streikt", "praeteritum": "streikte", "perfekt": "hat gestreikt"},
    sample=("Die Arbeiter streiken.", "العمال يُضربون."),
    gap=("Die Arbeiter ___. (يُضربون!)", "streiken"),
    hunt=("~~Die Arbeiter streikt~~", "Die Arbeiter streiken"),
    hunt_why="الفعل مع die Arbeiter (they) يأخذ الصيغة الأساسية! (خريطة التداخل 10-ي!)"),
  "erschwinglich": dict(day=5, de="erschwinglich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (erschwinglich) — بلا جمع.",
    ar=["ميسور (يمكن شراؤه!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["erschwingen"],
    sample=("Das Haus ist erschwinglich.", "المنزل ميسور."),
    gap=("Das Haus ist ___. (ميسور!)", "erschwinglich"),
    hunt=("~~Das Haus ist erschwingliches~~", "Das Haus ist erschwinglich"),
    hunt_why="الصفة erschwinglich تبقى كما هي! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 6: Markt und Verbraucher (+3) ═══
  "marketing": dict(day=6, de="das Marketing", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Marketing.",
    ar=["التسويق (الدعاية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["marketing"],
    kollocation=("das Marketing machen", "يقوم بالتسويق", "machen"),
    sample=("Das Marketing ist wichtig.", "التسويق مهم."),
    gap=("Das ___ ist wichtig. (التسويق!)", "Marketing"),
    hunt=("~~der Marketing ist wichtig~~", "Das Marketing ist wichtig"),
    hunt_why="الألمانية: das Marketing (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kaufkraft": dict(day=6, de="die Kaufkraft", article="die", gender="die", plural="die Kaufkräfte",
    pluralRuleNote="مؤنثة (die!) وجمعها die Kaufkräfte (umlaut + e!).",
    ar=["القوة الشرائية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kaufen"],
    kollocation=("die Kaufkraft haben", "يملك القوة الشرائية", "haben"),
    sample=("Die Kaufkraft ist wichtig.", "القوة الشرائية مهمة."),
    gap=("Die ___ ist wichtig. (القوة الشرائية!)", "Kaufkraft"),
    hunt=("~~der Kaufkraft ist wichtig~~", "Die Kaufkraft ist wichtig"),
    hunt_why="الألمانية: die Kaufkraft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "logistik": dict(day=6, de="die Logistik", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Logistik.",
    ar=["اللوجستيات (الإمداد!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["logistik"],
    kollocation=("die Logistik haben", "يملك اللوجستيات", "haben"),
    sample=("Die Logistik ist wichtig.", "اللوجستيات مهمة."),
    gap=("Die ___ ist wichtig. (اللوجستيات!)", "Logistik"),
    hunt=("~~der Logistik ist wichtig~~", "Die Logistik ist wichtig"),
    hunt_why="الألمانية: die Logistik (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
}

if __name__ == "__main__":
    import sys
    build_words(None)
    patch_lessons()
    build_audio()
    print("DONE")
