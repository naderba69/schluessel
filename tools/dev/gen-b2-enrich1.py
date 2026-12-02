# -*- coding: utf-8 -*-
"""D610 · توسعة المحتوى — الدفعة الأولى: b2-u1 «Gesellschaft» (3/يوم → 18/6 = +78!)
كلمات مؤلفة (goetheList: [] — الكشف!) مع kollocation — على نهج gen-b2-u7.
سكربت RUN ONCE (غير idempotent)!"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"

THEMA = "Gesellschaft"

WORDS = {
  # ═══ اليوم 1: Werte und Begegnung (+15) ═══
  "akzeptanz": dict(day=1, de="die Akzeptanz", article="die", gender="die", plural="die Akzeptanzen",
    pluralRuleNote="مؤنثة (die! -anz!) وجمعها die Akzeptanzen (علامة -n!).",
    ar=["القبول (التقبّل!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["akzeptieren"],
    kollocation=("die Akzeptanz finden", "يجد القبول", "finden"),
    sample=("Die Akzeptanz ist wichtig.", "القبول مهم."),
    gap=("Die ___ ist wichtig. (القبول!)", "Akzeptanz"),
    hunt=("~~der Akzeptanz ist wichtig~~", "Die Akzeptanz ist wichtig"),
    hunt_why="الألمانية: die Akzeptanz (die! -anz!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "ausgrenzung": dict(day=1, de="die Ausgrenzung", article="die", gender="die", plural="die Ausgrenzungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Ausgrenzungen (علامة -n!).",
    ar=["الإقصاء (الاستبعاد!)"], wordClass="noun", phoneticRisks=["ng-velar"], grammarRisks=["needs-ein"], wordFamily=["ausgrenzen"],
    kollocation=("die Ausgrenzung bekämpfen", "يواجه الإقصاء", "bekämpfen"),
    sample=("Die Ausgrenzung ist schlecht.", "الإقصاء سيّئ."),
    gap=("Die ___ ist schlecht. (الإقصاء!)", "Ausgrenzung"),
    hunt=("~~der Ausgrenzung ist schlecht~~", "Die Ausgrenzung ist schlecht"),
    hunt_why="الألمانية: die Ausgrenzung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "diskriminierung": dict(day=1, de="die Diskriminierung", article="die", gender="die", plural="die Diskriminierungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Diskriminierungen (علامة -n!).",
    ar=["التمييز (الاضطهاد!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["diskriminieren"],
    kollocation=("die Diskriminierung vermeiden", "يتجنّب التمييز", "vermeiden"),
    sample=("Die Diskriminierung ist schlecht.", "التمييز سيّئ."),
    gap=("Die ___ ist schlecht. (التمييز!)", "Diskriminierung"),
    hunt=("~~der Diskriminierung ist schlecht~~", "Die Diskriminierung ist schlecht"),
    hunt_why="الألمانية: die Diskriminierung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "vorurteil": dict(day=1, de="das Vorurteil", article="das", gender="das", plural="die Vorurteile",
    pluralRuleNote="محايد (das!) وجمعه die Vorurteile (علامة -e!).",
    ar=["التحيّز (الرأي المسبق!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["urteil"],
    kollocation=("das Vorurteil haben", "يكون متحيّزاً", "haben"),
    sample=("Das Vorurteil ist schlecht.", "التحيّز سيّئ."),
    gap=("Das ___ ist schlecht. (التحيّز!)", "Vorurteil"),
    hunt=("~~der Vorurteil ist schlecht~~", "Das Vorurteil ist schlecht"),
    hunt_why="الألمانية: das Vorurteil (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "zugehoerigkeit": dict(day=1, de="die Zugehörigkeit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -keit!) ويُستعمل عادةً بلا جمع: die Zugehörigkeit.",
    ar=["الانتماء"], wordClass="noun", phoneticRisks=["ch-ich-laut", "g-velar"], grammarRisks=["needs-ein"], wordFamily=["gehoeren"],
    kollocation=("die Zugehörigkeit spüren", "يشعر بالانتماء", "spüren"),
    sample=("Die Zugehörigkeit ist wichtig.", "الانتماء مهم."),
    gap=("Die ___ ist wichtig. (الانتماء!)", "Zugehörigkeit"),
    hunt=("~~der Zugehörigkeit ist wichtig~~", "Die Zugehörigkeit ist wichtig"),
    hunt_why="الألمانية: die Zugehörigkeit (die! -keit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "tolerant": dict(day=1, de="tolerant", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (tolerant) — بلا جمع.",
    ar=["متسامح"], wordClass="adjective", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["toleranz"],
    sample=("Der Mensch ist tolerant.", "الإنسان متسامح."),
    gap=("Der Mensch ist ___. (متسامح!)", "tolerant"),
    hunt=("~~Der Mensch ist tolerantes~~", "Der Mensch ist tolerant"),
    hunt_why="الصفة tolerant تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "aufgeschlossen": dict(day=1, de="aufgeschlossen", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (aufgeschlossen) — بلا جمع.",
    ar=["منفتح (متقبّل!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["schliessen"],
    sample=("Der Mensch ist aufgeschlossen.", "الإنسان منفتح."),
    gap=("Der Mensch ist ___. (منفتح!)", "aufgeschlossen"),
    hunt=("~~Der Mensch ist aufgeschlossenes~~", "Der Mensch ist aufgeschlossen"),
    hunt_why="الصفة aufgeschlossen تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "respektvoll": dict(day=1, de="respektvoll", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (respektvoll) — بلا جمع.",
    ar=["محترم (بإجلال!)"], wordClass="adjective", phoneticRisks=["v-f"], grammarRisks=[], wordFamily=["respekt"],
    sample=("Der Mensch ist respektvoll.", "الإنسان محترم."),
    gap=("Der Mensch ist ___. (محترم!)", "respektvoll"),
    hunt=("~~Der Mensch ist respektvolles~~", "Der Mensch ist respektvoll"),
    hunt_why="الصفة respektvoll تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "ruecksichtsvoll": dict(day=1, de="rücksichtsvoll", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (rücksichtsvoll) — بلا جمع.",
    ar=["مراعٍ (لظروف الآخرين!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut", "v-f"], grammarRisks=[], wordFamily=["ruecksicht"],
    sample=("Der Mensch ist rücksichtsvoll.", "الإنسان مراعٍ."),
    gap=("Der Mensch ist ___. (مراعٍ!)", "rücksichtsvoll"),
    hunt=("~~Der Mensch ist rücksichtsvolles~~", "Der Mensch ist rücksichtsvoll"),
    hunt_why="الصفة rücksichtsvoll تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "sorgsam": dict(day=1, de="sorgsam", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (sorgsam) — بلا جمع.",
    ar=["مُتقن (بعناية!)"], wordClass="adjective", phoneticRisks=["s-z"], grammarRisks=[], wordFamily=["sorgen"],
    sample=("Die Arbeit ist sorgsam.", "العمل مُتقن."),
    gap=("Die Arbeit ist ___. (مُتقن!)", "sorgsam"),
    hunt=("~~Die Arbeit ist sorgsames~~", "Die Arbeit ist sorgsam"),
    hunt_why="الصفة sorgsam تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "miteinander": dict(day=1, de="das Miteinander", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Miteinander.",
    ar=["المعيشة المتبادلة (العيش معاً!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["einander"],
    kollocation=("das Miteinander pflegen", "يعتني بالعيش معاً", "pflegen"),
    sample=("Das Miteinander ist wichtig.", "العيش معاً مهم."),
    gap=("Das ___ ist wichtig. (العيش معاً!)", "Miteinander"),
    hunt=("~~der Miteinander ist wichtig~~", "Das Miteinander ist wichtig"),
    hunt_why="الألمانية: das Miteinander (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "aufrichtigkeit": dict(day=1, de="die Aufrichtigkeit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -keit!) ويُستعمل عادةً بلا جمع: die Aufrichtigkeit.",
    ar=["الإخلاص (الصدق!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["aufrichtig"],
    kollocation=("die Aufrichtigkeit zeigen", "يُظهر الإخلاص", "zeigen"),
    sample=("Die Aufrichtigkeit ist wichtig.", "الإخلاص مهم."),
    gap=("Die ___ ist wichtig. (الإخلاص!)", "Aufrichtigkeit"),
    hunt=("~~der Aufrichtigkeit ist wichtig~~", "Die Aufrichtigkeit ist wichtig"),
    hunt_why="الألمانية: die Aufrichtigkeit (die! -keit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "ehrlichkeit": dict(day=1, de="die Ehrlichkeit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -keit!) ويُستعمل عادةً بلا جمع: die Ehrlichkeit.",
    ar=["الصدق (الأمانة!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["ehrlich"],
    kollocation=("die Ehrlichkeit schätzen", "يقدّر الصدق", "schätzen"),
    sample=("Die Ehrlichkeit ist wichtig.", "الصدق مهم."),
    gap=("Die ___ ist wichtig. (الصدق!)", "Ehrlichkeit"),
    hunt=("~~der Ehrlichkeit ist wichtig~~", "Die Ehrlichkeit ist wichtig"),
    hunt_why="الألمانية: die Ehrlichkeit (die! -keit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "ungerecht": dict(day=1, de="ungerecht", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (ungerecht) — بلا جمع.",
    ar=["ظالم (غير عادل!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["gerecht"],
    sample=("Das ist ungerecht.", "هذا ظالم."),
    gap=("Das ist ___. (ظالم!)", "ungerecht"),
    hunt=("~~Das ist ungerechtes~~", "Das ist ungerecht"),
    hunt_why="الصفة ungerecht تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "betrug": dict(day=1, de="der Betrug", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Betrug.",
    ar=["الاحتيال (الخداع!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["betruegen"],
    kollocation=("der Betrug ist strafbar", "الاحتيال مُجرَّم", "sein"),
    sample=("Der Betrug ist schlecht.", "الاحتيال سيّئ."),
    gap=("Der ___ ist schlecht. (الاحتيال!)", "Betrug"),
    hunt=("~~das Betrug ist schlecht~~", "Der Betrug ist schlecht"),
    hunt_why="الألمانية: der Betrug (der!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 2: Gemeinschaft und soziales Leben (+15) ═══
  "gemeinschaftlich": dict(day=2, de="gemeinschaftlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (gemeinschaftlich) — بلا جمع.",
    ar=["مجتمعي (مشترك!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["gemeinschaft"],
    sample=("Das ist gemeinschaftlich wichtig.", "هذا مهم مجتمعياً."),
    gap=("Das ist ___ wichtig. (مجتمعياً!)", "gemeinschaftlich"),
    hunt=("~~Das ist gemeinschaftliches wichtig~~", "Das ist gemeinschaftlich wichtig"),
    hunt_why="الصفة gemeinschaftlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "gemeinwohl": dict(day=2, de="das Gemeinwohl", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Gemeinwohl.",
    ar=["الصالح العام"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wohl"],
    kollocation=("das Gemeinwohl im Blick haben", "يهتم بالصالح العام", "haben"),
    sample=("Das Gemeinwohl ist wichtig.", "الصالح العام مهم."),
    gap=("Das ___ ist wichtig. (الصالح العام!)", "Gemeinwohl"),
    hunt=("~~der Gemeinwohl ist wichtig~~", "Das Gemeinwohl ist wichtig"),
    hunt_why="الألمانية: das Gemeinwohl (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gemeinde": dict(day=2, de="die Gemeinde", article="die", gender="die", plural="die Gemeinden",
    pluralRuleNote="مؤنثة (die!) وجمعها die Gemeinden (علامة -n!).",
    ar=["البلدية (المجتمع المحلي!)"], wordClass="noun", phoneticRisks=["g-velar"], grammarRisks=["needs-ein"], wordFamily=["gemein"],
    kollocation=("die Gemeinde verwaltet", "تدير البلدية", "verwalten"),
    sample=("Die Gemeinde ist wichtig.", "البلدية مهمة."),
    gap=("Die ___ ist wichtig. (البلدية!)", "Gemeinde"),
    hunt=("~~der Gemeinde ist wichtig~~", "Die Gemeinde ist wichtig"),
    hunt_why="الألمانية: die Gemeinde (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "stadtteil": dict(day=2, de="der Stadtteil", article="der", gender="der", plural="die Stadtteile",
    pluralRuleNote="مذكّر (der!) وجمعه die Stadtteile (علامة -e!).",
    ar=["الحيّ (منطقة المدينة!)"], wordClass="noun", phoneticRisks=["st-sh"], grammarRisks=["needs-ein"], wordFamily=["stadt"],
    kollocation=("der Stadtteil lebt", "الحيّ نابض", "leben"),
    sample=("Der Stadtteil ist ruhig.", "الحيّ هادئ."),
    gap=("Der ___ ist ruhig. (الحيّ!)", "Stadtteil"),
    hunt=("~~der Stadtteil ist ruhig~~", "Der Stadtteil ist ruhig"),
    hunt_why="الألمانية: der Stadtteil (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "zusammenleben": dict(day=2, de="das Zusammenleben", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Zusammenleben.",
    ar=["العيش معاً (الحياة المشتركة!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["leben"],
    kollocation=("das Zusammenleben gestalten", "يصمّم الحياة المشتركة", "gestalten"),
    sample=("Das Zusammenleben ist gut.", "العيش معاً جيد."),
    gap=("Das ___ ist gut. (العيش معاً!)", "Zusammenleben"),
    hunt=("~~der Zusammenleben ist gut~~", "Das Zusammenleben ist gut"),
    hunt_why="الألمانية: das Zusammenleben (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "jugendlich": dict(day=2, de="jugendlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (jugendlich) — بلا جمع.",
    ar=["شبابي (يافع!)"], wordClass="adjective", phoneticRisks=["g-velar"], grammarRisks=[], wordFamily=["jugend"],
    sample=("Der Mensch ist jugendlich.", "الإنسان يافع."),
    gap=("Der Mensch ist ___. (يافع!)", "jugendlich"),
    hunt=("~~Der Mensch ist jugendliches~~", "Der Mensch ist jugendlich"),
    hunt_why="الصفة jugendlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "kindheit": dict(day=2, de="die Kindheit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Kindheit.",
    ar=["الطفولة"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["kind"],
    kollocation=("die Kindheit erleben", "يعيش الطفولة", "erleben"),
    sample=("Die Kindheit ist wichtig.", "الطفولة مهمة."),
    gap=("Die ___ ist wichtig. (الطفولة!)", "Kindheit"),
    hunt=("~~der Kindheit ist wichtig~~", "Die Kindheit ist wichtig"),
    hunt_why="الألمانية: die Kindheit (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "barrierefrei": dict(day=2, de="barrierefrei", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (barrierefrei) — بلا جمع.",
    ar=["خالٍ من العوائق (متاح للجميع!)"], wordClass="adjective", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["frei"],
    sample=("Das Haus ist barrierefrei.", "البيت خالٍ من العوائق."),
    gap=("Das Haus ist ___. (خالٍ من العوائق!)", "barrierefrei"),
    hunt=("~~Das Haus ist barrierefreies~~", "Das Haus ist barrierefrei"),
    hunt_why="الصفة barrierefrei تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "inklusion": dict(day=2, de="die Inklusion", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Inklusion.",
    ar=["الإدماج (الشمول!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["inklusiv"],
    kollocation=("die Inklusion leben", "يعيش الإدماج", "leben"),
    sample=("Die Inklusion ist wichtig.", "الإدماج مهم."),
    gap=("Die ___ ist wichtig. (الإدماج!)", "Inklusion"),
    hunt=("~~der Inklusion ist wichtig~~", "Die Inklusion ist wichtig"),
    hunt_why="الألمانية: die Inklusion (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "benachteiligt": dict(day=2, de="benachteiligt", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (benachteiligt) — بلا جمع.",
    ar=["مُتضرّر (مهمّش!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["benachteiligen"],
    sample=("Die Gruppe ist benachteiligt.", "المجموعة مهمّشة."),
    gap=("Die Gruppe ist ___. (مهمّشة!)", "benachteiligt"),
    hunt=("~~Die Gruppe ist benachteiligtes~~", "Die Gruppe ist benachteiligt"),
    hunt_why="الصفة benachteiligt تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "chancengleichheit": dict(day=2, de="die Chancengleichheit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -heit!) ويُستعمل عادةً بلا جمع: die Chancengleichheit.",
    ar=["تكافؤ الفرص"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["chance"],
    kollocation=("die Chancengleichheit sichern", "يضمن تكافؤ الفرص", "sichern"),
    sample=("Die Chancengleichheit ist wichtig.", "تكافؤ الفرص مهم."),
    gap=("Die ___ ist wichtig. (تكافؤ الفرص!)", "Chancengleichheit"),
    hunt=("~~der Chancengleichheit ist wichtig~~", "Die Chancengleichheit ist wichtig"),
    hunt_why="الألمانية: die Chancengleichheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "teilhabe": dict(day=2, de="die Teilhabe", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Teilhabe.",
    ar=["المشاركة (الانخراط!)"], wordClass="noun", phoneticRisks=["t-d"], grammarRisks=["needs-ein"], wordFamily=["teil"],
    kollocation=("die Teilhabe ermöglichen", "يمكّن المشاركة", "ermöglichen"),
    sample=("Die Teilhabe ist wichtig.", "المشاركة مهمة."),
    gap=("Die ___ ist wichtig. (المشاركة!)", "Teilhabe"),
    hunt=("~~der Teilhabe ist wichtig~~", "Die Teilhabe ist wichtig"),
    hunt_why="الألمانية: die Teilhabe (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "mitbestimmung": dict(day=2, de="die Mitbestimmung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Mitbestimmung.",
    ar=["المشاركة في القرار"], wordClass="noun", phoneticRisks=["ng-velar"], grammarRisks=["needs-ein"], wordFamily=["bestimmen"],
    kollocation=("die Mitbestimmung haben", "يملك مشاركة القرار", "haben"),
    sample=("Die Mitbestimmung ist wichtig.", "المشاركة في القرار مهمة."),
    gap=("Die ___ ist wichtig. (المشاركة في القرار!)", "Mitbestimmung"),
    hunt=("~~der Mitbestimmung ist wichtig~~", "Die Mitbestimmung ist wichtig"),
    hunt_why="الألمانية: die Mitbestimmung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "verlaesslich": dict(day=2, de="verlässlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (verlässlich) — بلا جمع.",
    ar=["موثوق (يمكن الاعتماد عليه!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["verlassen"],
    sample=("Der Mensch ist verlässlich.", "الإنسان موثوق."),
    gap=("Der Mensch ist ___. (موثوق!)", "verlässlich"),
    hunt=("~~Der Mensch ist verlässliches~~", "Der Mensch ist verlässlich"),
    hunt_why="الصفة verlässlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "solidarisch": dict(day=2, de="solidarisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (solidarisch) — بلا جمع.",
    ar=["متضامن"], wordClass="adjective", phoneticRisks=["s-z"], grammarRisks=[], wordFamily=["solidaritaet"],
    sample=("Die Menschen sind solidarisch.", "الناس متضامنون."),
    gap=("Die Menschen sind ___. (متضامنون!)", "solidarisch"),
    hunt=("~~Die Menschen sind solidarisches~~", "Die Menschen sind solidarisch"),
    hunt_why="الصفة solidarisch تبقى كما هي بعد sind! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 3: Staat, Recht und Demokratie (+15) ═══
  "demokratie": dict(day=3, de="die Demokratie", article="die", gender="die", plural="die Demokratien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Demokratien (علامة -n!).",
    ar=["الديمقراطية (حكم الشعب!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["demokratisch"],
    kollocation=("die Demokratie schützen", "يحمي الديمقراطية", "schützen"),
    sample=("Die Demokratie ist wichtig.", "الديمقراطية مهمة."),
    gap=("Die ___ ist wichtig. (الديمقراطية!)", "Demokratie"),
    hunt=("~~der Demokratie ist wichtig~~", "Die Demokratie ist wichtig"),
    hunt_why="الألمانية: die Demokratie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wahlrecht": dict(day=3, de="das Wahlrecht", article="das", gender="das", plural="die Wahlrechte",
    pluralRuleNote="محايد (das!) وجمعه die Wahlrechte (علامة -e!).",
    ar=["حقّ الاقتراع"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wahlen"],
    kollocation=("das Wahlrecht haben", "يملك حقّ الاقتراع", "haben"),
    sample=("Das Wahlrecht ist wichtig.", "حقّ الاقتراع مهم."),
    gap=("Das ___ ist wichtig. (حقّ الاقتراع!)", "Wahlrecht"),
    hunt=("~~der Wahlrecht ist wichtig~~", "Das Wahlrecht ist wichtig"),
    hunt_why="الألمانية: das Wahlrecht (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "rechtsstaat": dict(day=3, de="der Rechtsstaat", article="der", gender="der", plural="die Rechtsstaaten",
    pluralRuleNote="مذكّر (der!) وجمعه die Rechtsstaaten (علامة -en!).",
    ar=["دولة القانون"], wordClass="noun", phoneticRisks=["st-sh", "z"], grammarRisks=["needs-ein"], wordFamily=["recht"],
    kollocation=("der Rechtsstaat gilt", "دولة القانون سارية", "gelten"),
    sample=("Der Rechtsstaat ist wichtig.", "دولة القانون مهمة."),
    gap=("Der ___ ist wichtig. (دولة القانون!)", "Rechtsstaat"),
    hunt=("~~der Rechtsstaat ist wichtig~~", "Der Rechtsstaat ist wichtig"),
    hunt_why="الألمانية: der Rechtsstaat (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "rechtsstaatlich": dict(day=3, de="rechtsstaatlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (rechtsstaatlich) — بلا جمع.",
    ar=["قانوني (متعلق بدولة القانون!)"], wordClass="adjective", phoneticRisks=["st-sh"], grammarRisks=[], wordFamily=["rechtsstaat"],
    sample=("Das ist rechtsstaatlich gut.", "هذا قانونياً جيد."),
    gap=("Das ist ___ gut. (قانونياً!)", "rechtsstaatlich"),
    hunt=("~~Das ist rechtsstaatliches gut~~", "Das ist rechtsstaatlich gut"),
    hunt_why="الصفة rechtsstaatlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "buergerlich": dict(day=3, de="bürgerlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (bürgerlich) — بلا جمع.",
    ar=["مدني (المواطنين!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["buerger"],
    sample=("Das ist bürgerlich wichtig.", "هذا مدني مهم."),
    gap=("Das ist ___ wichtig. (مدنياً!)", "bürgerlich"),
    hunt=("~~Das ist bürgerliches wichtig~~", "Das ist bürgerlich wichtig"),
    hunt_why="الصفة bürgerlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "gemeinnuetzig": dict(day=3, de="gemeinnützig", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (gemeinnützig) — بلا جمع.",
    ar=["خيري (لصالح العام!)"], wordClass="adjective", phoneticRisks=["ch-ich-laut"], grammarRisks=[], wordFamily=["nutzen"],
    sample=("Die Arbeit ist gemeinnützig.", "العمل خيري."),
    gap=("Die Arbeit ist ___. (خيري!)", "gemeinnützig"),
    hunt=("~~Die Arbeit ist gemeinnütziges~~", "Die Arbeit ist gemeinnützig"),
    hunt_why="الصفة gemeinnützig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "verfassung": dict(day=3, de="die Verfassung", article="die", gender="die", plural="die Verfassungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Verfassungen (علامة -n!).",
    ar=["الدستور"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["verfassen"],
    kollocation=("die Verfassung achten", "يحترم الدستور", "achten"),
    sample=("Die Verfassung ist wichtig.", "الدستور مهم."),
    gap=("Die ___ ist wichtig. (الدستور!)", "Verfassung"),
    hunt=("~~der Verfassung ist wichtig~~", "Die Verfassung ist wichtig"),
    hunt_why="الألمانية: die Verfassung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "grundgesetz": dict(day=3, de="das Grundgesetz", article="das", gender="das", plural="die Grundgesetze",
    pluralRuleNote="محايد (das!) وجمعه die Grundgesetze (علامة -e!).",
    ar=["القانون الأساسي"], wordClass="noun", phoneticRisks=["st-sh"], grammarRisks=["needs-ein"], wordFamily=["gesetz"],
    kollocation=("das Grundgesetz lesen", "يقرأ القانون الأساسي", "lesen"),
    sample=("Das Grundgesetz ist wichtig.", "القانون الأساسي مهم."),
    gap=("Das ___ ist wichtig. (القانون الأساسي!)", "Grundgesetz"),
    hunt=("~~der Grundgesetz ist wichtig~~", "Das Grundgesetz ist wichtig"),
    hunt_why="الألمانية: das Grundgesetz (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "menschenrecht": dict(day=3, de="das Menschenrecht", article="das", gender="das", plural="die Menschenrechte",
    pluralRuleNote="محايد (das!) وجمعه die Menschenrechte (علامة -e!).",
    ar=["حقوق الإنسان"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["mensch"],
    kollocation=("die Menschenrechte verteidigen", "يدافع عن حقوق الإنسان", "verteidigen"),
    sample=("Das Menschenrecht ist wichtig.", "حقوق الإنسان مهمة."),
    gap=("Das ___ ist wichtig. (حقوق الإنسان!)", "Menschenrecht"),
    hunt=("~~der Menschenrecht ist wichtig~~", "Das Menschenrecht ist wichtig"),
    hunt_why="الألمانية: das Menschenrecht (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "partei": dict(day=3, de="die Partei", article="die", gender="die", plural="die Parteien",
    pluralRuleNote="مؤنثة (die!) وجمعها die Parteien (علامة -n!).",
    ar=["الحزب"], wordClass="noun", phoneticRisks=["t-d"], grammarRisks=["needs-ein"], wordFamily=["parteiisch"],
    kollocation=("die Partei gründen", "يؤسّس الحزب", "gründen"),
    sample=("Die Partei ist wichtig.", "الحزب مهم."),
    gap=("Die ___ ist wichtig. (الحزب!)", "Partei"),
    hunt=("~~der Partei ist wichtig~~", "Die Partei ist wichtig"),
    hunt_why="الألمانية: die Partei (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "parlament": dict(day=3, de="das Parlament", article="das", gender="das", plural="die Parlamente",
    pluralRuleNote="محايد (das!) وجمعه die Parlamente (علامة -e!).",
    ar=["البرلمان"], wordClass="noun", phoneticRisks=["t-d"], grammarRisks=["needs-ein"], wordFamily=["parlamentarisch"],
    kollocation=("das Parlament tagt", "البرلمان يجتمع", "tagen"),
    sample=("Das Parlament ist wichtig.", "البرلمان مهم."),
    gap=("Das ___ ist wichtig. (البرلمان!)", "Parlament"),
    hunt=("~~der Parlament ist wichtig~~", "Das Parlament ist wichtig"),
    hunt_why="الألمانية: das Parlament (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "buendnis": dict(day=3, de="das Bündnis", article="das", gender="das", plural="die Bündnisse",
    pluralRuleNote="محايد (das!) وجمعه die Bündnisse (علامة -e!).",
    ar=["التحالف (العهد!)"], wordClass="noun", phoneticRisks=["umlaut-u"], grammarRisks=["needs-ein"], wordFamily=["binden"],
    kollocation=("das Bündnis schließen", "يبرم التحالف", "schließen"),
    sample=("Das Bündnis ist wichtig.", "التحالف مهم."),
    gap=("Das ___ ist wichtig. (التحالف!)", "Bündnis"),
    hunt=("~~der Bündnis ist wichtig~~", "Das Bündnis ist wichtig"),
    hunt_why="الألمانية: das Bündnis (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "allianz": dict(day=3, de="die Allianz", article="die", gender="die", plural="die Allianzen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Allianzen (علامة -n!).",
    ar=["التحالف (الإتفاق!)"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["alliiert"],
    kollocation=("die Allianz bilden", "يشكّل التحالف", "bilden"),
    sample=("Die Allianz ist wichtig.", "التحالف مهم."),
    gap=("Die ___ ist wichtig. (التحالف!)", "Allianz"),
    hunt=("~~der Allianz ist wichtig~~", "Die Allianz ist wichtig"),
    hunt_why="الألمانية: die Allianz (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "kooperation": dict(day=3, de="die Kooperation", article="die", gender="die", plural="die Kooperationen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Kooperationen (علامة -n!).",
    ar=["التعاون"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["kooperieren"],
    kollocation=("die Kooperation suchen", "يبحث عن التعاون", "suchen"),
    sample=("Die Kooperation ist wichtig.", "التعاون مهم."),
    gap=("Die ___ ist wichtig. (التعاون!)", "Kooperation"),
    hunt=("~~der Kooperation ist wichtig~~", "Die Kooperation ist wichtig"),
    hunt_why="الألمانية: die Kooperation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "netzwerk": dict(day=3, de="das Netzwerk", article="das", gender="das", plural="die Netzwerke",
    pluralRuleNote="محايد (das!) وجمعه die Netzwerke (علامة -e!).",
    ar=["الشبكة (العلاقة!)"], wordClass="noun", phoneticRisks=["st-sh"], grammarRisks=["needs-ein"], wordFamily=["netz"],
    kollocation=("das Netzwerk aufbauen", "يبني الشبكة", "aufbauen"),
    sample=("Das Netzwerk ist wichtig.", "الشبكة مهمة."),
    gap=("Das ___ ist wichtig. (الشبكة!)", "Netzwerk"),
    hunt=("~~der Netzwerk ist wichtig~~", "Das Netzwerk ist wichtig"),
    hunt_why="الألمانية: das Netzwerk (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 4: Wandel und Globalisierung (+15) ═══
  "globalisierung": dict(day=4, de="die Globalisierung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Globalisierung.",
    ar=["العولمة"], wordClass="noun", phoneticRisks=["g-velar"], grammarRisks=["needs-ein"], wordFamily=["global"],
    kollocation=("die Globalisierung prägen", "تشكّل العولمة", "prägen"),
    sample=("Die Globalisierung ist schnell.", "العولمة سريعة."),
    gap=("Die ___ ist schnell. (العولمة!)", "Globalisierung"),
    hunt=("~~der Globalisierung ist schnell~~", "Die Globalisierung ist schnell"),
    hunt_why="الألمانية: die Globalisierung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "wandel": dict(day=4, de="der Wandel", article="der", gender="der", plural="-",
    pluralRuleNote="مذكّر (der!) ويُستعمل عادةً بلا جمع: der Wandel.",
    ar=["التغيّر (التحوّل!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["wandeln"],
    kollocation=("der Wandel geschieht", "التغيّر يحدث", "geschehen"),
    sample=("Der Wandel ist groß.", "التغيّر كبير."),
    gap=("Der ___ ist groß. (التغيّر!)", "Wandel"),
    hunt=("~~der Wandel ist groß~~", "Der Wandel ist groß"),
    hunt_why="الألمانية: der Wandel (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "umbruch": dict(day=4, de="der Umbruch", article="der", gender="der", plural="die Umbrüche",
    pluralRuleNote="مذكّر (der!) وجمعه die Umbrüche (umlaut + علامة -e!).",
    ar=["الانقلاب (التغيّر الجذري!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["brechen"],
    kollocation=("der Umbruch kommt", "التغيّر الجذري يأتي", "kommen"),
    sample=("Der Umbruch ist groß.", "التغيّر الجذري كبير."),
    gap=("Der ___ ist groß. (التغيّر الجذري!)", "Umbruch"),
    hunt=("~~der Umbruch ist groß~~", "Der Umbruch ist groß"),
    hunt_why="الألمانية: der Umbruch (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "urbanisierung": dict(day=4, de="die Urbanisierung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Urbanisierung.",
    ar=["التحضر (التوسّع العمراني!)"], wordClass="noun", phoneticRisks=["r-uvular"], grammarRisks=["needs-ein"], wordFamily=["urban"],
    kollocation=("die Urbanisierung wächst", "التحضر ينمو", "wachsen"),
    sample=("Die Urbanisierung ist schnell.", "التحضر سريع."),
    gap=("Die ___ ist schnell. (التحضر!)", "Urbanisierung"),
    hunt=("~~der Urbanisierung ist schnell~~", "Die Urbanisierung ist schnell"),
    hunt_why="الألمانية: die Urbanisierung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "laendlich": dict(day=4, de="ländlich", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (ländlich) — بلا جمع.",
    ar=["ريفي (قروي!)"], wordClass="adjective", phoneticRisks=["umlaut-a"], grammarRisks=[], wordFamily=["land"],
    sample=("Das Leben ist ländlich.", "الحياة ريفية."),
    gap=("Das Leben ist ___. (ريفية!)", "ländlich"),
    hunt=("~~Das Leben ist ländliches~~", "Das Leben ist ländlich"),
    hunt_why="الصفة ländlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "staedtisch": dict(day=4, de="städtisch", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (städtisch) — بلا جمع.",
    ar=["حضري (مديني!)"], wordClass="adjective", phoneticRisks=["st-sh"], grammarRisks=[], wordFamily=["stadt"],
    sample=("Das Leben ist städtisch.", "الحياة حضرية."),
    gap=("Das Leben ist ___. (حضرية!)", "städtisch"),
    hunt=("~~Das Leben ist städtisches~~", "Das Leben ist städtisch"),
    hunt_why="الصفة städtisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "global": dict(day=4, de="global", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (global) — بلا جمع.",
    ar=["عالمي (شامل!)"], wordClass="adjective", phoneticRisks=["g-velar"], grammarRisks=[], wordFamily=["globalisierung"],
    sample=("Das Problem ist global.", "المشكلة عالمية."),
    gap=("Das Problem ist ___. (عالمية!)", "global"),
    hunt=("~~Das Problem ist globales~~", "Das Problem ist global"),
    hunt_why="الصفة global تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "regional": dict(day=4, de="regional", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (regional) — بلا جمع.",
    ar=["إقليمي (محلي!)"], wordClass="adjective", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["region"],
    sample=("Das Essen ist regional.", "الطعام إقليمي."),
    gap=("Das Essen ist ___. (إقليمي!)", "regional"),
    hunt=("~~Das Essen ist regionales~~", "Das Essen ist regional"),
    hunt_why="الصفة regional تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "kommunal": dict(day=4, de="kommunal", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (kommunal) — بلا جمع.",
    ar=["بلدي (محلي!)"], wordClass="adjective", phoneticRisks=["m-b"], grammarRisks=[], wordFamily=["gemeinde"],
    sample=("Die Arbeit ist kommunal.", "العمل بلدي."),
    gap=("Die Arbeit ist ___. (بلدي!)", "kommunal"),
    hunt=("~~Die Arbeit ist kommunales~~", "Die Arbeit ist kommunal"),
    hunt_why="الصفة kommunal تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "multikulturell": dict(day=4, de="multikulturell", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (multikulturell) — بلا جمع.",
    ar=["متعدد الثقافات"], wordClass="adjective", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["kultur"],
    sample=("Die Stadt ist multikulturell.", "المدينة متعددة الثقافات."),
    gap=("Die Stadt ist ___. (متعددة الثقافات!)", "multikulturell"),
    hunt=("~~Die Stadt ist multikulturelles~~", "Die Stadt ist multikulturell"),
    hunt_why="الصفة multikulturell تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "interkulturell": dict(day=4, de="interkulturell", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (interkulturell) — بلا جمع.",
    ar=["بين الثقافات (عابر للثقافات!)"], wordClass="adjective", phoneticRisks=["r-uvular"], grammarRisks=[], wordFamily=["kultur"],
    sample=("Das Gespräch ist interkulturell.", "الحوار بين الثقافات."),
    gap=("Das Gespräch ist ___. (بين الثقافات!)", "interkulturell"),
    hunt=("~~Das Gespräch ist interkulturelles~~", "Das Gespräch ist interkulturell"),
    hunt_why="الصفة interkulturell تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  "einwanderung": dict(day=4, de="die Einwanderung", article="die", gender="die", plural="die Einwanderungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Einwanderungen (علامة -n!).",
    ar=["الهجرة (الدخول!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["einwandern"],
    kollocation=("die Einwanderung steuern", "يوجّه الهجرة", "steuern"),
    sample=("Die Einwanderung ist ein Thema.", "الهجرة موضوع."),
    gap=("Die ___ ist ein Thema. (الهجرة!)", "Einwanderung"),
    hunt=("~~der Einwanderung ist ein Thema~~", "Die Einwanderung ist ein Thema"),
    hunt_why="الألمانية: die Einwanderung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "auswanderung": dict(day=4, de="die Auswanderung", article="die", gender="die", plural="die Auswanderungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Auswanderungen (علامة -n!).",
    ar=["الهجرة (الخروج!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["auswandern"],
    kollocation=("die Auswanderung planen", "يخطط للهجرة", "planen"),
    sample=("Die Auswanderung ist schwer.", "الهجرة صعبة."),
    gap=("Die ___ ist schwer. (الهجرة!)", "Auswanderung"),
    hunt=("~~der Auswanderung ist schwer~~", "Die Auswanderung ist schwer"),
    hunt_why="الألمانية: die Auswanderung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "fluechtling": dict(day=4, de="der Flüchtling", article="der", gender="der", plural="die Flüchtlinge",
    pluralRuleNote="مذكّر (der!) وجمعه die Flüchtlinge (علامة -e!).",
    ar=["اللاجئ"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["fluechten"],
    kollocation=("der Flüchtling ankommt", "اللاجئ يصل", "ankommen"),
    sample=("Der Flüchtling braucht Hilfe.", "اللاجئ يحتاج مساعدة."),
    gap=("Der ___ braucht Hilfe. (اللاجئ!)", "Flüchtling"),
    hunt=("~~der Flüchtling braucht Hilfe~~", "Der Flüchtling braucht Hilfe"),
    hunt_why="الألمانية: der Flüchtling (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "einbuergerung": dict(day=4, de="die Einbürgerung", article="die", gender="die", plural="die Einbürgerungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Einbürgerungen (علامة -n!).",
    ar=["التجنيس (منح الجنسية!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["buerger"],
    kollocation=("die Einbürgerung beantragen", "يطلب التجنيس", "beantragen"),
    sample=("Die Einbürgerung ist wichtig.", "التجنيس مهم."),
    gap=("Die ___ ist wichtig. (التجنيس!)", "Einbürgerung"),
    hunt=("~~der Einbürgerung ist wichtig~~", "Die Einbürgerung ist wichtig"),
    hunt_why="الألمانية: die Einbürgerung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 5: Generationen und Familie (+15) ═══
  "partnerschaft": dict(day=5, de="die Partnerschaft", article="die", gender="die", plural="die Partnerschaften",
    pluralRuleNote="مؤنثة (die!) وجمعها die Partnerschaften (علامة -n!).",
    ar=["الشراكة (العلاقة!)"], wordClass="noun", phoneticRisks=["st-sh"], grammarRisks=["needs-ein"], wordFamily=["partner"],
    kollocation=("die Partnerschaft pflegen", "يعتني بالشراكة", "pflegen"),
    sample=("Die Partnerschaft ist wichtig.", "الشراكة مهمة."),
    gap=("Die ___ ist wichtig. (الشراكة!)", "Partnerschaft"),
    hunt=("~~der Partnerschaft ist wichtig~~", "Die Partnerschaft ist wichtig"),
    hunt_why="الألمانية: die Partnerschaft (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "ehe": dict(day=5, de="die Ehe", article="die", gender="die", plural="die Ehen",
    pluralRuleNote="مؤنثة (die!) وجمعها die Ehen (علامة -n!).",
    ar=["الزواج"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["ehemann"],
    kollocation=("die Ehe schließen", "يُبرم الزواج", "schließen"),
    sample=("Die Ehe ist wichtig.", "الزواج مهم."),
    gap=("Die ___ ist wichtig. (الزواج!)", "Ehe"),
    hunt=("~~der Ehe ist wichtig~~", "Die Ehe ist wichtig"),
    hunt_why="الألمانية: die Ehe (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "ehapaar": dict(day=5, de="das Ehepaar", article="das", gender="das", plural="die Ehepaare",
    pluralRuleNote="محايد (das!) وجمعه die Ehepaare (علامة -e!).",
    ar=["الزوجان (الثنائي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"], wordFamily=["ehe"],
    kollocation=("das Ehepaar kommt", "الزوجان يأتيان", "kommen"),
    sample=("Das Ehepaar ist hier.", "الزوجان هنا."),
    gap=("Das ___ ist hier. (الزوجان!)", "Ehepaar"),
    hunt=("~~der Ehepaar ist hier~~", "Das Ehepaar ist hier"),
    hunt_why="الألمانية: das Ehepaar (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "scheidung": dict(day=5, de="die Scheidung", article="die", gender="die", plural="die Scheidungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Scheidungen (علامة -n!).",
    ar=["الطلاق"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["scheiden"],
    kollocation=("die Scheidung beantragen", "يطلب الطلاق", "beantragen"),
    sample=("Die Scheidung ist schwer.", "الطلاق صعب."),
    gap=("Die ___ ist schwer. (الطلاق!)", "Scheidung"),
    hunt=("~~der Scheidung ist schwer~~", "Die Scheidung ist schwer"),
    hunt_why="الألمانية: die Scheidung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "verwandt": dict(day=5, de="verwandt", article=None, gender=None, plural=None,
    pluralRuleNote="صفة (verwandt) — بلا جمع.",
    ar=["قريب (نَسَبي!)"], wordClass="adjective", phoneticRisks=["v-f"], grammarRisks=[], wordFamily=["verwandtschaft"],
    sample=("Die Menschen sind verwandt.", "الناس أقارب."),
    gap=("Die Menschen sind ___. (أقارب!)", "verwandt"),
    hunt=("~~Die Menschen sind verwandtes~~", "Die Menschen sind verwandt"),
    hunt_why="الصفة verwandt تبقى كما هي بعد sind! (خريطة التداخل 10-ي!)"),
  "neffe": dict(day=5, de="der Neffe", article="der", gender="der", plural="die Neffen",
    pluralRuleNote="مذكّر (der!) وجمعه die Neffen (علامة -en! — n-Deklination!).",
    ar=["ابن الأخ"], wordClass="noun", phoneticRisks=["f-f"], grammarRisks=["needs-ein"], wordFamily=["nichte"],
    kollocation=("der Neffe besucht", "الابن الأخ يزور", "besuchen"),
    sample=("Der Neffe ist hier.", "ابن الأخ هنا."),
    gap=("Der ___ ist hier. (ابن الأخ!)", "Neffe"),
    hunt=("~~der Neffe ist hier~~", "Der Neffe ist hier"),
    hunt_why="الألمانية: der Neffe (der! — n-Deklination!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "nichte": dict(day=5, de="die Nichte", article="die", gender="die", plural="die Nichten",
    pluralRuleNote="مؤنثة (die!) وجمعها die Nichten (علامة -n!).",
    ar=["ابنة الأخ"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["neffe"],
    kollocation=("die Nichte kommt", "ابنة الأخ تأتي", "kommen"),
    sample=("Die Nichte ist hier.", "ابنة الأخ هنا."),
    gap=("Die ___ ist hier. (ابنة الأخ!)", "Nichte"),
    hunt=("~~der Nichte ist hier~~", "Die Nichte ist hier"),
    hunt_why="الألمانية: die Nichte (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "familienleben": dict(day=5, de="das Familienleben", article="das", gender="das", plural="-",
    pluralRuleNote="محايد (das!) ويُستعمل عادةً بلا جمع: das Familienleben.",
    ar=["الحياة العائلية"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["familie"],
    kollocation=("das Familienleben genießen", "يستمتع بالحياة العائلية", "genießen"),
    sample=("Das Familienleben ist wichtig.", "الحياة العائلية مهمة."),
    gap=("Das ___ ist wichtig. (الحياة العائلية!)", "Familienleben"),
    hunt=("~~der Familienleben ist wichtig~~", "Das Familienleben ist wichtig"),
    hunt_why="الألمانية: das Familienleben (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "sozialarbeiter": dict(day=5, de="der Sozialarbeiter", article="der", gender="der", plural="die Sozialarbeiter",
    pluralRuleNote="مذكّر (der!) وجمعه die Sozialarbeiter (علامة «-» = مطابق!) — والمؤنث die Sozialarbeiterin.",
    ar=["الأخصائي الاجتماعي"], wordClass="noun", phoneticRisks=["ts"], grammarRisks=["needs-ein"], wordFamily=["sozial"],
    kollocation=("der Sozialarbeiter hilft", "الأخصائي الاجتماعي يساعد", "helfen"),
    sample=("Der Sozialarbeiter hilft.", "الأخصائي الاجتماعي يساعد."),
    gap=("Der ___ hilft. (الأخصائي الاجتماعي!)", "Sozialarbeiter"),
    hunt=("~~der Sozialarbeiter hilft~~", "Der Sozialarbeiter hilft"),
    hunt_why="الألمانية: der Sozialarbeiter (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "sozialarbeit": dict(day=5, de="die Sozialarbeit", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Sozialarbeit.",
    ar=["العمل الاجتماعي"], wordClass="noun", phoneticRisks=["ts"], grammarRisks=["needs-ein"], wordFamily=["sozial"],
    kollocation=("die Sozialarbeit machen", "يقوم بالعمل الاجتماعي", "machen"),
    sample=("Die Sozialarbeit ist wichtig.", "العمل الاجتماعي مهم."),
    gap=("Die ___ ist wichtig. (العمل الاجتماعي!)", "Sozialarbeit"),
    hunt=("~~der Sozialarbeit ist wichtig~~", "Die Sozialarbeit ist wichtig"),
    hunt_why="الألمانية: die Sozialarbeit (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "benachteiligung": dict(day=5, de="die Benachteiligung", article="die", gender="die", plural="die Benachteiligungen",
    pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Benachteiligungen (علامة -n!).",
    ar=["الإقصاء (الحرمان!)"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["benachteiligt"],
    kollocation=("die Benachteiligung abbauen", "يقلّل الإقصاء", "abbauen"),
    sample=("Die Benachteiligung ist schlecht.", "الإقصاء سيّئ."),
    gap=("Die ___ ist schlecht. (الإقصاء!)", "Benachteiligung"),
    hunt=("~~der Benachteiligung ist schlecht~~", "Die Benachteiligung ist schlecht"),
    hunt_why="الألمانية: die Benachteiligung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "ungleichheit": dict(day=5, de="die Ungleichheit", article="die", gender="die", plural="die Ungleichheiten",
    pluralRuleNote="مؤنثة (die! -heit!) وجمعها die Ungleichheiten (علامة -n!).",
    ar=["اللامساواة"], wordClass="noun", phoneticRisks=["ch-ich-laut"], grammarRisks=["needs-ein"], wordFamily=["gleich"],
    kollocation=("die Ungleichheit bekämpfen", "يواجه اللامساواة", "bekämpfen"),
    sample=("Die Ungleichheit ist schlecht.", "اللامساواة سيئة."),
    gap=("Die ___ ist schlecht. (اللامساواة!)", "Ungleichheit"),
    hunt=("~~der Ungleichheit ist schlecht~~", "Die Ungleichheit ist schlecht"),
    hunt_why="الألمانية: die Ungleichheit (die! -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "staatsangehoerigkeit": dict(day=5, de="die Staatsangehörigkeit", article="die", gender="die", plural="die Staatsangehörigkeiten",
    pluralRuleNote="مؤنثة (die! -keit!) وجمعها die Staatsangehörigkeiten (علامة -n!).",
    ar=["الجنسية (الانتماء الوطني!)"], wordClass="noun", phoneticRisks=["ch-ich-laut", "g-velar"], grammarRisks=["needs-ein"], wordFamily=["staat"],
    kollocation=("die Staatsangehörigkeit haben", "يمتلك الجنسية", "haben"),
    sample=("Die Staatsangehörigkeit ist wichtig.", "الجنسية مهمة."),
    gap=("Die ___ ist wichtig. (الجنسية!)", "Staatsangehörigkeit"),
    hunt=("~~der Staatsangehörigkeit ist wichtig~~", "Die Staatsangehörigkeit ist wichtig"),
    hunt_why="الألمانية: die Staatsangehörigkeit (die! -keit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "einwanderer": dict(day=5, de="der Einwanderer", article="der", gender="der", plural="die Einwanderer",
    pluralRuleNote="مذكّر (der!) وجمعه die Einwanderer (علامة «-» = مطابق!) — والمؤنث die Einwanderin.",
    ar=["المهاجر (القادم!)"], wordClass="noun", phoneticRisks=["v-f"], grammarRisks=["needs-ein"], wordFamily=["einwanderung"],
    kollocation=("der Einwanderer ankommt", "المهاجر يصل", "ankommen"),
    sample=("Der Einwanderer ist hier.", "المهاجر هنا."),
    gap=("Der ___ ist hier. (المهاجر!)", "Einwanderer"),
    hunt=("~~der Einwanderer ist hier~~", "Der Einwanderer ist hier"),
    hunt_why="الألمانية: der Einwanderer (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  "stammbaum": dict(day=5, de="der Stammbaum", article="der", gender="der", plural="die Stammbäume",
    pluralRuleNote="مذكّر (der!) وجمعه die Stammbäume (umlaut + علامة -e!).",
    ar=["شجرة العائلة"], wordClass="noun", phoneticRisks=["st-sh"], grammarRisks=["needs-ein"], wordFamily=["stamm"],
    kollocation=("der Stammbaum zeigt", "شجرة العائلة تُظهر", "zeigen"),
    sample=("Der Stammbaum ist groß.", "شجرة العائلة كبيرة."),
    gap=("Der ___ ist groß. (شجرة العائلة!)", "Stammbaum"),
    hunt=("~~der Stammbaum ist groß~~", "Der Stammbaum ist groß"),
    hunt_why="الألمانية: der Stammbaum (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  # ═══ اليوم 6: Solidarität und Gleichstellung (+3) ═══
  "solidaritaet": dict(day=6, de="die Solidarität", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Solidarität.",
    ar=["التضامن"], wordClass="noun", phoneticRisks=["z"], grammarRisks=["needs-ein"], wordFamily=["solidarisch"],
    kollocation=("die Solidarität zeigen", "يُظهر التضامن", "zeigen"),
    sample=("Die Solidarität ist wichtig.", "التضامن مهم."),
    gap=("Die ___ ist wichtig. (التضامن!)", "Solidarität"),
    hunt=("~~der Solidarität ist wichtig~~", "Die Solidarität ist wichtig"),
    hunt_why="الألمانية: die Solidarität (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "emanzipation": dict(day=6, de="die Emanzipation", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die!) ويُستعمل عادةً بلا جمع: die Emanzipation.",
    ar=["التحرّر (المساواة!)"], wordClass="noun", phoneticRisks=["ts"], grammarRisks=["needs-ein"], wordFamily=["emanzipieren"],
    kollocation=("die Emanzipation fördern", "يشجّع التحرّر", "fördern"),
    sample=("Die Emanzipation ist wichtig.", "التحرّر مهم."),
    gap=("Die ___ ist wichtig. (التحرّر!)", "Emanzipation"),
    hunt=("~~der Emanzipation ist wichtig~~", "Die Emanzipation ist wichtig"),
    hunt_why="الألمانية: die Emanzipation (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  "gleichstellung": dict(day=6, de="die Gleichstellung", article="die", gender="die", plural="-",
    pluralRuleNote="مؤنثة (die! -ung!) ويُستعمل عادةً بلا جمع: die Gleichstellung.",
    ar=["المساواة"], wordClass="noun", phoneticRisks=["st-sh"], grammarRisks=["needs-ein"], wordFamily=["gleich"],
    kollocation=("die Gleichstellung erreichen", "يحقق المساواة", "erreichen"),
    sample=("Die Gleichstellung ist wichtig.", "المساواة مهمة."),
    gap=("Die ___ ist wichtig. (المساواة!)", "Gleichstellung"),
    hunt=("~~der Gleichstellung ist wichtig~~", "Die Gleichstellung ist wichtig"),
    hunt_why="الألمانية: die Gleichstellung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
}


SPEAK_MODEL = {
    1: ["Heute haben wir viele neue Wörter zur Gesellschaft: Akzeptanz, Ausgrenzung und Vorurteile.",
        "Die Akzeptanz ist wichtig. Die Ausgrenzung ist schlecht. Wir mögen keine Vorurteile."],
    2: ["Heute haben wir viele neue Wörter zum Zusammenleben: Gemeinschaft, Gemeinde und Nachbarschaft.",
        "Die Gemeinschaft ist wichtig. Das Zusammenleben ist gut. Die Gemeinde hilft den Menschen."],
    3: ["Heute haben wir viele neue Wörter zu Staat und Recht: Demokratie, Wahlrecht und Verfassung.",
        "Die Demokratie ist wichtig. Das Wahlrecht ist gut. Die Verfassung schützt die Menschen."],
    4: ["Heute haben wir viele neue Wörter zum Wandel: Globalisierung, Wandel und Einwanderung.",
        "Die Globalisierung ist schnell. Der Wandel ist groß. Die Einwanderung ist ein Thema."],
    5: ["Heute haben wir viele neue Wörter zu Familie und Generationen: Ehe, Partnerschaft und Familie.",
        "Die Ehe ist wichtig. Die Partnerschaft ist gut. Die Familie bleibt zusammen."],
    6: ["Heute haben wir drei neue Wörter: Solidarität, Emanzipation und Gleichstellung.",
        "Die Solidarität ist wichtig. Die Emanzipation ist gut. Die Gleichstellung ist fair."],
}

CRITERIA_FIX = {
    f"b2-u1-d{d}": [("كلمات اليوم الثلاث كلها", "كلمات اليوم الثمانية عشرة كلها")] for d in range(1, 6)
}
CRITERIA_FIX["b2-u1-d6"] = [("كلمات اليوم الثلاث كلها", "كلمات اليوم الست كلها")]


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
        day = f"b2-u1-d{w['day']}"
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
        doc["unit"] = 1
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
        lid = f"b2-u1-d{day}"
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
                "textDe": text, "priority": "P2", "lessonRefs": [f"b2-u1-d{w['day']}"], **m,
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
