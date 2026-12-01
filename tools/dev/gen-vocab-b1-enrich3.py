#!/usr/bin/env python3
# tools/dev/gen-vocab-b1-enrich3.py — الدفعة 560 · D606: الغنيات التدريجية B1 — الدفعة الثالثة (u5+u6 · +27 كلمة!).
# u5 «الإعلام والرأي» (15×5/5 → 18×5/6 = +16) · u6 «السفر والثقافة» (16×5/5 → 18×5/6 = +11).
# آلة: specs → tools/word-entry-generator.ts + ترقيع الدروس (نفس enrich1/enrich2!). keine sich-Verben · möchte-style للمنفصل!
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORDS = [
  # ═══ u5 «الإعلام والرأي» (+16): d1-d5 +3 · d6 +1 ═══
  dict(id="reporter", unit=5, day=1, wordClass="noun", de="der Reporter", article="der", gender="der",
       plural="die Reporter", pluralRuleNote="مذكّر (der!) وجمعه die Reporter (علامة «-» = مطابق!) — والمؤنث die Reporterin.",
       ar=["المراسل"], sample=("Der Reporter ist hier.", "المراسل هنا."),
       gap=("Der ___ ist hier. (المراسل!)", "Reporter"),
       hunt=("~~die Reporter ist hier~~", "der Reporter ist hier"),
       hunt_why="الألمانية: der Reporter (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="neuigkeit", unit=5, day=1, wordClass="noun", de="die Neuigkeit", article="die", gender="die",
       plural="die Neuigkeiten", pluralRuleNote="مؤنثة (die! -keit!) وجمعها die Neuigkeiten (علامة -n!).",
       ar=["الجديد (الخبر!)"], sample=("Die Neuigkeit ist gut.", "الجديد جيد."),
       gap=("Die ___ ist gut. (الجديد!)", "Neuigkeit"),
       hunt=("~~der Neuigkeit ist gut~~", "die Neuigkeit ist gut"),
       hunt_why="الألمانية: die Neuigkeit (die! -keit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="oeffentlichkeit", unit=5, day=1, wordClass="noun", de="die Öffentlichkeit", article="die", gender="die",
       plural="-", pluralRuleNote="يُستعمل عادةً بلا جمع: die Öffentlichkeit.",
       ar=["الجمهور (الرأي العام!)"], sample=("Die Öffentlichkeit liest die Zeitung.", "الجمهور يقرأ الجريدة."),
       gap=("Die ___ liest die Zeitung. (الجمهور!)", "Öffentlichkeit"),
       hunt=("~~der Öffentlichkeit liest die Zeitung~~", "Die Öffentlichkeit liest die Zeitung"),
       hunt_why="الألمانية: die Öffentlichkeit (die! -keit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="kritisieren", unit=5, day=2, wordClass="verb", de="kritisieren", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (kritisiert, kritisierte, hat kritisiert) — بلا جمع.",
       ar=["ينتقد"], sample=("Wir kritisieren den Bericht.", "ننتقد الخبر."),
       gap=("Wir ___ den Bericht. (ننتقد!)", "kritisieren"),
       hunt=("~~Wir kritisierst den Bericht~~", "Wir kritisieren den Bericht"),
       hunt_why="الفعل kritisieren: ich kritisiere · du kritisierst · er/sie kritisiert — مع wir يبقى kritisieren! (خريطة التداخل 10-ي!)"),
  dict(id="produktion", unit=5, day=2, wordClass="noun", de="die Produktion", article="die", gender="die",
       plural="die Produktionen", pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Produktionen (علامة -n!).",
       ar=["الإنتاج"], sample=("Die Produktion ist wichtig.", "الإنتاج مهم."),
       gap=("Die ___ ist wichtig. (الإنتاج!)", "Produktion"),
       hunt=("~~der Produktion ist wichtig~~", "die Produktion ist wichtig"),
       hunt_why="الألمانية: die Produktion (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="profi", unit=5, day=2, wordClass="noun", de="der Profi", article="der", gender="der",
       plural="die Profis", pluralRuleNote="مذكّر (der!) وجمعه die Profis (علامة -s!) — قرض قصير.",
       ar=["المحترف"], sample=("Der Profi ist hier.", "المحترف هنا."),
       gap=("Der ___ ist hier. (المحترف!)", "Profi"),
       hunt=("~~die Profi ist hier~~", "der Profi ist hier"),
       hunt_why="الألمانية: der Profi (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="realitaet", unit=5, day=3, wordClass="noun", de="die Realität", article="die", gender="die",
       plural="die Realitäten", pluralRuleNote="مؤنثة (die!) وجمعها die Realitäten (علامة -n!) — قرض فرنسي.",
       ar=["الواقع"], sample=("Die Realität ist wichtig.", "الواقع مهم."),
       gap=("Die ___ ist wichtig. (الواقع!)", "Realität"),
       hunt=("~~der Realität ist wichtig~~", "die Realität ist wichtig"),
       hunt_why="الألمانية: die Realität (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="realistisch", unit=5, day=3, wordClass="adjective", de="realistisch", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (realistisch) — تُنوَّن مثل كل الصفات.",
       ar=["واقعي"], sample=("Der Bericht ist realistisch.", "الخبر واقعي."),
       gap=("Der Bericht ist ___. (واقعي!)", "realistisch"),
       hunt=("~~der realistisch Bericht~~", "der realistische Bericht"),
       hunt_why="«realistisch» صفة — تتغيّن قبل الاسم: der realistische Bericht! (خريطة التداخل 10-ي!)"),
  dict(id="offenbar", unit=5, day=3, wordClass="adverb", de="offenbar", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (offenbar) — بلا أداة ولا جمع.",
       ar=["ظاهريًا (بوضوح!)"], sample=("Das ist offenbar korrekt.", "هذا صحيح ظاهريًا."),
       gap=("Das ist ___ korrekt. (ظاهريًا!)", "offenbar"),
       hunt=("~~das offenbar ist korrekt~~", "Das ist offenbar korrekt"),
       hunt_why="«offenbar» ظرف — يأتي قرب الفعل/الصفة! (خريطة التداخل 10-ي!)"),
  dict(id="protestieren", unit=5, day=4, wordClass="verb", de="protestieren", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (protestiert, protestierte, hat protestiert) — بلا جمع.",
       ar=["يحتجّ"], sample=("Wir protestieren.", "نحتجّ."),
       gap=("Wir ___. (نحتجّ!)", "protestieren"),
       hunt=("~~Wir protestierst~~", "Wir protestieren"),
       hunt_why="الفعل protestieren: ich protestiere · du protestierst · er/sie protestiert — مع wir يبقى protestieren! (خريطة التداخل 10-ي!)"),
  dict(id="oeffentlich", unit=5, day=4, wordClass="adjective", de="öffentlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (öffentlich) — تُنوَّن مثل كل الصفات.",
       ar=["عمومي (علني!)"], sample=("Das ist öffentlich.", "هذا علني."),
       gap=("Das ist ___. (علني!)", "öffentlich"),
       hunt=("~~das öffentlich ist~~", "Das ist öffentlich"),
       hunt_why="«öffentlich» صفة/ظرف — لا أداة! (خريطة التداخل 10-ي!)"),
  dict(id="reform", unit=5, day=4, wordClass="noun", de="die Reform", article="die", gender="die",
       plural="die Reformen", pluralRuleNote="مؤنثة (die!) وجمعها die Reformen (علامة -n!).",
       ar=["الإصلاح (الإصلاج!)"], sample=("Die Reform ist wichtig.", "الإصلاح مهم."),
       gap=("Die ___ ist wichtig. (الإصلاح!)", "Reform"),
       hunt=("~~der Reform ist wichtig~~", "die Reform ist wichtig"),
       hunt_why="الألمانية: die Reform (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="optimistisch", unit=5, day=5, wordClass="adjective", de="optimistisch", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (optimistisch) — تُنوَّن مثل كل الصفات.",
       ar=["متفائل"], sample=("Er ist optimistisch.", "هو متفائل."),
       gap=("Er ist ___. (متفائل!)", "optimistisch"),
       hunt=("~~der optimistisch Mann~~", "der optimistische Mann"),
       hunt_why="«optimistisch» صفة — تتغيّن قبل الاسم: der optimistische Mann! (خريطة التداخل 10-ي!)"),
  dict(id="peinlich", unit=5, day=5, wordClass="adjective", de="peinlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (peinlich) — تُنوَّن مثل كل الصفات.",
       ar=["محرج (مخزٍ!)"], sample=("Das ist peinlich.", "هذا محرج."),
       gap=("Das ist ___. (محرج!)", "peinlich"),
       hunt=("~~das peinlich ist~~", "Das ist peinlich"),
       hunt_why="«peinlich» صفة — تبقى بعد ist كما هي! (خريطة التداخل 10-ي!)"),
  dict(id="merkwuerdig", unit=5, day=5, wordClass="adjective", de="merkwürdig", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (merkwürdig) — تُنوَّن مثل كل الصفات.",
       ar=["غريب (عجيب!)"], sample=("Das ist merkwürdig.", "هذا غريب."),
       gap=("Das ist ___. (غريب!)", "merkwürdig"),
       hunt=("~~das merkwürdig ist~~", "Das ist merkwürdig"),
       hunt_why="«merkwürdig» صفة — تبقى بعد ist كما هي! (خريطة التداخل 10-ي!)"),
  dict(id="hochladen", unit=5, day=6, wordClass="verb", de="hochladen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل منفصل (lädt hoch, lud hoch, hat hochgeladen) — بلا جمع.",
       ar=["يُحمّل (إلى الشبكة!)"], sample=("Wir möchten das Video hochladen.", "نريد تحميل الفيديو."),
       gap=("Wir möchten das Video ___. (نُحمّل!)", "hochladen"),
       hunt=("~~Wir möchten das Video hochladen hoch~~", "Wir möchten das Video hochladen"),
       hunt_why="الفعل hochladen منفصل — مع möchte يبقى في آخر الجملة: möchte ... hochladen! (خريطة التداخل 10-ي!)"),
  # ═══ u6 «السفر والثقافة» (+11): d1-d5 +2 · d6 +1 ═══
  dict(id="historisch", unit=6, day=1, wordClass="adjective", de="historisch", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (historisch) — تُنوَّن مثل كل الصفات.",
       ar=["تاريخي"], sample=("Das Denkmal ist historisch.", "النصب تاريخي."),
       gap=("Das Denkmal ist ___. (تاريخي!)", "historisch"),
       hunt=("~~das historisch Denkmal~~", "das historische Denkmal"),
       hunt_why="«historisch» صفة — تتغيّن قبل الاسم: das historische Denkmal! (خريطة التداخل 10-ي!)"),
  dict(id="huette", unit=6, day=1, wordClass="noun", de="die Hütte", article="die", gender="die",
       plural="die Hütten", pluralRuleNote="مؤنثة (die! -e!) وجمعها die Hütten (علامة -n!).",
       ar=["الكوخ (المرصد الجبلي!)"], sample=("Die Hütte ist hoch.", "الكوخ مرتفع."),
       gap=("Die ___ ist hoch. (الكوخ!)", "Hütte"),
       hunt=("~~der Hütte ist hoch~~", "die Hütte ist hoch"),
       hunt_why="الألمانية: die Hütte (die! -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="lecker", unit=6, day=2, wordClass="adjective", de="lecker", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (lecker) — تُنوَّن مثل كل الصفات.",
       ar=["لذيذ"], sample=("Das Essen ist lecker.", "الطعام لذيذ."),
       gap=("Das Essen ist ___. (لذيذ!)", "lecker"),
       hunt=("~~das lecker Essen~~", "das leckere Essen"),
       hunt_why="«lecker» صفة — تتغيّن قبل الاسم: das leckere Essen! (خريطة التداخل 10-ي!)"),
  dict(id="kneipe", unit=6, day=2, wordClass="noun", de="die Kneipe", article="die", gender="die",
       plural="die Kneipen", pluralRuleNote="مؤنثة (die! -e!) وجمعها die Kneipen (علامة -n!).",
       ar=["الحانة (الخمارة!)"], sample=("Die Kneipe ist hier.", "الحانة هنا."),
       gap=("Die ___ ist hier. (الحانة!)", "Kneipe"),
       hunt=("~~der Kneipe ist hier~~", "die Kneipe ist hier"),
       hunt_why="الألمانية: die Kneipe (die! -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="klagen", unit=6, day=3, wordClass="verb", de="klagen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (klagt, klagte, hat geklagt) — بلا جمع.",
       ar=["يشتكي (يقاضي!)"], sample=("Wir klagen über das Wetter.", "نشتكي من الطقس."),
       gap=("Wir ___ über das Wetter. (نشتكي!)", "klagen"),
       hunt=("~~Wir klagst über das Wetter~~", "Wir klagen über das Wetter"),
       hunt_why="الفعل klagen: ich klage · du klagst · er/sie klagt — مع wir يبقى klagen! (خريطة التداخل 10-ي!)"),
  dict(id="panne", unit=6, day=3, wordClass="noun", de="die Panne", article="die", gender="die",
       plural="die Pannen", pluralRuleNote="مؤنثة (die! -e!) وجمعها die Pannen (علامة -n!).",
       ar=["العطل (المشكّل!)"], sample=("Die Panne ist schlimm.", "العطل فظيع."),
       gap=("Die ___ ist schlimm. (العطل!)", "Panne"),
       hunt=("~~der Panne ist schlimm~~", "die Panne ist schlimm"),
       hunt_why="الألمانية: die Panne (die! -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="operieren", unit=6, day=4, wordClass="verb", de="operieren", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (operiert, operierte, hat operiert) — بلا جمع.",
       ar=["يُجري عملية!"], sample=("Der Arzt operiert den Mann.", "الطبيب يُجري عملية للرجل."),
       gap=("Der Arzt ___ den Mann. (يُجري عملية!)", "operiert"),
       hunt=("~~Der Arzt operieren den Mann~~", "Der Arzt operiert den Mann"),
       hunt_why="الفعل operieren: ich operiere · du operierst · er/sie operiert — مع er/sie يصبح operiert! (خريطة التداخل 10-ي!)"),
  dict(id="opfer", unit=6, day=4, wordClass="noun", de="das Opfer", article="das", gender="das",
       plural="die Opfer", pluralRuleNote="محايد (das!) وجمعه die Opfer (علامة «-» = مطابق!).",
       ar=["الضحية"], sample=("Das Opfer ist hier.", "الضحية هنا."),
       gap=("Das ___ ist hier. (الضحية!)", "Opfer"),
       hunt=("~~der Opfer ist hier~~", "das Opfer ist hier"),
       hunt_why="الألمانية: das Opfer (das! محايد!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="marke", unit=6, day=5, wordClass="noun", de="die Marke", article="die", gender="die",
       plural="die Marken", pluralRuleNote="مؤنثة (die! -e!) وجمعها die Marken (علامة -n!).",
       ar=["العلامة (الماركة!)"], sample=("Die Marke ist neu.", "العلامة جديدة."),
       gap=("Die ___ ist neu. (العلامة!)", "Marke"),
       hunt=("~~der Marke ist neu~~", "die Marke ist neu"),
       hunt_why="الألمانية: die Marke (die! -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="region", unit=6, day=5, wordClass="noun", de="die Region", article="die", gender="die",
       plural="die Regionen", pluralRuleNote="مؤنثة (die!) وجمعها die Regionen (علامة -n!) — قرض لاتيني.",
       ar=["المنطقة"], sample=("Die Region ist schön.", "المنطقة جميلة."),
       gap=("Die ___ ist schön. (المنطقة!)", "Region"),
       hunt=("~~der Region ist schön~~", "die Region ist schön"),
       hunt_why="الألمانية: die Region (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="picknick", unit=6, day=6, wordClass="noun", de="das Picknick", article="das", gender="das",
       plural="die Picknicks", pluralRuleNote="محايد (das!) وجمعه die Picknicks (علامة -s!) — قرض إنجليزي.",
       ar=["نزهة (بالطبيعة!)"], sample=("Das Picknick ist schön.", "النزهة جميلة."),
       gap=("Das ___ ist schön. (النزهة!)", "Picknick"),
       hunt=("~~der Picknick ist schön~~", "das Picknick ist schön"),
       hunt_why="الألمانية: das Picknick (das! محايد!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
]
SPEAK_MODEL = {
  (5, 1): "Der Reporter ist hier. Die Neuigkeit ist gut, und die Öffentlichkeit liest die Zeitung.",
  (5, 2): "Wir kritisieren den Bericht. Die Produktion ist wichtig, und der Profi ist hier.",
  (5, 3): "Die Realität ist wichtig. Der Bericht ist realistisch, und das ist offenbar korrekt.",
  (5, 4): "Wir protestieren. Das ist öffentlich, und die Reform ist wichtig.",
  (5, 5): "Er ist optimistisch. Das ist peinlich, und das ist merkwürdig.",
  (5, 6): "Wir möchten das Video hochladen!",
  (6, 1): "Das Denkmal ist historisch, und die Hütte ist hoch.",
  (6, 2): "Das Essen ist lecker, und die Kneipe ist hier.",
  (6, 3): "Wir klagen über das Wetter, und die Panne ist schlimm.",
  (6, 4): "Der Arzt operiert den Mann, und das Opfer ist hier.",
  (6, 5): "Die Marke ist neu, und die Region ist schön.",
  (6, 6): "Das Picknick ist schön!",
}
THEMA = {5: "الإعلام والرأي", 6: "السفر والثقافة"}
CRITERIA_FIX = {
  "b1-u5-d1": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u5-d2": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u5-d3": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u5-d4": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u5-d5": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u6-d1": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u6-d2": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u6-d3": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u6-d4": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u6-d5": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u6-d6": [("الكلمات الخمس +", "الكلمات الست +")],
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
        out = ROOT / "tools/dev/.vocab-b1-enrich3-specs.json"
        out.write_text(json.dumps(make_specs(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"specs: {len(WORDS)} → {out}")
    else:
        patch_lessons()
