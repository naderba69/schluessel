#!/usr/bin/env python3
# tools/dev/gen-vocab-b1-enrich2.py — الدفعة 559 · D605: الغنيات التدريجية B1 — الدفعة الثانية (u3+u4 · +23 كلمة!).
# u3 «الصحة والتأمين» (15/16/16/16/16/6 → 18/18/18/18/18/6 = +11) · u4 «التكوين والدراسة» (19/15/16/15/15/5 → 19/18/18/18/18/6 = +12).
# آلة: specs → tools/word-entry-generator.ts + ترقيع الدروس (نفس gen-vocab-b1-enrich1!). keine sich-Verben (المحايد مكسور!)
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORDS = [
  # ═══ u3 «الصحة والتأمين» (+11): d1 +3 · d2 +2 · d3 +2 · d4 +2 · d5 +2 ═══
  dict(id="kranke", unit=3, day=1, wordClass="noun", de="der Kranke", article="der", gender="der",
       plural="die Kranken",
       pluralRuleNote="اسم من صفة (der/die Kranke!) — n-dekl: المذكّر der Kranke والمؤنث die Kranke، والجمع die Kranken (بلا -n!).",
       ar=["المريض"],
       sample=("Der Kranke ist hier.", "المريض هنا."),
       gap=("Der ___ ist hier. (المريض!)", "Kranke"),
       hunt=("~~die Kranke ist hier~~", "der Kranke ist hier"),
       hunt_why="الألمانية: der Kranke (der! اسم من صفة!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="pfleger", unit=3, day=1, wordClass="noun", de="der Pfleger", article="der", gender="der",
       plural="die Pfleger",
       pluralRuleNote="مذكّر (der!) وجمعه die Pfleger (علامة «-» = مطابق!) — والمؤنث die Pflegerin.",
       ar=["الممرض (المؤطّر!)"],
       sample=("Der Pfleger hilft.", "الممرض يساعد."),
       gap=("Der ___ hilft. (الممرض!)", "Pfleger"),
       hunt=("~~die Pfleger hilft~~", "der Pfleger hilft"),
       hunt_why="الألمانية: der Pfleger (der! -er مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="frieren", unit=3, day=1, wordClass="verb", de="frieren", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل شاذ (friert, fror, hat gefroren) — بلا جمع.",
       ar=["يَشعر بالبرد (يتجمّد!)"],
       sample=("Wir frieren.", "نشعر بالبرد."),
       gap=("Wir ___. (نشعر بالبرد!)", "frieren"),
       hunt=("~~Wir frierst~~", "Wir frieren"),
       hunt_why="الفعل frieren: ich friere · du frierst · er/sie friert — مع wir يبقى frieren! (خريطة التداخل 10-ي!)"),
  dict(id="knie", unit=3, day=2, wordClass="noun", de="das Knie", article="das", gender="das",
       plural="die Knie",
       pluralRuleNote="محايد (das!) وجمعه die Knie (علامة «-» = مطابق!).",
       ar=["الركبة"],
       sample=("Das Knie ist kaputt.", "الركبة معطّلة."),
       gap=("Das ___ ist kaputt. (الركبة!)", "Knie"),
       hunt=("~~der Knie ist kaputt~~", "das Knie ist kaputt"),
       hunt_why="الألمانية: das Knie (das! محايد!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="lippe", unit=3, day=2, wordClass="noun", de="die Lippe", article="die", gender="die",
       plural="die Lippen",
       pluralRuleNote="مؤنثة (die! -e!) وجمعها die Lippen (علامة -n!).",
       ar=["الشفة"],
       sample=("Die Lippe ist rot.", "الشفة حمراء."),
       gap=("Die ___ ist rot. (الشفة!)", "Lippe"),
       hunt=("~~der Lippe ist rot~~", "die Lippe ist rot"),
       hunt_why="الألمانية: die Lippe (die! -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="ernaehren", unit=3, day=3, wordClass="verb", de="ernähren", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (ernährt, ernährte, hat ernährt) — بلا جمع.",
       ar=["يُغذّي"],
       sample=("Wir ernähren uns gut.", "نُغذّي أنفسنا جيدًا."),
       gap=("Wir ___ uns gut. (نُغذّي!)", "ernähren"),
       hunt=("~~Wir ernährst uns gut~~", "Wir ernähren uns gut"),
       hunt_why="الفعل ernähren: ich ernähre · du ernährst · er/sie ernährt — مع wir يبقى ernähren! (خريطة التداخل 10-ي!)"),
  dict(id="mager", unit=3, day=3, wordClass="adjective", de="mager", article=None, gender=None,
       plural=None,
       pluralRuleNote="صفة (mager) — تُنوَّن مثل كل الصفات.",
       ar=["نحيل (هزيل!)"],
       sample=("Der Mann ist mager.", "الرجل نحيل."),
       gap=("Der Mann ist ___. (نحيل!)", "mager"),
       hunt=("~~der mager Mann~~", "der magere Mann"),
       hunt_why="«mager» صفة — تتغيّن قبل الاسم: der magere Mann! (خريطة التداخل 10-ي!)"),
  dict(id="chipkarte", unit=3, day=4, wordClass="noun", de="die Chipkarte", article="die", gender="die",
       plural="die Chipkarten",
       pluralRuleNote="مركّبة (Chip+Karte) مؤنثة (die! -e!) وجمعها die Chipkarten (علامة -n!).",
       ar=["البطاقة الذكية"],
       sample=("Die Chipkarte ist neu.", "البطاقة الذكية جديدة."),
       gap=("Die ___ ist neu. (البطاقة الذكية!)", "Chipkarte"),
       hunt=("~~der Chipkarte ist neu~~", "die Chipkarte ist neu"),
       hunt_why="الألمانية: die Chipkarte (die! مركّبة مؤنثة!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="korrekt", unit=3, day=4, wordClass="adjective", de="korrekt", article=None, gender=None,
       plural=None,
       pluralRuleNote="صفة (korrekt) — تُنوَّن مثل كل الصفات.",
       ar=["صحيح (مضبوط!)"],
       sample=("Die Angabe ist korrekt.", "المعلومة صحيحة."),
       gap=("Die Angabe ist ___. (صحيحة!)", "korrekt"),
       hunt=("~~die korrekt Angabe~~", "die korrekte Angabe"),
       hunt_why="«korrekt» صفة — تتغيّن قبل الاسم: die korrekte Angabe! (خريطة التداخل 10-ي!)"),
  dict(id="genehmigen", unit=3, day=5, wordClass="verb", de="genehmigen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (genehmigt, genehmigte, hat genehmigt) — بلا جمع.",
       ar=["يُصادِق على (يُجيز!)"],
       sample=("Das Amt genehmigt den Antrag.", "الدائرة تُصادق على الطلب."),
       gap=("Das Amt ___ den Antrag. (تُصادق!)", "genehmigt"),
       hunt=("~~Das Amt genehmigen den Antrag~~", "Das Amt genehmigt den Antrag"),
       hunt_why="الفعل genehmigen: ich genehmige · du genehmigst · er/sie genehmigt — مع er/sie يصبح genehmigt! (خريطة التداخل 10-ي!)"),
  dict(id="festsetzen", unit=3, day=5, wordClass="verb", de="festsetzen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل منفصل (setzt fest, setzte fest, hat festgesetzt) — بلا جمع.",
       ar=["يُحدّد (يرسي!)"],
       sample=("Das Amt setzt die Steuer fest.", "الدائرة تُحدّد الضريبة."),
       gap=("Das Amt ___ die Steuer ___. (تُحدّد!)", "setzt … fest"),
       hunt=("~~Das Amt festsetzt die Steuer~~", "Das Amt setzt die Steuer fest"),
       hunt_why="الفعل festsetzen منفصل — ينفصل: setzt ... fest! (خريطة التداخل 10-ي!)"),
  # ═══ u4 «التكوين والدراسة» (+12): d2 +3 · d3 +2 · d4 +3 · d5 +3 · d6 +1 ═══
  dict(id="nachschlagen", unit=4, day=2, wordClass="verb", de="nachschlagen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل منفصل (schlägt nach, schlug nach, hat nachgeschlagen) — بلا جمع.",
       ar=["يبحث في (المعجم!)"],
       sample=("Wir möchten im Lexikon nachschlagen.", "نريد البحث في المعجم."),
       gap=("Wir möchten im Lexikon ___. (نبحث!)", "nachschlagen"),
       hunt=("~~Wir möchten im Lexikon nachschlagen nach~~", "Wir möchten im Lexikon nachschlagen"),
       hunt_why="الفعل nachschlagen منفصل — مع möchte يبقى في آخر الجملة: möchte ... nachschlagen! (خريطة التداخل 10-ي!)"),
  dict(id="fachleute", unit=4, day=2, wordClass="noun", de="die Fachleute", article="die", gender="die",
       plural="die Fachleute",
       pluralRuleNote="كلمة جمع فقط (die Fachleute!) — والمفرد der Fachmann/die Fachfrau.",
       ar=["الخبراء"],
       sample=("Die Fachleute helfen.", "الخبراء يساعدون."),
       gap=("Die ___ helfen. (الخبراء!)", "Fachleute"),
       hunt=("~~der Fachleute helfen~~", "die Fachleute helfen"),
       hunt_why="الألمانية: die Fachleute (die! كلمة جمع فقط!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="gebrauchsanweisung", unit=4, day=2, wordClass="noun", de="die Gebrauchsanweisung", article="die", gender="die",
       plural="die Gebrauchsanweisungen",
       pluralRuleNote="مركّبة (Gebrauch+Anweisung) مؤنثة (die! -ung!) وجمعها die Gebrauchsanweisungen (علامة -n!).",
       ar=["دليل الاستخدام"],
       sample=("Die Gebrauchsanweisung ist wichtig.", "دليل الاستخدام مهم."),
       gap=("Die ___ ist wichtig. (دليل الاستخدام!)", "Gebrauchsanweisung"),
       hunt=("~~der Gebrauchsanweisung ist wichtig~~", "die Gebrauchsanweisung ist wichtig"),
       hunt_why="الألمانية: die Gebrauchsanweisung (die! مركّبة -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="mehrere", unit=4, day=3, wordClass="adverb", de="mehrere", article=None, gender=None,
       plural=None,
       pluralRuleNote="ظرف/عدد (mehrere) — بلا أداة ولا جمع.",
       ar=["عدة (بضع!)"],
       sample=("Ich habe mehrere Fragen.", "عندي عدة أسئلة."),
       gap=("Ich habe ___ Fragen. (عدة!)", "mehrere"),
       hunt=("~~Ich habe mehrere Frage~~", "Ich habe mehrere Fragen"),
       hunt_why="«mehrere» عدد — يأتي بعده الجمع: mehrere Fragen! (خريطة التداخل 10-ي!)"),
  dict(id="fantasie", unit=4, day=3, wordClass="noun", de="die Fantasie", article="die", gender="die",
       plural="die Fantasien",
       pluralRuleNote="مؤنثة (die! -e!) وجمعها die Fantasien (علامة -n!) — وتُكتب Phantasie أيضًا.",
       ar=["الخيال"],
       sample=("Die Fantasie ist wichtig.", "الخيال مهم."),
       gap=("Die ___ ist wichtig. (الخيال!)", "Fantasie"),
       hunt=("~~der Fantasie ist wichtig~~", "die Fantasie ist wichtig"),
       hunt_why="الألمانية: die Fantasie (die! -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="ingenieur", unit=4, day=4, wordClass="noun", de="der Ingenieur", article="der", gender="der",
       plural="die Ingenieure",
       pluralRuleNote="مذكّر (der!) وجمعه die Ingenieure — قرض فرنسي (لا -n في الجمع!).",
       ar=["المهندس"],
       sample=("Der Ingenieur arbeitet.", "المهندس يعمل."),
       gap=("Der ___ arbeitet. (المهندس!)", "Ingenieur"),
       hunt=("~~die Ingenieur arbeitet~~", "der Ingenieur arbeitet"),
       hunt_why="الألمانية: der Ingenieur (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="fotograf", unit=4, day=4, wordClass="noun", de="der Fotograf", article="der", gender="der",
       plural="die Fotografen",
       pluralRuleNote="مذكّر (der!) وجمعه die Fotografen (علامة -en!) — والمؤنث die Fotografin.",
       ar=["المصوّر"],
       sample=("Der Fotograf ist hier.", "المصوّر هنا."),
       gap=("Der ___ ist hier. (المصوّر!)", "Fotograf"),
       hunt=("~~die Fotograf ist hier~~", "der Fotograf ist hier"),
       hunt_why="الألمانية: der Fotograf (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="maler", unit=4, day=4, wordClass="noun", de="der Maler", article="der", gender="der",
       plural="die Maler",
       pluralRuleNote="مذكّر (der!) وجمعه die Maler (علامة «-» = مطابق!) — والمؤنث die Malerin.",
       ar=["الرسّام"],
       sample=("Der Maler ist hier.", "الرسّام هنا."),
       gap=("Der ___ ist hier. (الرسّام!)", "Maler"),
       hunt=("~~die Maler ist hier~~", "der Maler ist hier"),
       hunt_why="الألمانية: der Maler (der! -er مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="gratulation", unit=4, day=5, wordClass="noun", de="die Gratulation", article="die", gender="die",
       plural="die Gratulationen",
       pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Gratulationen (علامة -n!).",
       ar=["التهنئة"],
       sample=("Die Gratulation kommt.", "التهنئة تأتي."),
       gap=("Die ___ kommt. (التهنئة!)", "Gratulation"),
       hunt=("~~der Gratulation kommt~~", "die Gratulation kommt"),
       hunt_why="الألمانية: die Gratulation (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="konkurrenz", unit=4, day=5, wordClass="noun", de="die Konkurrenz", article="die", gender="die",
       plural="die Konkurrenzen",
       pluralRuleNote="مؤنثة (die!) وجمعها die Konkurrenzen (علامة -n!) — قرض إيطالي/فرنسي.",
       ar=["المنافسة"],
       sample=("Die Konkurrenz ist groß.", "المنافسة كبيرة."),
       gap=("Die ___ ist groß. (المنافسة!)", "Konkurrenz"),
       hunt=("~~der Konkurrenz ist groß~~", "die Konkurrenz ist groß"),
       hunt_why="الألمانية: die Konkurrenz (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="loben", unit=4, day=5, wordClass="verb", de="loben", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (lobt, lobte, hat gelobt) — بلا جمع.",
       ar=["يمدح"],
       sample=("Wir loben das Kind.", "نمدح الطفل."),
       gap=("Wir ___ das Kind. (نمدح!)", "loben"),
       hunt=("~~Wir lobst das Kind~~", "Wir loben das Kind"),
       hunt_why="الفعل loben: ich lobe · du lobst · er/sie lobt — مع wir يبقى loben! (خريطة التداخل 10-ي!)"),
  dict(id="musikalisch", unit=4, day=6, wordClass="adjective", de="musikalisch", article=None, gender=None,
       plural=None,
       pluralRuleNote="صفة (musikalisch) — تُنوَّن مثل كل الصفات.",
       ar=["موسيقي (مُحبّ للموسيقى!)"],
       sample=("Das Orchester ist musikalisch.", "الأوركسترا موسيقية."),
       gap=("Das Orchester ist ___. (موسيقية!)", "musikalisch"),
       hunt=("~~das musikalisch Orchester~~", "das musikalische Orchester"),
       hunt_why="«musikalisch» صفة — تتغيّن قبل الاسم: das musikalische Orchester! (خريطة التداخل 10-ي!)"),
]
SPEAK_MODEL = {
  (3, 1): "Der Kranke ist hier. Der Pfleger hilft, und wir frieren.",
  (3, 2): "Das Knie ist kaputt, und die Lippe ist rot.",
  (3, 3): "Wir ernähren uns gut, und der Mann ist mager.",
  (3, 4): "Die Chipkarte ist neu, und die Angabe ist korrekt.",
  (3, 5): "Das Amt genehmigt den Antrag, und das Amt setzt die Steuer fest.",
  (4, 2): "Wir möchten im Lexikon nachschlagen. Die Fachleute helfen, und die Gebrauchsanweisung ist wichtig.",
  (4, 3): "Ich habe mehrere Fragen, und die Fantasie ist wichtig.",
  (4, 4): "Der Ingenieur arbeitet. Der Fotograf ist hier, und der Maler ist hier.",
  (4, 5): "Die Gratulation kommt. Die Konkurrenz ist groß, und wir loben das Kind.",
  (4, 6): "Das Orchester ist musikalisch!",
}
THEMA = {3: "الصحة والتأمين", 4: "التكوين والدراسة"}
CRITERIA_FIX = {
  "b1-u3-d1": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u3-d2": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u3-d3": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u3-d4": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u3-d5": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u4-d2": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u4-d3": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u4-d5": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
}


