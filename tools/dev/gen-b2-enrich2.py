# -*- coding: utf-8 -*-
"""D610 · توسعة المحتوى — الدفعة الأولى: b2-u1 «Gesellschaft» (3/يوم → 18/6 = +78!)
كلمات مؤلفة (goetheList: [] — الكشف!) مع kollocation — على نهج gen-b2-u7.
سكربت RUN ONCE (غير idempotent)!"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"

THEMA = "Gesellschaft"

THEMA = "Umwelt und Klima"

SPEAK_MODEL = {
    1: ["Heute haben wir viele neue Wörter zur Umwelt: Umweltbewusstsein, Klimaschutz und Naturkatastrophe.",
        "Der Klimaschutz ist wichtig. Die Naturkatastrophe ist schlecht. Das Umweltbewusstsein ist gut."],
    2: ["Heute haben wir viele neue Wörter zur Energie: Energiewende, Solar und Kohle.",
        "Die Energiewende ist wichtig. Die Kohle ist schlecht. Die Sonnenenergie ist gut."],
    3: ["Heute haben wir viele neue Wörter zum Klima: Treibhaus, Treibhausgas und Frost.",
        "Das Treibhaus ist wichtig. Der Frost ist kalt. Das Treibhausgas ist schlecht."],
    4: ["Heute haben wir viele neue Wörter zu den großen Gefahren: Vulkan, Erdbeben und Lawine.",
        "Der Vulkan ist gefährlich. Das Erdbeben ist gefährlich. Die Lawine ist gefährlich."],
    5: ["Heute haben wir viele neue Wörter zu Wasser und Abfall: Abwasser, Recycling und Müllvermeidung.",
        "Das Abwasser ist schlecht. Das Recycling ist wichtig. Die Müllvermeidung ist gut."],
    6: ["Heute haben wir drei neue Wörter: Biodiversität, Artenvielfalt und Lebensraum.",
        "Die Artenvielfalt ist wichtig. Der Lebensraum ist wichtig. Die Biodiversität ist wichtig."],
}

CRITERIA_FIX = {
    f"b2-u2-d{d}": [("كلمات اليوم الثلاث كلها", "كلمات اليوم الثمانية عشرة كلها")] for d in range(1, 6)
}
CRITERIA_FIX["b2-u2-d6"] = [("كلمات اليوم الثلاث كلها", "كلمات اليوم الست كلها")]

WORDS = {
  # ═══ اليوم 1: Umwelt und Nachhaltigkeit (+15) ═══
  "umweltbewusst": dict(day=1, de="umweltbewusst", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (umweltbewusst) — بلا جمع.",
    ar=["واعٍ بيئياً"], wordClass="adjective", phoneticRisks=["v-f"], grammarRisks=[], wordFamily=["umwelt"],
    sample=("Der Mensch ist umweltbewusst.", "الإنسان واعٍ بيئياً."),
    gap=("Der Mensch ist ___. (واعٍ بيئياً!)", "umweltbewusst"),
    hunt=("~~Der Mensch ist umweltbewusstes~~", "Der Mensch ist umweltbewusst"),
    hunt_why="الصفة umweltbewusst تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "umweltbewusstsein": dict(day=1, de="das Umweltbewusstsein", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Umweltbewusstsein.",
    ar=["الوعي البيئي"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["umweltbewusst"],
    kollocation=("das Umweltbewusstsein haben", "يملك الوعي البيئي", "haben"),
    sample=("Das Umweltbewusstsein ist wichtig.", "الوعي البيئي مهم."),
    gap=("Das ___ ist wichtig. (الوعي البيئي!)", "Umweltbewusstsein"),
    hunt=("~~der Umweltbewusstsein ist wichtig~~", "Das Umweltbewusstsein ist wichtig"),
    hunt_why="الألمانية: das Umweltbewusstsein (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "umweltproblem": dict(day=1, de="das Umweltproblem", article="das", gender="das", plural="die Umweltprobleme",
    pluralRuleNote="محايد (das!) وجمعه die Umweltprobleme (علامة -e!).",
    ar=["المشكلة البيئية"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["umwelt"],
    kollocation=("das Umweltproblem sehen", "يرى المشكلة البيئية", "sehen"),
    sample=("Das Umweltproblem ist groß.", "المشكلة البيئية كبيرة."),
    gap=("Das ___ ist groß. (المشكلة البيئية!)", "Umweltproblem"),
    hunt=("~~der Umweltproblem ist groß~~", "Das Umweltproblem ist groß"),
    hunt_why="الألمانية: das Umweltproblem (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "umweltkatastrophe": dict(day=1, de="die Umweltkatastrophe", article="die", gender="die", plural="die Umweltkatastrophen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Umweltkatastrophen (علامة -n!).",
    ar=["الكارثة البيئية"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["umwelt"],
    kollocation=("die Umweltkatastrophe kommen", "الكارثة البيئية تأتي", "kommen"),
    sample=("Die Umweltkatastrophe ist schlimm.", "الكارثة البيئية فادحة."),
    gap=("Die ___ ist schlimm. (الكارثة البيئية!)", "Umweltkatastrophe"),
    hunt=("~~der Umweltkatastrophe ist schlimm~~", "Die Umweltkatastrophe ist schlimm"),
    hunt_why="الألمانية: die Umweltkatastrophe (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "klimafreundlich": dict(day=1, de="klimafreundlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (klimafreundlich) — بلا جمع.",
    ar=["ودود للمناخ (ملائم!)"], wordClass="adjective", phoneticRisks=["v-f"], grammarRisks=[], wordFamily=["klima"],
    sample=("Das ist klimafreundlich gut.", "هذا ملائم للمناخ."),
    gap=("Das ist ___ gut. (ملائماً للمناخ!)", "klimafreundlich"),
    hunt=("~~Das ist klimafreundliches gut~~", "Das ist klimafreundlich gut"),
    hunt_why="الصفة klimafreundlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "klimaschutz": dict(day=1, de="der Klimaschutz", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Klimaschutz.",
    ar=["حماية المناخ"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["klima"],
    kollocation=("der Klimaschutz schützen", "يحمي حماية المناخ", "schützen"),
    sample=("Der Klimaschutz ist wichtig.", "حماية المناخ مهمة."),
    gap=("Der ___ ist wichtig. (حماية المناخ!)", "Klimaschutz"),
    hunt=("~~der Klimaschutz ist wichtig~~", "Der Klimaschutz ist wichtig"),
    hunt_why="الألمانية: der Klimaschutz (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "klimaneutral": dict(day=1, de="klimaneutral", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (klimaneutral) — بلا جمع.",
    ar=["محايد مناخياً (بلا انبعاثات!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["klima"],
    sample=("Die Stadt ist klimaneutral.", "المدينة محايدة مناخياً."),
    gap=("Die Stadt ist ___. (محايدة مناخياً!)", "klimaneutral"),
    hunt=("~~Die Stadt ist klimaneutrales~~", "Die Stadt ist klimaneutral"),
    hunt_why="الصفة klimaneutral تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "klimaneutralitaet": dict(day=1, de="die Klimaneutralität", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ität!) ويُستعمل عادةً بلا جمع: die Klimaneutralität.",
    ar=["الحياد المناخي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["klimaneutral"],
    kollocation=("die Klimaneutralität haben", "يملك الحياد المناخي", "haben"),
    sample=("Die Klimaneutralität ist wichtig.", "الحياد المناخي مهم."),
    gap=("Die ___ ist wichtig. (الحياد المناخي!)", "Klimaneutralität"),
    hunt=("~~der Klimaneutralität ist wichtig~~", "Die Klimaneutralität ist wichtig"),
    hunt_why="الألمانية: die Klimaneutralität (die! -ität!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "artenschutz": dict(day=1, de="der Artenschutz", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Artenschutz.",
    ar=["حماية الأنواع"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["art"],
    kollocation=("der Artenschutz schützen", "يحمي حماية الأنواع", "schützen"),
    sample=("Der Artenschutz ist wichtig.", "حماية الأنواع مهمة."),
    gap=("Der ___ ist wichtig. (حماية الأنواع!)", "Artenschutz"),
    hunt=("~~der Artenschutz ist wichtig~~", "Der Artenschutz ist wichtig"),
    hunt_why="الألمانية: der Artenschutz (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "naturkatastrophe": dict(day=1, de="die Naturkatastrophe", article="die", gender="die", plural="die Naturkatastrophen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Naturkatastrophen (علامة -n!).",
    ar=["الكارثة الطبيعية"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["natur"],
    kollocation=("die Naturkatastrophe kommen", "الكارثة الطبيعية تأتي", "kommen"),
    sample=("Die Naturkatastrophe ist schlimm.", "الكارثة الطبيعية فادحة."),
    gap=("Die ___ ist schlimm. (الكارثة الطبيعية!)", "Naturkatastrophe"),
    hunt=("~~der Naturkatastrophe ist schlimm~~", "Die Naturkatastrophe ist schlimm"),
    hunt_why="الألمانية: die Naturkatastrophe (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "abholzung": dict(day=1, de="die Abholzung", article="die", gender="die", plural="die Abholzungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Abholzungen (علامة -n!).",
    ar=["إزالة الغابات (القطع!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["holz"],
    kollocation=("die Abholzung sehen", "يرى إزالة الغابات", "sehen"),
    sample=("Die Abholzung ist schlecht.", "إزالة الغابات سيئة."),
    gap=("Die ___ ist schlecht. (إزالة الغابات!)", "Abholzung"),
    hunt=("~~der Abholzung ist schlecht~~", "Die Abholzung ist schlecht"),
    hunt_why="الألمانية: die Abholzung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "waldsterben": dict(day=1, de="das Waldsterben", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Waldsterben.",
    ar=["موت الغابات"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["wald"],
    kollocation=("das Waldsterben sehen", "يرى موت الغابات", "sehen"),
    sample=("Das Waldsterben ist schlecht.", "موت الغابات سيء."),
    gap=("Das ___ ist schlecht. (موت الغابات!)", "Waldsterben"),
    hunt=("~~der Waldsterben ist schlecht~~", "Das Waldsterben ist schlecht"),
    hunt_why="الألمانية: das Waldsterben (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "schonung": dict(day=1, de="die Schonung", article="die", gender="die", plural="die Schonungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Schonungen (علامة -n!).",
    ar=["الترشيد (الرفق بالموارد!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schonen"],
    kollocation=("die Schonung haben", "يملك الترشيد", "haben"),
    sample=("Die Schonung ist wichtig.", "الترشيد مهم."),
    gap=("Die ___ ist wichtig. (الترشيد!)", "Schonung"),
    hunt=("~~der Schonung ist wichtig~~", "Die Schonung ist wichtig"),
    hunt_why="الألمانية: die Schonung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "erhalt": dict(day=1, de="der Erhalt", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Erhalt.",
    ar=["الحفظ (الصيانة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["erhalten"],
    kollocation=("der Erhalt schützen", "يحمي الحفظ", "schützen"),
    sample=("Der Erhalt ist wichtig.", "الحفظ مهم."),
    gap=("Der ___ ist wichtig. (الحفظ!)", "Erhalt"),
    hunt=("~~der Erhalt ist wichtig~~", "Der Erhalt ist wichtig"),
    hunt_why="الألمانية: der Erhalt (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "landschaftlich": dict(day=1, de="landschaftlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (landschaftlich) — بلا جمع.",
    ar=["طبيعي (تجميلي — مشهدي!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["landschaft"],
    sample=("Die Gegend ist landschaftlich schön.", "المنطقة طبيعية جميلة."),
    gap=("Die Gegend ist ___ schön. (طبيعية!)", "landschaftlich"),
    hunt=("~~Die Gegend ist landschaftliches schön~~", "Die Gegend ist landschaftlich schön"),
    hunt_why="الصفة landschaftlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 2: Energie und Ressourcen (+15) ═══
  "energiewende": dict(day=2, de="die Energiewende", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Energiewende.",
    ar=["تحوّل الطاقة"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["energie"],
    kollocation=("die Energiewende machen", "يقوم بتحوّل الطاقة", "machen"),
    sample=("Die Energiewende ist wichtig.", "تحوّل الطاقة مهم."),
    gap=("Die ___ ist wichtig. (تحوّل الطاقة!)", "Energiewende"),
    hunt=("~~der Energiewende ist wichtig~~", "Die Energiewende ist wichtig"),
    hunt_why="الألمانية: die Energiewende (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "solar": dict(day=2, de="solar", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (solar) — بلا جمع.",
    ar=["شمسي (من الشمس!)"], wordClass="adjective", phoneticRisks=["z"], grammarRisks=[], wordFamily=["sonne"],
    sample=("Die Energie ist solar.", "الطاقة شمسية."),
    gap=("Die Energie ist ___. (شمسية!)", "solar"),
    hunt=("~~Die Energie ist solares~~", "Die Energie ist solar"),
    hunt_why="الصفة solar تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "sonnenenergie": dict(day=2, de="die Sonnenenergie", article="die", gender="die", plural="die Sonnenenergien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Sonnenenergien (علامة -n!).",
    ar=["طاقة الشمس"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["sonne"],
    kollocation=("die Sonnenenergie haben", "يملك طاقة الشمس", "haben"),
    sample=("Die Sonnenenergie ist gut.", "طاقة الشمس جيدة."),
    gap=("Die ___ ist gut. (طاقة الشمس!)", "Sonnenenergie"),
    hunt=("~~der Sonnenenergie ist gut~~", "Die Sonnenenergie ist gut"),
    hunt_why="الألمانية: die Sonnenenergie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "windenergie": dict(day=2, de="die Windenergie", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Windenergie.",
    ar=["طاقة الرياح"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wind"],
    kollocation=("die Windenergie haben", "يملك طاقة الرياح", "haben"),
    sample=("Die Windenergie ist gut.", "طاقة الرياح جيدة."),
    gap=("Die ___ ist gut. (طاقة الرياح!)", "Windenergie"),
    hunt=("~~der Windenergie ist gut~~", "Die Windenergie ist gut"),
    hunt_why="الألمانية: die Windenergie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wasserkraft": dict(day=2, de="die Wasserkraft", article="die", gender="die", plural="die Wasserkkräfte",
    pluralRuleNote="مؤنثة (die!) وجمعها die Wasserkkräfte (umlaut + علامة -e!).",
    ar=["طاقة المياه (الكهرومائية!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wasser"],
    kollocation=("die Wasserkraft haben", "يملك طاقة المياه", "haben"),
    sample=("Die Wasserkraft ist gut.", "طاقة المياه جيدة."),
    gap=("Die ___ ist gut. (طاقة المياه!)", "Wasserkraft"),
    hunt=("~~der Wasserkraft ist gut~~", "Die Wasserkraft ist gut"),
    hunt_why="الألمانية: die Wasserkraft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "atomkraft": dict(day=2, de="die Atomkraft", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Atomkraft.",
    ar=["الطاقة النووية"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["atom"],
    kollocation=("die Atomkraft haben", "يملك الطاقة النووية", "haben"),
    sample=("Die Atomkraft ist gefährlich.", "الطاقة النووية خطرة."),
    gap=("Die ___ ist gefährlich. (الطاقة النووية!)", "Atomkraft"),
    hunt=("~~der Atomkraft ist gefährlich~~", "Die Atomkraft ist gefährlich"),
    hunt_why="الألمانية: die Atomkraft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kohle": dict(day=2, de="die Kohle", article="die", gender="die", plural="die Kohlen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Kohlen (علامة -n!).",
    ar=["الفحم"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kohlegrube"],
    kollocation=("die Kohle haben", "يملك الفحم", "haben"),
    sample=("Die Kohle ist schwarz.", "الفحم أسود."),
    gap=("Die ___ ist schwarz. (الفحم!)", "Kohle"),
    hunt=("~~der Kohle ist schwarz~~", "Die Kohle ist schwarz"),
    hunt_why="الألمانية: die Kohle (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gas": dict(day=2, de="das Gas", article="das", gender="das", plural="die Gase",
    pluralRuleNote="محايد (das!) وجمعه die Gase (علامة -e!).",
    ar=["الغاز"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["gasflasche"],
    kollocation=("das Gas haben", "يملك الغاز", "haben"),
    sample=("Das Gas ist wichtig.", "الغاز مهم."),
    gap=("Das ___ ist wichtig. (الغاز!)", "Gas"),
    hunt=("~~der Gas ist wichtig~~", "Das Gas ist wichtig"),
    hunt_why="الألمانية: das Gas (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "erdgas": dict(day=2, de="das Erdgas", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Erdgas.",
    ar=["الغاز الطبيعي"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["erde"],
    kollocation=("das Erdgas haben", "يملك الغاز الطبيعي", "haben"),
    sample=("Das Erdgas ist wichtig.", "الغاز الطبيعي مهم."),
    gap=("Das ___ ist wichtig. (الغاز الطبيعي!)", "Erdgas"),
    hunt=("~~der Erdgas ist wichtig~~", "Das Erdgas ist wichtig"),
    hunt_why="الألمانية: das Erdgas (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "brennstoff": dict(day=2, de="der Brennstoff", article="der", gender="der", plural="die Brennstoffe",
    pluralRuleNote="مذكّر (der!) وجمعه die Brennstoffe (علامة -e!).",
    ar=["الوقود"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["brennen"],
    kollocation=("der Brennstoff haben", "يملك الوقود", "haben"),
    sample=("Der Brennstoff ist wichtig.", "الوقود مهم."),
    gap=("Der ___ ist wichtig. (الوقود!)", "Brennstoff"),
    hunt=("~~der Brennstoff ist wichtig~~", "Der Brennstoff ist wichtig"),
    hunt_why="الألمانية: der Brennstoff (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "kraftstoff": dict(day=2, de="der Kraftstoff", article="der", gender="der", plural="die Kraftstoffe",
    pluralRuleNote="مذكّر (der!) وجمعه die Kraftstoffe (علامة -e!).",
    ar=["وقود المحركات"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["kraft"],
    kollocation=("der Kraftstoff haben", "يملك وقود المحركات", "haben"),
    sample=("Der Kraftstoff ist teuer.", "وقود المحركات غالٍ."),
    gap=("Der ___ ist teuer. (وقود المحركات!)", "Kraftstoff"),
    hunt=("~~der Kraftstoff ist teuer~~", "Der Kraftstoff ist teuer"),
    hunt_why="الألمانية: der Kraftstoff (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "diesel": dict(day=2, de="der Diesel", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Diesel.",
    ar=["الديزل (وقود!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["dieselauto"],
    kollocation=("der Diesel haben", "يملك الديزل", "haben"),
    sample=("Der Diesel ist teuer.", "الديزل غالٍ."),
    gap=("Der ___ ist teuer. (الديزل!)", "Diesel"),
    hunt=("~~der Diesel ist teuer~~", "Der Diesel ist teuer"),
    hunt_why="الألمانية: der Diesel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "wasserstoff": dict(day=2, de="der Wasserstoff", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Wasserstoff.",
    ar=["الهيدروجين"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wasser"],
    kollocation=("der Wasserstoff haben", "يملك الهيدروجين", "haben"),
    sample=("Der Wasserstoff ist wichtig.", "الهيدروجين مهم."),
    gap=("Der ___ ist wichtig. (الهيدروجين!)", "Wasserstoff"),
    hunt=("~~der Wasserstoff ist wichtig~~", "Der Wasserstoff ist wichtig"),
    hunt_why="الألمانية: der Wasserstoff (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "rohstoff": dict(day=2, de="der Rohstoff", article="der", gender="der", plural="die Rohstoffe",
    pluralRuleNote="مذكّر (der!) وجمعه die Rohstoffe (علامة -e!).",
    ar=["المادة الخام"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["roh"],
    kollocation=("der Rohstoff haben", "يملك المادة الخام", "haben"),
    sample=("Der Rohstoff ist wichtig.", "المادة الخام مهمة."),
    gap=("Der ___ ist wichtig. (المادة الخام!)", "Rohstoff"),
    hunt=("~~der Rohstoff ist wichtig~~", "Der Rohstoff ist wichtig"),
    hunt_why="الألمانية: der Rohstoff (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "oekostrom": dict(day=2, de="der Ökostrom", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Ökostrom.",
    ar=["الكهرباء الخضراء"], wordClass="noun", phoneticRisks=["umlaut-o"], grammarRisks=["needs-ein"], wordFamily=["oekologisch"],
    kollocation=("der Ökostrom haben", "يملك الكهرباء الخضراء", "haben"),
    sample=("Der Ökostrom ist gut.", "الكهرباء الخضراء جيدة."),
    gap=("Der ___ ist gut. (الكهرباء الخضراء!)", "Ökostrom"),
    hunt=("~~der Ökostrom ist gut~~", "Der Ökostrom ist gut"),
    hunt_why="الألمانية: der Ökostrom (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 3: Klima und Wetter (+15) ═══
  "treibhaus": dict(day=3, de="das Treibhaus", article="das", gender="das", plural="die Treibhäuser",
    pluralRuleNote="محايد (das!) وجمعه die Treibhäuser (umlaut + علامة -er!).",
    ar=["البيت الزجاجي (الدفيئة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["treiben"],
    kollocation=("das Treibhaus haben", "يملك البيت الزجاجي", "haben"),
    sample=("Das Treibhaus ist wichtig.", "البيت الزجاجي مهم."),
    gap=("Das ___ ist wichtig. (البيت الزجاجي!)", "Treibhaus"),
    hunt=("~~der Treibhaus ist wichtig~~", "Das Treibhaus ist wichtig"),
    hunt_why="الألمانية: das Treibhaus (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "treibhauseffekt": dict(day=3, de="der Treibhauseffekt", article="der", gender="der", plural="die Treibhauseffekte",
    pluralRuleNote="مذكّر (der!) وجمعه die Treibhauseffekte (علامة -e!).",
    ar=["أثر البيت الزجاجي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["treibhaus"],
    kollocation=("der Treibhauseffekt sehen", "يرى أثر البيت الزجاجي", "sehen"),
    sample=("Der Treibhauseffekt ist schlecht.", "أثر البيت الزجاجي سيء."),
    gap=("Der ___ ist schlecht. (أثر البيت الزجاجي!)", "Treibhauseffekt"),
    hunt=("~~der Treibhauseffekt ist schlecht~~", "Der Treibhauseffekt ist schlecht"),
    hunt_why="الألمانية: der Treibhauseffekt (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "treibhausgas": dict(day=3, de="das Treibhausgas", article="das", gender="das", plural="die Treibhausgase",
    pluralRuleNote="محايد (das!) وجمعه die Treibhausgase (علامة -e!).",
    ar=["غاز البيت الزجاجي"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["treibhaus"],
    kollocation=("das Treibhausgas haben", "يملك غاز البيت الزجاجي", "haben"),
    sample=("Das Treibhausgas ist schlecht.", "غاز البيت الزجاجي سيء."),
    gap=("Das ___ ist schlecht. (غاز البيت الزجاجي!)", "Treibhausgas"),
    hunt=("~~der Treibhausgas ist schlecht~~", "Das Treibhausgas ist schlecht"),
    hunt_why="الألمانية: das Treibhausgas (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "abgas": dict(day=3, de="das Abgas", article="das", gender="das", plural="die Abgase",
    pluralRuleNote="محايد (das!) وجمعه die Abgase (علامة -e!).",
    ar=["العوادم (غازات العادم!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["gas"],
    kollocation=("das Abgas haben", "يملك العوادم", "haben"),
    sample=("Das Abgas ist schlecht.", "العوادم سيئة."),
    gap=("Das ___ ist schlecht. (العوادم!)", "Abgas"),
    hunt=("~~der Abgas ist schlecht~~", "Das Abgas ist schlecht"),
    hunt_why="الألمانية: das Abgas (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "ausstoss": dict(day=3, de="der Ausstoß", article="der", gender="der", plural="die Ausstöße",
    pluralRuleNote="مذكّر (der!) وجمعه die Ausstöße (umlaut + علامة -e!).",
    ar=["الانبعاثات (الإطلاق!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["stossen"],
    kollocation=("der Ausstoß haben", "يملك الانبعاثات", "haben"),
    sample=("Der Ausstoß ist schlecht.", "الانبعاثات سيئة."),
    gap=("Der ___ ist schlecht. (الانبعاثات!)", "Ausstoß"),
    hunt=("~~der Ausstoß ist schlecht~~", "Der Ausstoß ist schlecht"),
    hunt_why="الألمانية: der Ausstoß (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "ozonschicht": dict(day=3, de="die Ozonschicht", article="die", gender="die", plural="die Ozonschichten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Ozonschichten (علامة -n!).",
    ar=["طبقة الأوزون"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["ozon"],
    kollocation=("die Ozonschicht schützen", "يحمي طبقة الأوزون", "schützen"),
    sample=("Die Ozonschicht ist wichtig.", "طبقة الأوزون مهمة."),
    gap=("Die ___ ist wichtig. (طبقة الأوزون!)", "Ozonschicht"),
    hunt=("~~der Ozonschicht ist wichtig~~", "Die Ozonschicht ist wichtig"),
    hunt_why="الألمانية: die Ozonschicht (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "jahreszeit": dict(day=3, de="die Jahreszeit", article="die", gender="die", plural="die Jahreszeiten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Jahreszeiten (علامة -n!).",
    ar=["الموسم (الفصل!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["jahr"],
    kollocation=("die Jahreszeit kommen", "الموسم يأتي", "kommen"),
    sample=("Die Jahreszeit ist schön.", "الموسم جميل."),
    gap=("Die ___ ist schön. (الموسم!)", "Jahreszeit"),
    hunt=("~~der Jahreszeit ist schön~~", "Die Jahreszeit ist schön"),
    hunt_why="الألمانية: die Jahreszeit (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "regnerisch": dict(day=3, de="regnerisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (regnerisch) — بلا جمع.",
    ar=["ممطر (مطر!)"], wordClass="adjective", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["regen"],
    sample=("Das Wetter ist regnerisch.", "الطقس ممطر."),
    gap=("Das Wetter ist ___. (ممطر!)", "regnerisch"),
    hunt=("~~Das Wetter ist regnerisches~~", "Das Wetter ist regnerisch"),
    hunt_why="الصفة regnerisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "frost": dict(day=3, de="der Frost", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Frost.",
    ar=["الصقيع (البرد!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["frieren"],
    kollocation=("der Frost kommen", "الصقيع يأتي", "kommen"),
    sample=("Der Frost ist kalt.", "الصقيع بارد."),
    gap=("Der ___ ist kalt. (الصقيع!)", "Frost"),
    hunt=("~~der Frost ist kalt~~", "Der Frost ist kalt"),
    hunt_why="الألمانية: der Frost (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "kaelte": dict(day=3, de="die Kälte", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Kälte.",
    ar=["البرد (البرودة!)"], wordClass="noun", phoneticRisks=["umlaut-a"], grammarRisks=["needs-ein"], wordFamily=["kalt"],
    kollocation=("die Kälte haben", "يملك البرد", "haben"),
    sample=("Die Kälte ist stark.", "البرد شديد."),
    gap=("Die ___ ist stark. (البرد!)", "Kälte"),
    hunt=("~~der Kälte ist stark~~", "Die Kälte ist stark"),
    hunt_why="الألمانية: die Kälte (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "unwetter": dict(day=3, de="das Unwetter", article="das", gender="das", plural="die Unwetter",
    pluralRuleNote="محايد (das!) وجمعه die Unwetter (علامة «-» = مطابق!).",
    ar=["العاصفة (الجوّ السيئ!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wetter"],
    kollocation=("das Unwetter kommen", "العاصفة تأتي", "kommen"),
    sample=("Das Unwetter ist schlimm.", "العاصفة فادحة."),
    gap=("Das ___ ist schlimm. (العاصفة!)", "Unwetter"),
    hunt=("~~der Unwetter ist schlimm~~", "Das Unwetter ist schlimm"),
    hunt_why="الألمانية: das Unwetter (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hurrikan": dict(day=3, de="der Hurrikan", article="der", gender="der", plural="die Hurrikane",
    pluralRuleNote="مذكّر (der!) وجمعه die Hurrikane (علامة -e!).",
    ar=["الإعصار (العاصفة الاستوائية!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["sturm"],
    kollocation=("der Hurrikan kommen", "الإعصار يأتي", "kommen"),
    sample=("Der Hurrikan ist gefährlich.", "الإعصار خطير."),
    gap=("Der ___ ist gefährlich. (الإعصار!)", "Hurrikan"),
    hunt=("~~der Hurrikan ist gefährlich~~", "Der Hurrikan ist gefährlich"),
    hunt_why="الألمانية: der Hurrikan (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "tornado": dict(day=3, de="der Tornado", article="der", gender="der", plural="die Tornados",
    pluralRuleNote="مذكّر (der!) وجمعه die Tornados (علامة -s!).",
    ar=["الزوبعة (الإعصار الحلزوني!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["sturm"],
    kollocation=("der Tornado kommen", "الزوبعة تأتي", "kommen"),
    sample=("Der Tornado ist gefährlich.", "الزوبعة خطيرة."),
    gap=("Der ___ ist gefährlich. (الزوبعة!)", "Tornado"),
    hunt=("~~der Tornado ist gefährlich~~", "Der Tornado ist gefährlich"),
    hunt_why="الألمانية: der Tornado (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "eisschmelze": dict(day=3, de="die Eisschmelze", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Eisschmelze.",
    ar=["ذوبان الجليد"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["eis"],
    kollocation=("die Eisschmelze sehen", "يرى ذوبان الجليد", "sehen"),
    sample=("Die Eisschmelze ist schlecht.", "ذوبان الجليد سيء."),
    gap=("Die ___ ist schlecht. (ذوبان الجليد!)", "Eisschmelze"),
    hunt=("~~der Eisschmelze ist schlecht~~", "Die Eisschmelze ist schlecht"),
    hunt_why="الألمانية: die Eisschmelze (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "niederschlag": dict(day=3, de="der Niederschlag", article="der", gender="der", plural="die Niederschläge",
    pluralRuleNote="مذكّر (der!) وجمعه die Niederschläge (umlaut + علامة -e!).",
    ar=["التساقطات (المطر والثلج!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schlagen"],
    kollocation=("der Niederschlag haben", "يملك التساقطات", "haben"),
    sample=("Der Niederschlag ist hoch.", "التساقطات كثيرة."),
    gap=("Der ___ ist hoch. (التساقطات!)", "Niederschlag"),
    hunt=("~~der Niederschlag ist hoch~~", "Der Niederschlag ist hoch"),
    hunt_why="الألمانية: der Niederschlag (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 4: Naturgefahren und Schutz (+15) ═══
  "lawine": dict(day=4, de="die Lawine", article="die", gender="die", plural="die Lawinen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Lawinen (علامة -n!).",
    ar=["الانهيار الجليدي (الجحافل!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["schnee"],
    kollocation=("die Lawine kommen", "الانهيار الجليدي يأتي", "kommen"),
    sample=("Die Lawine ist gefährlich.", "الانهيار الجليدي خطير."),
    gap=("Die ___ ist gefährlich. (الانهيار الجليدي!)", "Lawine"),
    hunt=("~~der Lawine ist gefährlich~~", "Die Lawine ist gefährlich"),
    hunt_why="الألمانية: die Lawine (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "erdrutsch": dict(day=4, de="der Erdrutsch", article="der", gender="der", plural="die Erdrutsche",
    pluralRuleNote="مذكّر (der!) وجمعه die Erdrutsche (علامة -e!).",
    ar=["انزلاق الأرض"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["erde"],
    kollocation=("der Erdrutsch kommen", "انزلاق الأرض يأتي", "kommen"),
    sample=("Der Erdrutsch ist gefährlich.", "انزلاق الأرض خطير."),
    gap=("Der ___ ist gefährlich. (انزلاق الأرض!)", "Erdrutsch"),
    hunt=("~~der Erdrutsch ist gefährlich~~", "Der Erdrutsch ist gefährlich"),
    hunt_why="الألمانية: der Erdrutsch (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "vulkan": dict(day=4, de="der Vulkan", article="der", gender="der", plural="die Vulkane",
    pluralRuleNote="مذكّر (der!) وجمعه die Vulkane (علامة -e!).",
    ar=["البركان"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["vulkanisch"],
    kollocation=("der Vulkan kommen", "البركان يأتي", "kommen"),
    sample=("Der Vulkan ist gefährlich.", "البركان خطير."),
    gap=("Der ___ ist gefährlich. (البركان!)", "Vulkan"),
    hunt=("~~der Vulkan ist gefährlich~~", "Der Vulkan ist gefährlich"),
    hunt_why="الألمانية: der Vulkan (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "erdbeben": dict(day=4, de="das Erdbeben", article="das", gender="das", plural="die Erdbeben",
    pluralRuleNote="محايد (das!) وجمعه die Erdbeben (علامة «-» = مطابق!).",
    ar=["الزلزال"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["erde"],
    kollocation=("das Erdbeben kommen", "الزلزال يأتي", "kommen"),
    sample=("Das Erdbeben ist gefährlich.", "الزلزال خطير."),
    gap=("Das ___ ist gefährlich. (الزلزال!)", "Erdbeben"),
    hunt=("~~der Erdbeben ist gefährlich~~", "Das Erdbeben ist gefährlich"),
    hunt_why="الألمانية: das Erdbeben (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "hochwasser": dict(day=4, de="das Hochwasser", article="das", gender="das", plural="die Hochwasser",
    pluralRuleNote="محايد (das!) وجمعه die Hochwasser (علامة «-» = مطابق!).",
    ar=["الفيضان (مياه عالية!)"], wordClass="noun", phoneticRisks=["ch-ach-laut","v-f"], grammarRisks=["needs-ein"], wordFamily=["wasser"],
    kollocation=("das Hochwasser kommen", "الفيضان يأتي", "kommen"),
    sample=("Das Hochwasser ist schlimm.", "الفيضان فادح."),
    gap=("Das ___ ist schlimm. (الفيضان!)", "Hochwasser"),
    hunt=("~~der Hochwasser ist schlimm~~", "Das Hochwasser ist schlimm"),
    hunt_why="الألمانية: das Hochwasser (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "moor": dict(day=4, de="das Moor", article="das", gender="das", plural="die Moore",
    pluralRuleNote="محايد (das!) وجمعه die Moore (علامة -e!).",
    ar=["الأرض الرطبة (المرتفعات الطينية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["feucht"],
    kollocation=("das Moor sehen", "يرى الأرض الرطبة", "sehen"),
    sample=("Das Moor ist groß.", "الأرض الرطبة كبيرة."),
    gap=("Das ___ ist groß. (الأرض الرطبة!)", "Moor"),
    hunt=("~~der Moor ist groß~~", "Das Moor ist groß"),
    hunt_why="الألمانية: das Moor (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "acker": dict(day=4, de="der Acker", article="der", gender="der", plural="die Äcker",
    pluralRuleNote="مذكّر (der!) وجمعه die Äcker (umlaut + علامة -e!).",
    ar=["الحقل (الأرض الزراعية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bauer"],
    kollocation=("der Acker haben", "يملك الحقل", "haben"),
    sample=("Der Acker ist groß.", "الحقل كبير."),
    gap=("Der ___ ist groß. (الحقل!)", "Acker"),
    hunt=("~~der Acker ist groß~~", "Der Acker ist groß"),
    hunt_why="الألمانية: der Acker (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "bach": dict(day=4, de="der Bach", article="der", gender="der", plural="die Bäche",
    pluralRuleNote="مذكّر (der!) وجمعه die Bäche (umlaut + علامة -e!).",
    ar=["الجدول (النهر الصغير!)"], wordClass="noun", phoneticRisks=["ch-ach-laut"], grammarRisks=["needs-ein"], wordFamily=["fluss"],
    kollocation=("der Bach fließen", "الجدول يجري", "fließen"),
    sample=("Der Bach ist klein.", "الجدول صغير."),
    gap=("Der ___ ist klein. (الجدول!)", "Bach"),
    hunt=("~~der Bach ist klein~~", "Der Bach ist klein"),
    hunt_why="الألمانية: der Bach (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "pol": dict(day=4, de="der Pol", article="der", gender="der", plural="die Pole",
    pluralRuleNote="مذكّر (der!) وجمعه die Pole (علامة -e!).",
    ar=["القطب"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["polkappe"],
    kollocation=("der Pol haben", "يملك القطب", "haben"),
    sample=("Der Pol ist kalt.", "القطب بارد."),
    gap=("Der ___ ist kalt. (القطب!)", "Pol"),
    hunt=("~~der Pol ist kalt~~", "Der Pol ist kalt"),
    hunt_why="الألمانية: der Pol (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "polkappe": dict(day=4, de="die Polkappe", article="die", gender="die", plural="die Polkappen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Polkappen (علامة -n!).",
    ar=["القبعة القطبية (الجليد القطبي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["pol"],
    kollocation=("die Polkappe schmelzen", "القبعة القطبية تذوب", "schmelzen"),
    sample=("Die Polkappe ist wichtig.", "القبعة القطبية مهمة."),
    gap=("Die ___ ist wichtig. (القبعة القطبية!)", "Polkappe"),
    hunt=("~~der Polkappe ist wichtig~~", "Die Polkappe ist wichtig"),
    hunt_why="الألمانية: die Polkappe (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "eisschild": dict(day=4, de="das Eisschild", article="das", gender="das", plural="die Eisschilde",
    pluralRuleNote="محايد (das!) وجمعه die Eisschilde (علامة -e!).",
    ar=["الدرع الجليدي (الصفيحة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["eis"],
    kollocation=("das Eisschild schmelzen", "الدرع الجليدي يذوب", "schmelzen"),
    sample=("Das Eisschild ist wichtig.", "الدرع الجليدي مهم."),
    gap=("Das ___ ist wichtig. (الدرع الجليدي!)", "Eisschild"),
    hunt=("~~der Eisschild ist wichtig~~", "Das Eisschild ist wichtig"),
    hunt_why="الألمانية: das Eisschild (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "meerespiegel": dict(day=4, de="der Meeresspiegel", article="der", gender="der", plural="die Meeresspiegel",
    pluralRuleNote="مذكّر (der!) وجمعه die Meeresspiegel (علامة «-» = مطابق!).",
    ar=["منسوب البحر"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["meer"],
    kollocation=("der Meeresspiegel steigen", "منسوب البحر يرتفع", "steigen"),
    sample=("Der Meeresspiegel ist hoch.", "منسوب البحر مرتفع."),
    gap=("Der ___ ist hoch. (منسوب البحر!)", "Meeresspiegel"),
    hunt=("~~der Meeresspiegel ist hoch~~", "Der Meeresspiegel ist hoch"),
    hunt_why="الألمانية: der Meeresspiegel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "wasserstand": dict(day=4, de="der Wasserstand", article="der", gender="der", plural="die Wasserstände",
    pluralRuleNote="مذكّر (der!) وجمعه die Wasserstände (umlaut + علامة -e!).",
    ar=["منسوب المياه"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wasser"],
    kollocation=("der Wasserstand steigen", "منسوب المياه يرتفع", "steigen"),
    sample=("Der Wasserstand ist hoch.", "منسوب المياه مرتفع."),
    gap=("Der ___ ist hoch. (منسوب المياه!)", "Wasserstand"),
    hunt=("~~der Wasserstand ist hoch~~", "Der Wasserstand ist hoch"),
    hunt_why="الألمانية: der Wasserstand (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "grundwasser": dict(day=4, de="das Grundwasser", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Grundwasser.",
    ar=["المياه الجوفية"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wasser"],
    kollocation=("das Grundwasser haben", "يملك المياه الجوفية", "haben"),
    sample=("Das Grundwasser ist wichtig.", "المياه الجوفية مهمة."),
    gap=("Das ___ ist wichtig. (المياه الجوفية!)", "Grundwasser"),
    hunt=("~~der Grundwasser ist wichtig~~", "Das Grundwasser ist wichtig"),
    hunt_why="الألمانية: das Grundwasser (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "sanierung": dict(day=4, de="die Sanierung", article="die", gender="die", plural="die Sanierungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Sanierungen (علامة -n!).",
    ar=["الترميم (الإصلاح!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["sanieren"],
    kollocation=("die Sanierung machen", "يقوم بالترميم", "machen"),
    sample=("Die Sanierung ist wichtig.", "الترميم مهم."),
    gap=("Die ___ ist wichtig. (الترميم!)", "Sanierung"),
    hunt=("~~der Sanierung ist wichtig~~", "Die Sanierung ist wichtig"),
    hunt_why="الألمانية: die Sanierung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 5: Wasser und Abfall (+15) ═══
  "abwasser": dict(day=5, de="das Abwasser", article="das", gender="das", plural="die Abwässer",
    pluralRuleNote="محايد (das!) وجمعه die Abwässer (umlaut + علامة -er!).",
    ar=["المياه العادمة"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wasser"],
    kollocation=("das Abwasser haben", "يملك المياه العادمة", "haben"),
    sample=("Das Abwasser ist schlecht.", "المياه العادمة سيئة."),
    gap=("Das ___ ist schlecht. (المياه العادمة!)", "Abwasser"),
    hunt=("~~der Abwasser ist schlecht~~", "Das Abwasser ist schlecht"),
    hunt_why="الألمانية: das Abwasser (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wasserverschmutzung": dict(day=5, de="die Wasserverschmutzung", article="die", gender="die", plural="die Wasserverschmutzungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Wasserverschmutzungen (علامة -n!).",
    ar=["تلوث المياه"], wordClass="noun", phoneticRisks=["ng-velar","v-f"], grammarRisks=["needs-ein"], wordFamily=["verschmutzen"],
    kollocation=("die Wasserverschmutzung sehen", "يرى تلوث المياه", "sehen"),
    sample=("Die Wasserverschmutzung ist schlecht.", "تلوث المياه سيء."),
    gap=("Die ___ ist schlecht. (تلوث المياه!)", "Wasserverschmutzung"),
    hunt=("~~der Wasserverschmutzung ist schlecht~~", "Die Wasserverschmutzung ist schlecht"),
    hunt_why="الألمانية: die Wasserverschmutzung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wasserknappheit": dict(day=5, de="die Wasserknappheit", article="die", gender="die", plural="die Wasserknappheiten",
    pluralRuleNote="مؤنثة (die! -heit!) وجمعها die Wasserknappheiten (علامة -n!).",
    ar=["شحّ المياه"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["knapp"],
    kollocation=("die Wasserknappheit haben", "يملك شحّ المياه", "haben"),
    sample=("Die Wasserknappheit ist schlimm.", "شحّ المياه فادح."),
    gap=("Die ___ ist schlimm. (شحّ المياه!)", "Wasserknappheit"),
    hunt=("~~der Wasserknappheit ist schlimm~~", "Die Wasserknappheit ist schlimm"),
    hunt_why="الألمانية: die Wasserknappheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "muellvermeidung": dict(day=5, de="die Müllvermeidung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Müllvermeidung.",
    ar=["تجنّب النفايات"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["muell"],
    kollocation=("die Müllvermeidung machen", "يقوم بتجنّب النفايات", "machen"),
    sample=("Die Müllvermeidung ist wichtig.", "تجنّب النفايات مهم."),
    gap=("Die ___ ist wichtig. (تجنّب النفايات!)", "Müllvermeidung"),
    hunt=("~~der Müllvermeidung ist wichtig~~", "Die Müllvermeidung ist wichtig"),
    hunt_why="الألمانية: die Müllvermeidung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "muellentsorgung": dict(day=5, de="die Müllentsorgung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Müllentsorgung.",
    ar=["التخلص من النفايات"], wordClass="noun", phoneticRisks=["umlaut-u","z"], grammarRisks=["needs-ein"], wordFamily=["muell"],
    kollocation=("die Müllentsorgung machen", "يقوم بالتخلص من النفايات", "machen"),
    sample=("Die Müllentsorgung ist wichtig.", "التخلص من النفايات مهم."),
    gap=("Die ___ ist wichtig. (التخلص من النفايات!)", "Müllentsorgung"),
    hunt=("~~der Müllentsorgung ist wichtig~~", "Die Müllentsorgung ist wichtig"),
    hunt_why="الألمانية: die Müllentsorgung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "entsorgung": dict(day=5, de="die Entsorgung", article="die", gender="die", plural="die Entsorgungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Entsorgungen (علامة -n!).",
    ar=["الإزالة (التخلص!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["sorgen"],
    kollocation=("die Entsorgung machen", "يقوم بالإزالة", "machen"),
    sample=("Die Entsorgung ist wichtig.", "الإزالة مهمة."),
    gap=("Die ___ ist wichtig. (الإزالة!)", "Entsorgung"),
    hunt=("~~der Entsorgung ist wichtig~~", "Die Entsorgung ist wichtig"),
    hunt_why="الألمانية: die Entsorgung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "recycling": dict(day=5, de="das Recycling", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Recycling.",
    ar=["إعادة التدوير"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["recyceln"],
    kollocation=("das Recycling machen", "يقوم بإعادة التدوير", "machen"),
    sample=("Das Recycling ist wichtig.", "إعادة التدوير مهمة."),
    gap=("Das ___ ist wichtig. (إعادة التدوير!)", "Recycling"),
    hunt=("~~der Recycling ist wichtig~~", "Das Recycling ist wichtig"),
    hunt_why="الألمانية: das Recycling (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "plastikmuell": dict(day=5, de="der Plastikmüll", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Plastikmüll.",
    ar=["نفايات البلاستيك"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["plastik"],
    kollocation=("der Plastikmüll haben", "يملك نفايات البلاستيك", "haben"),
    sample=("Der Plastikmüll ist schlecht.", "نفايات البلاستيك سيئة."),
    gap=("Der ___ ist schlecht. (نفايات البلاستيك!)", "Plastikmüll"),
    hunt=("~~der Plastikmüll ist schlecht~~", "Der Plastikmüll ist schlecht"),
    hunt_why="الألمانية: der Plastikmüll (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "kreislauf": dict(day=5, de="der Kreislauf", article="der", gender="der", plural="die Kreisläufe",
    pluralRuleNote="مذكّر (der!) وجمعه die Kreisläufe (umlaut + علامة -e!).",
    ar=["الدورة (الدورة المغلقة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["kreis"],
    kollocation=("der Kreislauf haben", "يملك الدورة", "haben"),
    sample=("Der Kreislauf ist wichtig.", "الدورة مهمة."),
    gap=("Der ___ ist wichtig. (الدورة!)", "Kreislauf"),
    hunt=("~~der Kreislauf ist wichtig~~", "Der Kreislauf ist wichtig"),
    hunt_why="الألمانية: der Kreislauf (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "kreislaufwirtschaft": dict(day=5, de="die Kreislaufwirtschaft", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Kreislaufwirtschaft.",
    ar=["الاقتصاد الدائري"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["kreislauf"],
    kollocation=("die Kreislaufwirtschaft machen", "يقوم بالاقتصاد الدائري", "machen"),
    sample=("Die Kreislaufwirtschaft ist wichtig.", "الاقتصاد الدائري مهم."),
    gap=("Die ___ ist wichtig. (الاقتصاد الدائري!)", "Kreislaufwirtschaft"),
    hunt=("~~der Kreislaufwirtschaft ist wichtig~~", "Die Kreislaufwirtschaft ist wichtig"),
    hunt_why="الألمانية: die Kreislaufwirtschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "grenzwert": dict(day=5, de="der Grenzwert", article="der", gender="der", plural="die Grenzwerte",
    pluralRuleNote="مذكّر (der!) وجمعه die Grenzwerte (علامة -e!).",
    ar=["القيمة الحدّية"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["grenze"],
    kollocation=("der Grenzwert haben", "يملك القيمة الحدّية", "haben"),
    sample=("Der Grenzwert ist wichtig.", "القيمة الحدّية مهمة."),
    gap=("Der ___ ist wichtig. (القيمة الحدّية!)", "Grenzwert"),
    hunt=("~~der Grenzwert ist wichtig~~", "Der Grenzwert ist wichtig"),
    hunt_why="الألمانية: der Grenzwert (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "messstation": dict(day=5, de="die Messstation", article="die", gender="die", plural="die Messstationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Messstationen (علامة -n!).",
    ar=["محطة القياس"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["messen"],
    kollocation=("die Messstation haben", "يملك محطة القياس", "haben"),
    sample=("Die Messstation ist wichtig.", "محطة القياس مهمة."),
    gap=("Die ___ ist wichtig. (محطة القياس!)", "Messstation"),
    hunt=("~~der Messstation ist wichtig~~", "Die Messstation ist wichtig"),
    hunt_why="الألمانية: die Messstation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "energieeffizient": dict(day=5, de="energieeffizient", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (energieeffizient) — بلا جمع.",
    ar=["موفّر للطاقة (كفوء!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[], wordFamily=["energie"],
    sample=("Das Haus ist energieeffizient.", "البيت موفّر للطاقة."),
    gap=("Das Haus ist ___. (موفّر للطاقة!)", "energieeffizient"),
    hunt=("~~Das Haus ist energieeffizientes~~", "Das Haus ist energieeffizient"),
    hunt_why="الصفة energieeffizient تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "energiesparen": dict(day=5, de="das Energiesparen", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Energiesparen.",
    ar=["ترشيد الطاقة"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["energie"],
    kollocation=("das Energiesparen machen", "يقوم بترشيد الطاقة", "machen"),
    sample=("Das Energiesparen ist wichtig.", "ترشيد الطاقة مهم."),
    gap=("Das ___ ist wichtig. (ترشيد الطاقة!)", "Energiesparen"),
    hunt=("~~der Energiesparen ist wichtig~~", "Das Energiesparen ist wichtig"),
    hunt_why="الألمانية: das Energiesparen (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "bedrohung": dict(day=5, de="die Bedrohung", article="die", gender="die", plural="die Bedrohungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Bedrohungen (علامة -n!).",
    ar=["التهديد"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["bedrohen"],
    kollocation=("die Bedrohung sehen", "يرى التهديد", "sehen"),
    sample=("Die Bedrohung ist groß.", "التهديد كبير."),
    gap=("Die ___ ist groß. (التهديد!)", "Bedrohung"),
    hunt=("~~der Bedrohung ist groß~~", "Die Bedrohung ist groß"),
    hunt_why="الألمانية: die Bedrohung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 6: Artenvielfalt und Zukunft (+3) ═══
  "biodiversitaet": dict(day=6, de="die Biodiversität", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ität!) ويُستعمل عادةً بلا جمع: die Biodiversität.",
    ar=["التنوع البيئي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["bio"],
    kollocation=("die Biodiversität schützen", "يحمي التنوع البيئي", "schützen"),
    sample=("Die Biodiversität ist wichtig.", "التنوع البيئي مهم."),
    gap=("Die ___ ist wichtig. (التنوع البيئي!)", "Biodiversität"),
    hunt=("~~der Biodiversität ist wichtig~~", "Die Biodiversität ist wichtig"),
    hunt_why="الألمانية: die Biodiversität (die! -ität!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "artenvielfalt": dict(day=6, de="die Artenvielfalt", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Artenvielfalt.",
    ar=["تنوّع الأنواع"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["art"],
    kollocation=("die Artenvielfalt schützen", "يحمي تنوّع الأنواع", "schützen"),
    sample=("Die Artenvielfalt ist wichtig.", "تنوّع الأنواع مهم."),
    gap=("Die ___ ist wichtig. (تنوّع الأنواع!)", "Artenvielfalt"),
    hunt=("~~der Artenvielfalt ist wichtig~~", "Die Artenvielfalt ist wichtig"),
    hunt_why="الألمانية: die Artenvielfalt (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "lebensraum": dict(day=6, de="der Lebensraum", article="der", gender="der", plural="die Lebensräume",
    pluralRuleNote="مذكّر (der!) وجمعه die Lebensräume (umlaut + علامة -e!).",
    ar=["موطن الأحياء (المجال الحيوي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["leben"],
    kollocation=("der Lebensraum schützen", "يحمي موطن الأحياء", "schützen"),
    sample=("Der Lebensraum ist wichtig.", "موطن الأحياء مهم."),
    gap=("Der ___ ist wichtig. (موطن الأحياء!)", "Lebensraum"),
    hunt=("~~der Lebensraum ist wichtig~~", "Der Lebensraum ist wichtig"),
    hunt_why="الألمانية: der Lebensraum (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
}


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


def build_words(days: dict) -> None:
    for wid, w in WORDS.items():
        day = f"b2-u2-d{w['day']}"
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
        doc["chunk"] = False
        doc["wordFamily"] = w["wordFamily"]
        doc["sampleSentence"] = {"de": w["sample"][0], "ar": w["sample"][1], "sourceLesson": day}
        doc["level"] = "B2"
        doc["unit"] = 2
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
        lid = f"b2-u2-d{day}"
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
                "textDe": text, "priority": "P2", "lessonRefs": [f"b2-u2-d{w['day']}"], **m,
            })
            added += 1
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"word audio: +{added} (القديم لم يُمس)")


if __name__ == "__main__":
    import sys
    build_words(None)
    patch_lessons()
    build_audio()
    print("DONE")
