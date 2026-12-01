#!/usr/bin/env python3
# tools/dev/gen-vocab-b1-enrich3.py — الدفعة 560 · D606: الغنيات التدريجية B1 — الدفعة الثالثة (u5+u6 · +27 كلمة!).
# u5 «الإعلام والرأي» (15×5/5 → 18×5/6 = +16) · u6 «السفر والثقافة» (16×5/5 → 18×5/6 = +11).
# آلة: specs → tools/word-entry-generator.ts + ترقيع الدروس (نفس enrich1/enrich2!). keine sich-Verben · möchte-style للمنفصل!
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORDS = [
  # ═══ u7 «البيئة والطبيعة» (+11): d1-d5 +2 · d6 +1 ═══
  dict(id="abgase", unit=7, day=1, wordClass="noun", de="die Abgase", article="die", gender="die",
       plural="-", pluralRuleNote="يُستعمل جمعاً فقط: die Abgase (غازات العادم!).",
       ar=["الغازات (العادم!)"], sample=("Die Abgase sind schlecht für die Umwelt.", "الغازات الضارة سيئة للبيئة."),
       gap=("Die ___ sind schlecht für die Umwelt. (الغازات!)", "Abgase"),
       hunt=("~~das Abgase sind schlecht für die Umwelt~~", "Die Abgase sind schlecht für die Umwelt"),
       hunt_why="الألمانية: die Abgase (جمع فقط!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="entsorgen", unit=7, day=1, wordClass="verb", de="entsorgen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (entsorgt, entsorgte, hat entsorgt) — بلا جمع.",
       ar=["يتخلّص من (النفايات!)"], sample=("Wir entsorgen den Abfall.", "نتخلّص من النفايات."),
       gap=("Wir ___ den Abfall. (نتخلّص!)", "entsorgen"),
       hunt=("~~Wir entsorgst den Abfall~~", "Wir entsorgen den Abfall"),
       hunt_why="الفعل entsorgen: ich entsorge · du entsorgst · er/sie entsorgt — مع wir يبقى entsorgen! (خريطة التداخل 10-ي!)"),
  dict(id="kuenstlich", unit=7, day=2, wordClass="adjective", de="künstlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (künstlich) — بلا جمع.",
       ar=["اصطناعي"], sample=("Die Blume ist künstlich.", "الزهرة اصطناعية."),
       gap=("Die Blume ist ___. (اصطناعية!)", "künstlich"),
       hunt=("~~Die Blume ist künstliches~~", "Die Blume ist künstlich"),
       hunt_why="الصفة künstlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="biologisch", unit=7, day=2, wordClass="adjective", de="biologisch", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (biologisch) — بلا جمع.",
       ar=["عضوي (بيولوجي!)"], sample=("Das Essen ist biologisch.", "الطعام عضوي."),
       gap=("Das Essen ist ___. (عضوي!)", "biologisch"),
       hunt=("~~Das Essen ist biologisches~~", "Das Essen ist biologisch"),
       hunt_why="الصفة biologisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="blitz", unit=7, day=3, wordClass="noun", de="der Blitz", article="der", gender="der",
       plural="die Blitze", pluralRuleNote="مذكّر (der!) وجمعه die Blitze (علامة -e!).",
       ar=["البرق"], sample=("Der Blitz ist hell.", "البرق ساطع."),
       gap=("Der ___ ist hell. (البرق!)", "Blitz"),
       hunt=("~~das Blitz ist hell~~", "Der Blitz ist hell"),
       hunt_why="الألمانية: der Blitz (der!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="donner", unit=7, day=3, wordClass="noun", de="der Donner", article="der", gender="der",
       plural="-", pluralRuleNote="يُستعمل عادةً بلا جمع: der Donner.",
       ar=["الرعد"], sample=("Wir hören den Donner.", "نسمع الرعد."),
       gap=("Wir hören den ___. (الرعد!)", "Donner"),
       hunt=("~~Wir hören das Donner~~", "Wir hören den Donner"),
       hunt_why="الألمانية: der Donner (der!) — den Donner! (خريطة التداخل 10-ي!)"),
  dict(id="klettern", unit=7, day=4, wordClass="verb", de="klettern", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (klettert, kletterte, ist geklettert) — بلا جمع.",
       ar=["يتسلّق"], sample=("Wir klettern auf den Berg.", "نتسلّق الجبل."),
       gap=("Wir ___ auf den Berg. (نتسلّق!)", "klettern"),
       hunt=("~~Wir kletterst auf den Berg~~", "Wir klettern auf den Berg"),
       hunt_why="الفعل klettern: ich klettere · du kletterst · er/sie klettert — مع wir يبقى klettern! (خريطة التداخل 10-ي!)"),
  dict(id="zelten", unit=7, day=4, wordClass="verb", de="zelten", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (zeltet, zeltete, hat gezeltet) — بلا جمع.",
       ar=["يقضي في خيمة (تخييم!)"], sample=("Wir zelten im Wald.", "نخيّم في الغابة."),
       gap=("Wir ___ im Wald. (نخيّم!)", "zelten"),
       hunt=("~~Wir zeltst im Wald~~", "Wir zelten im Wald"),
       hunt_why="الفعل zelten: ich zelte · du zeltest · er/sie zeltet — مع wir يبقى zelten! (خريطة التداخل 10-ي!)"),
  dict(id="nebel", unit=7, day=5, wordClass="noun", de="der Nebel", article="der", gender="der",
       plural="-", pluralRuleNote="يُستعمل عادةً بلا جمع: der Nebel.",
       ar=["الضباب"], sample=("Der Nebel ist heute stark.", "الضباب اليوم كثيف."),
       gap=("Der ___ ist heute stark. (الضباب!)", "Nebel"),
       hunt=("~~die Nebel ist heute stark~~", "Der Nebel ist heute stark"),
       hunt_why="الألمانية: der Nebel (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="mond", unit=7, day=5, wordClass="noun", de="der Mond", article="der", gender="der",
       plural="die Monde", pluralRuleNote="مذكّر (der!) وجمعه die Monde (علامة -e!).",
       ar=["القمر"], sample=("Der Mond ist hell.", "القمر ساطع."),
       gap=("Der ___ ist hell. (القمر!)", "Mond"),
       hunt=("~~die Mond ist hell~~", "Der Mond ist hell"),
       hunt_why="الألمانية: der Mond (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="honig", unit=7, day=6, wordClass="noun", de="der Honig", article="der", gender="der",
       plural="-", pluralRuleNote="يُستعمل عادةً بلا جمع: der Honig.",
       ar=["العسل"], sample=("Wir essen den Honig zum Frühstück.", "نأكل العسل في الفطور."),
       gap=("Wir essen den ___ zum Frühstück. (العسل!)", "Honig"),
       hunt=("~~Wir essen die Honig zum Frühstück~~", "Wir essen den Honig zum Frühstück"),
       hunt_why="الألمانية: der Honig (der!) — den Honig! (خريطة التداخل 10-ي!)"),
  # ═══ u8 «العمل والمهن» (+11): d1-d5 +2 · d6 +1 ═══
  dict(id="anstellen", unit=8, day=1, wordClass="verb", de="anstellen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل منفصل (stellt an, stellte an, hat angestellt) — بلا جمع.",
       ar=["يُوظّف (يستأجر!)"], sample=("Wir möchten einen Koch anstellen.", "نريد أن نوظّف طاهياً."),
       gap=("Wir möchten einen Koch ___. (نوظّف!)", "anstellen"),
       hunt=("~~Wir stellen einen Koch an möchten~~", "Wir möchten einen Koch anstellen"),
       hunt_why="الفعل المنفصل anstellen: مع möchte يبقى infinitive في النهاية! (خريطة التداخل 10-ي!)"),
  dict(id="entlassen", unit=8, day=1, wordClass="verb", de="entlassen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (entlässt, entließ, hat entlassen) — بلا جمع.",
       ar=["يُفصَل (من العمل!)"], sample=("Wir möchten den Mann entlassen.", "نريد أن نُفصَل الرجل."),
       gap=("Wir möchten den Mann ___. (نُفصَل!)", "entlassen"),
       hunt=("~~Wir entlassenst den Mann~~", "Wir möchten den Mann entlassen"),
       hunt_why="الفعل entlassen: ich entlasse · du entlässt · er/sie entlässt — مع möchten يبقى entlassen في النهاية! (خريطة التداخل 10-ي!)"),
  dict(id="arbeitserlaubnis", unit=8, day=2, wordClass="noun", de="die Arbeitserlaubnis", article="die", gender="die",
       plural="die Arbeitserlaubnisse", pluralRuleNote="مؤنثة (die!) وجمعها die Arbeitserlaubnisse (علامة -e!).",
       ar=["تصريح العمل"], sample=("Die Arbeitserlaubnis ist wichtig.", "تصريح العمل مهم."),
       gap=("Die ___ ist wichtig. (تصريح العمل!)", "Arbeitserlaubnis"),
       hunt=("~~das Arbeitserlaubnis ist wichtig~~", "Die Arbeitserlaubnis ist wichtig"),
       hunt_why="الألمانية: die Arbeitserlaubnis (die!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="halbtags", unit=8, day=2, wordClass="adverb", de="halbtags", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (halbtags) — بلا جمع.",
       ar=["بنصف يوم (دوام جزئي!)"], sample=("Sie arbeitet halbtags.", "هي تعمل بنصف يوم."),
       gap=("Sie arbeitet ___. (بنصف يوم!)", "halbtags"),
       hunt=("~~Sie arbeitet halbtag~~", "Sie arbeitet halbtags"),
       hunt_why="الظرف halbtags ينتهي بـ-s! (خريطة التداخل 10-ي!)"),
  dict(id="handel", unit=8, day=3, wordClass="noun", de="der Handel", article="der", gender="der",
       plural="-", pluralRuleNote="مذكّر (der!) ويُستعمل غالباً بلا جمع: der Handel.",
       ar=["التجارة"], sample=("Der Handel ist wichtig.", "التجارة مهمة."),
       gap=("Der ___ ist wichtig. (التجارة!)", "Handel"),
       hunt=("~~die Handel ist wichtig~~", "Der Handel ist wichtig"),
       hunt_why="الألمانية: der Handel (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="haendler", unit=8, day=3, wordClass="noun", de="der Händler", article="der", gender="der",
       plural="die Händler", pluralRuleNote="مذكّر (der!) وجمعه die Händler (علامة «-»!) — والمؤنث die Händlerin.",
       ar=["التاجر"], sample=("Der Händler verkauft Obst.", "التاجر يبيع الفاكهة."),
       gap=("Der ___ verkauft Obst. (التاجر!)", "Händler"),
       hunt=("~~die Händler verkauft Obst~~", "Der Händler verkauft Obst"),
       hunt_why="الألمانية: der Händler (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="gruenden", unit=8, day=4, wordClass="verb", de="gründen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (gründet, gründete, hat gegründet) — بلا جمع.",
       ar=["يؤسّس (شركة!)"], sample=("Er möchte eine Firma gründen.", "يريد أن يؤسّس شركة."),
       gap=("Er möchte eine Firma ___. (يؤسّس!)", "gründen"),
       hunt=("~~Er gründet eine Firma möchte~~", "Er möchte eine Firma gründen"),
       hunt_why="الفعل gründen: مع möchte يبقى infinitive في النهاية! (خريطة التداخل 10-ي!)"),
  dict(id="finanziell", unit=8, day=4, wordClass="adjective", de="finanziell", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (finanziell) — بلا جمع.",
       ar=["مالي"], sample=("Die Situation ist finanziell gut.", "الوضع مالي جيد."),
       gap=("Die Situation ist ___ gut. (مالياً!)", "finanziell"),
       hunt=("~~Die Situation ist finanzielles gut~~", "Die Situation ist finanziell gut"),
       hunt_why="الصفة finanziell تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="bedarf", unit=8, day=5, wordClass="noun", de="der Bedarf", article="der", gender="der",
       plural="die Bedarfe", pluralRuleNote="مذكّر (der!) وجمعه die Bedarfe (نادر!) — غالباً مفرد.",
       ar=["الحاجة (الطلب!)"], sample=("Der Bedarf ist hoch.", "الحاجة كبيرة."),
       gap=("Der ___ ist hoch. (الحاجة!)", "Bedarf"),
       hunt=("~~die Bedarf ist hoch~~", "Der Bedarf ist hoch"),
       hunt_why="الألمانية: der Bedarf (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="fordern", unit=8, day=5, wordClass="verb", de="fordern", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (fordert, forderte, hat gefordert) — بلا جمع.",
       ar=["يطالب (يطلب!)"], sample=("Wir fordern eine Antwort.", "نطالب بجواب."),
       gap=("Wir ___ eine Antwort. (نطالب!)", "fordern"),
       hunt=("~~Wir fordernst eine Antwort~~", "Wir fordern eine Antwort"),
       hunt_why="الفعل fordern: ich fordere · du forderst · er/sie fordert — مع wir يبقى fordern! (خريطة التداخل 10-ي!)"),
  dict(id="architekt", unit=8, day=6, wordClass="noun", de="der Architekt", article="der", gender="der",
       plural="die Architekten", pluralRuleNote="مذكّر (der!) وجمعه die Architekten (علامة -en! — n-Deklination!) — والمؤنث die Architektin.",
       ar=["مهندس معماري"], sample=("Der Architekt baut ein Haus.", "المهندس المعماري يبني بيتاً."),
       gap=("Der ___ baut ein Haus. (المهندس المعماري!)", "Architekt"),
       hunt=("~~die Architekt baut ein Haus~~", "Der Architekt baut ein Haus"),
       hunt_why="الألمانية: der Architekt (der! — n-Deklination!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
]
SPEAK_MODEL = {
  (7, 1): [
    "Heute haben wir zwei neue Wörter: die Abgase und entsorgen.",
    "Die Abgase sind schlecht für die Umwelt. Wir entsorgen den Abfall richtig.",
  ],
  (7, 2): [
    "Heute haben wir zwei neue Wörter: künstlich und biologisch.",
    "Die Blume ist künstlich. Das Essen ist biologisch.",
  ],
  (7, 3): [
    "Heute haben wir zwei neue Wörter: der Blitz und der Donner.",
    "Es blitzt am Himmel. Wir hören den Donner.",
  ],
  (7, 4): [
    "Heute haben wir zwei neue Wörter: klettern und zelten.",
    "Wir klettern auf den Berg. Wir zelten im Wald.",
  ],
  (7, 5): [
    "Heute haben wir zwei neue Wörter: der Nebel und der Mond.",
    "Der Nebel ist heute stark. Der Mond ist hell.",
  ],
  (7, 6): [
    "Heute haben wir ein neues Wort: der Honig.",
    "Der Honig ist neu. Wir essen den Honig zum Frühstück.",
  ],
  (8, 1): [
    "Heute haben wir zwei neue Wörter: anstellen und entlassen.",
    "Wir möchten einen Koch anstellen. Wir möchten den Mann entlassen.",
  ],
  (8, 2): [
    "Heute haben wir zwei neue Wörter: die Arbeitserlaubnis und halbtags.",
    "Die Arbeitserlaubnis ist wichtig. Sie arbeitet halbtags.",
  ],
  (8, 3): [
    "Heute haben wir zwei neue Wörter: der Handel und der Händler.",
    "Der Handel ist wichtig. Der Händler verkauft Obst.",
  ],
  (8, 4): [
    "Heute haben wir zwei neue Wörter: gründen und finanziell.",
    "Er möchte eine Firma gründen. Die Situation ist finanziell gut.",
  ],
  (8, 5): [
    "Heute haben wir zwei neue Wörter: der Bedarf und fordern.",
    "Der Bedarf ist hoch. Wir fordern eine Antwort.",
  ],
  (8, 6): [
    "Heute haben wir ein neues Wort: der Architekt.",
    "Der Architekt ist neu. Der Architekt baut ein Haus.",
  ],
}
THEMA = {5: "الإعلام والرأي", 6: "السفر والثقافة",
  7: "البيئة والطبيعة", 8: "العمل والمهن",
}
CRITERIA_FIX = {
  (7, 1): [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  (7, 2): [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  (7, 3): [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  (7, 4): [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  (7, 5): [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  (7, 6): [("الكلمات الخمس +", "الكلمات الست +")],
  (8, 1): [("الكلمات الست عشرة +", "الكلمات الثمانية عشرة +")],
  (8, 2): [("الكلمات الست عشرة +", "الكلمات الثمانية عشرة +")],
  (8, 3): [("الكلمات الست عشرة +", "الكلمات الثمانية عشرة +")],
  (8, 4): [("الكلمات الست عشرة +", "الكلمات الثمانية عشرة +")],
  (8, 5): [("الكلمات الست عشرة +", "الكلمات الثمانية عشرة +")],
  (8, 6): [("الكلمات الخمس +", "الكلمات الست +")],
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
        speak = " ".join(SPEAK_MODEL[(unit, day)])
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
        out = ROOT / "tools/dev/.vocab-b1-enrich4-specs.json"
        out.write_text(json.dumps(make_specs(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"specs: {len(WORDS)} → {out}")
    else:
        patch_lessons()