def clip_text(w: dict) -> str:
    return f'{w["de"]}.'


def load_word(word_id: str) -> dict:
    return json.loads((ROOT / f"content/words/{word_id}.json").read_text(encoding="utf-8"))


def pair_of(word_id: str) -> dict:
    w = load_word(word_id)
    return dict(ar=w["ar"][0], de=w["de"].split(",")[0])


def make_specs() -> list[dict]:
    out = []
    for w in WORDS:
        spec = dict(de=w["de"], ar=w["ar"], wordClass=w["wordClass"], level="B1", unit=w["unit"],
                    lesson=f"b1-u{w['unit']}-d{w['day']}", thema=THEMA[w["unit"]],
                    sample=dict(de=w["sample"][0], ar=w["sample"][1]))
        if w["wordClass"] == "noun":
            spec["plural"] = w["plural"]
            spec["pluralRuleNote"] = w["pluralRuleNote"]
        out.append(spec)
    return out


def why_for(w: dict) -> str:
    gender = f'{w["gender"]}! ' if w["gender"] else ""
    return f'{w["de"]} {w["ar"][0]} ({gender}{w["pluralRuleNote"]}) — {w["sample"][0]}'


def patch_lessons() -> None:
    by_lesson: dict[tuple[int, int], list[dict]] = {}
    for w in WORDS:
        by_lesson.setdefault((w["unit"], w["day"]), []).append(w)
    for (unit, day), ws in sorted(by_lesson.items()):
        lid = f"b1-u{unit}-d{day}"
        p = ROOT / f"content/lessons/b1/{lid}.json"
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
                if all(p_old["de"] != p["de"] for p in new_pairs):
                    new_pairs.append(p_old)
        stations["match"]["items"].append(dict(
            pairs=new_pairs,
            why=" · ".join(f'{p["de"]} {p["ar"]}' for p in new_pairs) + " (خريطة التداخل 10-ي!)"))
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
        speak = SPEAK_MODEL[(unit, day)]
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


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "specs"
    if mode == "specs":
        out = ROOT / "tools/dev/.vocab-b1-enrich2-specs.json"
        out.write_text(json.dumps(make_specs(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"specs: {len(WORDS)} → {out}")
    else:
        patch_lessons()
