# -*- coding: utf-8 -*-
"""D597 · بناء b2-u8 «النقل والعالم» (الدستور §3-ج: u8 — الإحصاء والتنبؤ ودقّة الصياغة!) — 6 دروس × 3 كلمات.
أول وحدات B2 المتبقية u8–u12 (D584: أكبر نقص −992!) — موضوع u8 «التنقل والعالم» · Can-do: يعرض تقريراً رقمياً ويقارن سيناريوهات.
يكتب: كلمات + حوارات (audio-scripts) + دروس + قصة + خطة الترقية + usedInLessons.
الصوت: كلمات (build_audio — الجديد فقط «القديم لم يُمس» D251/D578!) ثم node_modules/.bin/tsx tools/dialogue-splitter.ts --all (تدريجي!).
درس N-384/N-385/N-386: لا sed أعمى · تصادم case-insensitive · phoneticRisks فارغة ثم auditRisks({apply:true}) · أفعال المفردات = مدروسة (front!) · validate e-audio-duration بعد التوليد!"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"
LESSONS = ROOT / "content/lessons/b2"
SCRIPTS = ROOT / "content/audio-scripts"
UPGRADES = ROOT / "content/upgrades/b2-lesson-upgrade.json"
STORY = ROOT / "content/story/b2.json"

# ── الكلمات الثمانية عشر (3/يوم) — التنقل والعالم (الدستور §3-ج: u8!) ─────────
WORDS = {
    "einwohnerzahl": dict(de="die Einwohnerzahl", article="die", gender="die", plural="die Einwohnerzahlen",
        pluralRuleNote="مركّبة مؤنثة (die! Einwohner+Zahl على -e) جمعها die Einwohnerzahlen.",
        ar=["عدد السكان"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["einwohner", "zahl"], kollocation=("die Einwohnerzahl zeigen", "يُظهر عدد السكان", "zeigen"),
        sample=("Die Einwohnerzahl ist groß.", "عدد السكان كبير.")),
    "kontinent": dict(de="der Kontinent", article="der", gender="der", plural="die Kontinente",
        pluralRuleNote="اسم مذكّر (der! Kontinent) جمعه die Kontinente.",
        ar=["القارة"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["kontinental"], kollocation=("ein Kontinent sein", "يكون قارة", "sein"),
        sample=("Der Kontinent ist weit.", "القارة واسعة.")),
    "erdkugel": dict(de="die Erdkugel", article="die", gender="die", plural="die Erdkugeln",
        pluralRuleNote="مركّبة مؤنثة (die! Erd+Kugel على -e) جمعها die Erdkugeln.",
        ar=["الكرة الأرضية"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["erde", "kugel"], kollocation=("die Erdkugel zeigen", "يُظهر الكرة الأرضية", "zeigen"),
        sample=("Die Erdkugel ist rund.", "الكرة الأرضية مستديرة.")),
    "weltkarte": dict(de="die Weltkarte", article="die", gender="die", plural="die Weltkarten",
        pluralRuleNote="مركّبة مؤنثة (die! Welt+Karte على -e) جمعها die Weltkarten.",
        ar=["خريطة العالم"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["welt", "karte"], kollocation=("die Weltkarte lesen", "يقرأ خريطة العالم", "lesen"),
        sample=("Die Weltkarte ist klar.", "خريطة العالم واضحة.")),
    "route": dict(de="die Route", article="die", gender="die", plural="die Routen",
        pluralRuleNote="اسم مؤنث على -e (die!) جمعه -n: die Routen — قرض فرنسي.",
        ar=["المسار (الطريق)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("die Route finden", "يجد المسار", "finden"),
        sample=("Die Route ist lang.", "المسار طويل.")),
    "himmelsrichtung": dict(de="die Himmelsrichtung", article="die", gender="die", plural="die Himmelsrichtungen",
        pluralRuleNote="مركّبة مؤنثة (die! Himmels+Richtung على -ung!) جمعها die Himmelsrichtungen.",
        ar=["الجهة (شمال/جنوب/شرق/غرب)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["himmel", "richtung"], kollocation=("die Himmelsrichtung kennen", "يعرف الجهة", "kennen"),
        sample=("Die Himmelsrichtung ist wichtig.", "الجهة مهمة.")),
    "umstieg": dict(de="der Umstieg", article="der", gender="der", plural="die Umstiege",
        pluralRuleNote="مركّب مذكّر (der! Um+Stieg) جمعه die Umstiege.",
        ar=["التغيير بين وسائل النقل"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["umsteigen"], kollocation=("einen Umstieg machen", "يغيّر وسيلة النقل", "machen"),
        sample=("Der Umstieg ist kurz.", "التغيير قصير.")),
    "zugverbindung": dict(de="die Zugverbindung", article="die", gender="die", plural="die Zugverbindungen",
        pluralRuleNote="مركّبة مؤنثة (die! Zug+Verbindung على -ung!) جمعها die Zugverbindungen.",
        ar=["خط القطار (الربط)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["zug", "verbindung"], kollocation=("die Zugverbindung haben", "يملك خط قطار", "haben"),
        sample=("Die Zugverbindung ist gut.", "خط القطار جيد.")),
    "zwischenlandung": dict(de="die Zwischenlandung", article="die", gender="die", plural="die Zwischenlandungen",
        pluralRuleNote="مركّبة مؤنثة (die! Zwischen+Landung على -ung!) جمعها die Zwischenlandungen.",
        ar=["الهبوط الوسيط"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["zwischen", "landung"], kollocation=("eine Zwischenlandung machen", "يجري هبوطاً وسيطاً", "machen"),
        sample=("Die Zwischenlandung ist lang.", "الهبوط الوسيط طويل.")),
    "vorhersage": dict(de="die Vorhersage", article="die", gender="die", plural="die Vorhersagen",
        pluralRuleNote="مركّبة مؤنثة (die! Vorhersage على -e) جمعها die Vorhersagen.",
        ar=["التنبؤ"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["vorher", "sagen"], kollocation=("eine Vorhersage machen", "يجري تنبؤاً", "machen"),
        sample=("Die Vorhersage ist klar.", "التنبؤ واضح.")),
    "windstaerke": dict(de="die Windstärke", article="die", gender="die", plural="die Windstärken",
        pluralRuleNote="مركّبة مؤنثة (die! Wind+Stärke على -e) جمعها die Windstärken.",
        ar=["قوّة الرياح"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["wind", "staerke"], kollocation=("die Windstärke haben", "تملك قوّة ريح", "haben"),
        sample=("Die Windstärke ist groß.", "قوّة الرياح كبيرة.")),
    "sichtweite": dict(de="die Sichtweite", article="die", gender="die", plural="die Sichtweiten",
        pluralRuleNote="مركّبة مؤنثة (die! Sicht+Weite على -e) جمعها die Sichtweiten.",
        ar=["مدى الرؤية"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["sicht", "weite"], kollocation=("die Sichtweite haben", "تملك مدى رؤية", "haben"),
        sample=("Die Sichtweite ist gut.", "مدى الرؤية جيد.")),
    "planet": dict(de="der Planet", article="der", gender="der", plural="die Planeten",
        pluralRuleNote="اسم مذكّر (der! Planet) جمعه على -en: die Planeten.",
        ar=["الكوكب"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("ein Planet sein", "يكون كوكباً", "sein"),
        sample=("Der Planet ist weit.", "الكوكب بعيد.")),
    "gletscher": dict(de="der Gletscher", article="der", gender="der", plural="die Gletscher",
        pluralRuleNote="اسم مذكّر (der! Gletscher) جمعه بلا تغيير: die Gletscher.",
        ar=["النهر الجليدي"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("einen Gletscher sehen", "يرى نهراً جليدياً", "sehen"),
        sample=("Der Gletscher ist weiß.", "النهر الجليدي أبيض.")),
    "wueste": dict(de="die Wüste", article="die", gender="die", plural="die Wüsten",
        pluralRuleNote="اسم مؤنث على -e (die!) جمعه -n: die Wüsten.",
        ar=["الصحراء"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("durch die Wüste fahren", "يمرّ عبر الصحراء", "fahren"),
        sample=("Die Wüste ist heiß.", "الصحراء حارّة.")),
    "quote": dict(de="die Quote", article="die", gender="die", plural="die Quoten",
        pluralRuleNote="اسم مؤنث على -e (die!) جمعه -n: die Quoten — قرض لاتيني.",
        ar=["النسبة (المعدل)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("die Quote haben", "تملك نسبة", "haben"),
        sample=("Die Quote ist hoch.", "النسبة مرتفعة.")),
    "schaetzung": dict(de="die Schätzung", article="die", gender="die", plural="die Schätzungen",
        pluralRuleNote="اسم مؤنث على -ung (die! -ung مؤنثة دائماً!) جمعه -en: die Schätzungen.",
        ar=["التقدير (التخمين)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["schaetzen"], kollocation=("eine Schätzung machen", "يجري تقديرًا", "machen"),
        sample=("Die Schätzung ist gut.", "التقدير جيد.")),
    "ausdrucksweise": dict(de="die Ausdrucksweise", article="die", gender="die", plural="die Ausdrucksweisen",
        pluralRuleNote="مركّبة مؤنثة (die! Ausdrucks+Weise على -e) جمعها die Ausdrucksweisen.",
        ar=["أسلوب التعبير"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["ausdruck", "weise"], kollocation=("die Ausdrucksweise üben", "يتمرّن على أسلوب التعبير", "üben"),
        sample=("Die Ausdrucksweise ist klar.", "أسلوب التعبير واضح.")),
}

DAYS = {
    "b2-u8-d1": dict(inter=["einwohner", "jugend", "senioren"], words=["einwohnerzahl", "kontinent", "erdkugel"],
        slug="die-einwohnerzahl", title_de="Die Einwohnerzahl", title_ar="عدد السكان",
        line1=("mueller", "Die Einwohnerzahl ist groß: der Kontinent ist weit und die Erdkugel ist rund!", "يوم العالم"),
        lines_rest=[
            ("yusuf", "Was ist die Einwohnerzahl?", "استفسار"),
            ("mueller", "Die Einwohnerzahl zeigt, wie viele Menschen hier wohnen.", "تعريف"),
            ("yusuf", "Und der Kontinent?", "استفسار"),
            ("mueller", "Der Kontinent ist ein sehr großes Stück Land.", "تفسير"),
            ("yusuf", "Und die Erdkugel?", "استفسار"),
            ("mueller", "Die Erdkugel ist rund wie ein Ball.", "مبدأ"),
            ("yusuf", "Gut. Ich schaue auf die Karte.", "إغلاق")],
        ziel_ar="اليوم الأول: عدد السكان والقارة والكرة الأرضية!",
        canDo=["يصف عدد السكان! (die Einwohnerzahl!)", "يصف القارة والكرة الأرضية! (der Kontinent! die Erdkugel!)"],
        warmup=["einwohner", "jugend"],
        pretest=[("«عدد السكان كبير.»؟", "einwohnerzahl"), ("«القارة واسعة.»؟", "kontinent")],
        task_goal_de="Einwohnerzahl, Kontinent, Erdkugel: Wir sehen die Erdkugel!",
        task_goal_ar="اليوم الأول من الوحدة 8! (السكان! القارة! الكرة!)",
        task_sit_de="Einwohnerzahl, Kontinent, Erdkugel — zusammen sprechen.",
        task_sit_ar="سكان! قارة! كرة! — نتحدّث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Einwohnerzahl (die! مركّبة!) وder Kontinent (der!) وdie Erdkugel (die! مركّبة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Einwohnerzahl zeigen! ein Kontinent sein!"],
        gap_extra=[("Der ___ ist groß.", "Einwohner"), ("Die ___ ist wichtig.", "Jugend"), ("Die ___ sind nett.", "Senioren")],
        hunt_extra=[("~~der Einwohnerzahl ist groß.~~", "Die Einwohnerzahl ist groß.", "die Einwohnerzahl (die! مركّبة!) لا der Einwohnerzahl!"),
            ("~~die Kontinent ist weit.~~", "Der Kontinent ist weit.", "der Kontinent (der! مذكّر!) لا die Kontinent!")],
        speak_extra=["einwohner", "jugend", "senioren"],
        warn=[("der Einwohnerzahl!", "~~der Einwohnerzahl ist groß.~~", "die Einwohnerzahl!", "Die Einwohnerzahl ist groß.", "___ Einwohnerzahl ist groß.", "die",
               "العربية: «العدد» مذكّر! والألمانية: die Einwohnerzahl (die! مركّبة على Zahl!) (خريطة التداخل 10-ي!)"),
              ("die Kontinent!", "~~die Kontinent ist weit.~~", "der Kontinent!", "Der Kontinent ist weit.", "___ Kontinent ist weit.", "der",
               "العربية: «القارة» مؤنثة! والألمانية: der Kontinent (der! مذكّر!) (خريطة التداخل 10-ي!)"),
              ("das Erdkugel!", "~~das Erdkugel ist rund.~~", "die Erdkugel!", "Die Erdkugel ist rund.", "___ Erdkugel ist rund.", "die",
               "الألمانية: die Erdkugel (die! مركّبة على Kugel!) — لا das أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u8-d2": dict(inter=["fahrbahn", "umgebung", "gegend"], words=["weltkarte", "route", "himmelsrichtung"],
        slug="die-weltkarte", title_de="Die Weltkarte", title_ar="خريطة العالم",
        line1=("lena", "Die Weltkarte ist offen: die Route ist lang und die Himmelsrichtung ist klar!", "يوم الخريطة"),
        lines_rest=[
            ("yusuf", "Was ist die Weltkarte?", "استفسار"),
            ("lena", "Die Weltkarte zeigt die ganze Welt.", "تعريف"),
            ("yusuf", "Und die Route?", "استفسار"),
            ("lena", "Die Route ist der Weg von hier nach dort.", "تفسير"),
            ("yusuf", "Und die Himmelsrichtung?", "استفسار"),
            ("lena", "Die Himmelsrichtung ist Nord, Süd, Ost oder West.", "مبدأ"),
            ("yusuf", "Gut. Ich finde den Weg.", "إغلاق")],
        ziel_ar="اليوم الثاني: خريطة العالم والمسار والجهات!",
        canDo=["يقرأ خريطة العالم! (die Weltkarte!)", "يصف المسار والجهات! (die Route! die Himmelsrichtung!)"],
        warmup=["fahrbahn", "umgebung"],
        pretest=[("«خريطة العالم واضحة.»؟", "weltkarte"), ("«المسار طويل.»؟", "route")],
        task_goal_de="Weltkarte, Route, Himmelsrichtung: Wir finden den Weg!",
        task_goal_ar="اليوم الثاني من الوحدة 8! (الخريطة! المسار! الجهات!)",
        task_sit_de="Weltkarte, Route, Himmelsrichtung — zusammen suchen.",
        task_sit_ar="خريطة! مسار! جهات! — نبحث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Weltkarte (die! مركّبة!) وdie Route (die! على -e!) وdie Himmelsrichtung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Weltkarte lesen! die Route finden!"],
        gap_extra=[("Die ___ ist gut.", "Fahrbahn"), ("Die ___ ist schön.", "Umgebung"), ("Die ___ ist ruhig.", "Gegend")],
        hunt_extra=[("~~das Weltkarte ist klar.~~", "Die Weltkarte ist klar.", "die Weltkarte (die! مركّبة على Karte!) لا das Weltkarte!"),
            ("~~der Route ist lang.~~", "Die Route ist lang.", "die Route (die! على -e!) لا der Route!")],
        speak_extra=["fahrbahn", "umgebung", "gegend"],
        warn=[("das Weltkarte!", "~~das Weltkarte ist klar.~~", "die Weltkarte!", "Die Weltkarte ist klar.", "___ Weltkarte ist klar.", "die",
               "الألمانية: die Weltkarte (die! مركّبة على Karte!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Route!", "~~der Route ist lang.~~", "die Route!", "Die Route ist lang.", "___ Route ist lang.", "die",
               "العربية: «المسار» مذكّر! والألمانية: die Route (die! على -e!) (خريطة التداخل 10-ي!)"),
              ("der Himmelsrichtung!", "~~der Himmelsrichtung ist wichtig.~~", "die Himmelsrichtung!", "Die Himmelsrichtung ist wichtig.", "___ Himmelsrichtung ist wichtig.", "die",
               "الألمانية: die Himmelsrichtung (die! -ung مؤنثة دائماً!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u8-d3": dict(inter=["rueckfahrt", "billett", "umleitung"], words=["umstieg", "zugverbindung", "zwischenlandung"],
        slug="der-umstieg", title_de="Der Umstieg", title_ar="التغيير بين وسائل النقل",
        line1=("mueller", "Der Umstieg ist kurz: die Zugverbindung ist gut und die Zwischenlandung ist lang!", "يوم التنقّل"),
        lines_rest=[
            ("yusuf", "Was ist der Umstieg?", "استفسار"),
            ("mueller", "Der Umstieg heißt: hier aussteigen und umsteigen.", "تعريف"),
            ("yusuf", "Und die Zugverbindung?", "استفسار"),
            ("mueller", "Die Zugverbindung bringt uns mit dem Zug weiter.", "تفسير"),
            ("yusuf", "Und die Zwischenlandung?", "استفسار"),
            ("mueller", "Die Zwischenlandung ist eine kurze Pause im Flug.", "مبدأ"),
            ("yusuf", "Gut. Ich reise weiter.", "إغلاق")],
        ziel_ar="اليوم الثالث: التغيير بين وسائل النقل وخط القطار والهبوط الوسيط!",
        canDo=["يصف التغيير بين وسائل النقل! (der Umstieg!)", "يصف خط القطار والهبوط الوسيط! (die Zugverbindung! die Zwischenlandung!)"],
        warmup=["rueckfahrt", "billett"],
        pretest=[("«التغيير قصير.»؟", "umstieg"), ("«خط القطار جيد.»؟", "zugverbindung")],
        task_goal_de="Umstieg, Zugverbindung, Zwischenlandung: Wir reisen zusammen!",
        task_goal_ar="اليوم الثالث من الوحدة 8! (التغيير! خط القطار! الهبوط!)",
        task_sit_de="Umstieg, Zugverbindung, Zwischenlandung — zusammen reisen.",
        task_sit_ar="تغيير! خط قطار! هبوط! — نسافر معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "der Umstieg (der! مركّب!) وdie Zugverbindung (die! -ung!) وdie Zwischenlandung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: einen Umstieg machen! die Zugverbindung haben!"],
        gap_extra=[("Die ___ ist bald.", "Rückfahrt"), ("Das ___ ist hier.", "Billett"), ("Die ___ ist lang.", "Umleitung")],
        hunt_extra=[("~~der Umstieg ist kurz.~~", "Der Umstieg ist kurz.", "der Umstieg (der! مركّب!) — الكبيرة بداية الجملة!"),
            ("~~das Zugverbindung ist gut.~~", "Die Zugverbindung ist gut.", "die Zugverbindung (die! -ung!) لا das Zugverbindung!")],
        speak_extra=["rueckfahrt", "billett", "umleitung"],
        warn=[("die Umstieg!", "~~die Umstieg ist kurz.~~", "der Umstieg!", "Der Umstieg ist kurz.", "___ Umstieg ist kurz.", "der",
               "العربية: «التغيير» مؤنث! والألمانية: der Umstieg (der! مركّب مذكّر!) (خريطة التداخل 10-ي!)"),
              ("das Zugverbindung!", "~~das Zugverbindung ist gut.~~", "die Zugverbindung!", "Die Zugverbindung ist gut.", "___ Zugverbindung ist gut.", "die",
               "الألمانية: die Zugverbindung (die! -ung مؤنثة دائماً!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Zwischenlandung!", "~~der Zwischenlandung ist lang.~~", "die Zwischenlandung!", "Die Zwischenlandung ist lang.", "___ Zwischenlandung ist lang.", "die",
               "الألمانية: die Zwischenlandung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u8-d4": dict(inter=["sturm", "risiko", "krise"], words=["vorhersage", "windstaerke", "sichtweite"],
        slug="die-vorhersage", title_de="Die Vorhersage", title_ar="التنبؤ",
        line1=("lena", "Die Vorhersage ist klar: die Windstärke ist groß und die Sichtweite ist gut!", "يوم التنبؤ"),
        lines_rest=[
            ("yusuf", "Was ist die Vorhersage?", "استفسار"),
            ("lena", "Die Vorhersage sagt, wie das Wetter morgen ist.", "تعريف"),
            ("yusuf", "Und die Windstärke?", "استفسار"),
            ("lena", "Die Windstärke zeigt, wie stark der Wind ist.", "تفسير"),
            ("yusuf", "Und die Sichtweite?", "استفسار"),
            ("lena", "Die Sichtweite zeigt, wie weit wir sehen können.", "مبدأ"),
            ("yusuf", "Gut. Ich höre die Vorhersage.", "إغلاق")],
        ziel_ar="اليوم الرابع: التنبؤ وقوّة الرياح ومدى الرؤية!",
        canDo=["يفهم التنبؤ بالطقس! (die Vorhersage!)", "يصف قوّة الرياح ومدى الرؤية! (die Windstärke! die Sichtweite!)"],
        warmup=["sturm", "risiko"],
        pretest=[("«التنبؤ واضح.»؟", "vorhersage"), ("«مدى الرؤية جيد.»؟", "sichtweite")],
        task_goal_de="Vorhersage, Windstärke, Sichtweite: Wir sehen das Wetter!",
        task_goal_ar="اليوم الرابع من الوحدة 8! (التنبؤ! الرياح! الرؤية!)",
        task_sit_de="Vorhersage, Windstärke, Sichtweite — zusammen sehen.",
        task_sit_ar="تنبؤ! رياح! رؤية! — نشاهد معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Vorhersage (die! على -e!) وdie Windstärke (die! مركّبة!) وdie Sichtweite (die! مركّبة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Vorhersage machen! die Sichtweite haben!"],
        gap_extra=[("Der ___ ist groß.", "Sturm"), ("Das ___ ist hoch.", "Risiko"), ("Die ___ ist schwer.", "Krise")],
        hunt_extra=[("~~der Vorhersage ist klar.~~", "Die Vorhersage ist klar.", "die Vorhersage (die! على -e!) لا der Vorhersage!"),
            ("~~das Windstärke ist groß.~~", "Die Windstärke ist groß.", "die Windstärke (die! مركّبة على Stärke!) لا das Windstärke!")],
        speak_extra=["sturm", "risiko", "krise"],
        warn=[("der Vorhersage!", "~~der Vorhersage ist klar.~~", "die Vorhersage!", "Die Vorhersage ist klar.", "___ Vorhersage ist klar.", "die",
               "الألمانية: die Vorhersage (die! على -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
              ("das Windstärke!", "~~das Windstärke ist groß.~~", "die Windstärke!", "Die Windstärke ist groß.", "___ Windstärke ist groß.", "die",
               "العربية: «القوّة» مؤنثة! والألمانية: die Windstärke (die! مركّبة على Stärke!) (خريطة التداخل 10-ي!)"),
              ("der Sichtweite!", "~~der Sichtweite ist gut.~~", "die Sichtweite!", "Die Sichtweite ist gut.", "___ Sichtweite ist gut.", "die",
               "الألمانية: die Sichtweite (die! مركّبة على Weite!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u8-d5": dict(inter=["umweltverschmutzung", "landwirtschaft", "ernte"], words=["planet", "gletscher", "wueste"],
        slug="der-planet", title_de="Der Planet", title_ar="الكوكب",
        line1=("mueller", "Der Planet ist weit: der Gletscher ist weiß und die Wüste ist heiß!", "يوم الكوكب"),
        lines_rest=[
            ("yusuf", "Was ist der Planet?", "استفسار"),
            ("mueller", "Der Planet ist ein großer Körper im All.", "تعريف"),
            ("yusuf", "Und der Gletscher?", "استفسار"),
            ("mueller", "Der Gletscher ist Eis, das sehr langsam fließt.", "تفسير"),
            ("yusuf", "Und die Wüste?", "استفسار"),
            ("mueller", "Die Wüste ist sehr heiß und sehr trocken.", "مبدأ"),
            ("yusuf", "Gut. Ich lerne über die Erde.", "إغلاق")],
        ziel_ar="اليوم الخامس: الكوكب والنهر الجليدي والصحراء!",
        canDo=["يصف الكوكب! (der Planet!)", "يصف النهر الجليدي والصحراء! (der Gletscher! die Wüste!)"],
        warmup=["umweltverschmutzung", "landwirtschaft"],
        pretest=[("«الكوكب بعيد.»؟", "planet"), ("«الصحراء حارّة.»؟", "wueste")],
        task_goal_de="Planet, Gletscher, Wüste: Wir sprechen über die Erde!",
        task_goal_ar="اليوم الخامس من الوحدة 8! (الكوكب! الجليد! الصحراء!)",
        task_sit_de="Planet, Gletscher, Wüste — zusammen sprechen.",
        task_sit_ar="كوكب! جليد! صحراء! — نتحدّث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "der Planet (der! جمعه -en!) وder Gletscher (der! جمعه بلا تغيير!) وdie Wüste (die! على -e!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: einen Gletscher sehen! durch die Wüste fahren!"],
        gap_extra=[("Die ___ ist schlimm.", "Umweltverschmutzung"), ("Die ___ ist wichtig.", "Landwirtschaft"), ("Die ___ ist gut.", "Ernte")],
        hunt_extra=[("~~der Planet ist weit.~~", "Der Planet ist weit.", "der Planet (der! مذكّر!) — الكبيرة بداية الجملة!"),
            ("~~die Gletscher ist weiß.~~", "Der Gletscher ist weiß.", "der Gletscher (der! مذكّر!) لا die Gletscher!")],
        speak_extra=["umweltverschmutzung", "landwirtschaft", "ernte"],
        warn=[("die Planet!", "~~die Planet ist weit.~~", "der Planet!", "Der Planet ist weit.", "___ Planet ist weit.", "der",
               "العربية: «الكوكب» مؤنث! والألمانية: der Planet (der! مذكّر!) (خريطة التداخل 10-ي!)"),
              ("die Gletscher!", "~~die Gletscher ist weiß.~~", "der Gletscher!", "Der Gletscher ist weiß.", "___ Gletscher ist weiß.", "der",
               "الألمانية: der Gletscher (der! مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("das Wüste!", "~~das Wüste ist heiß.~~", "die Wüste!", "Die Wüste ist heiß.", "___ Wüste ist heiß.", "die",
               "العربية: «الصحراء» مؤنثة! والألمانية: die Wüste (die! على -e!) (خريطة التداخل 10-ي!)")]),
    "b2-u8-d6": dict(inter=["statistik", "prognose", "tendenz"], words=["quote", "schaetzung", "ausdrucksweise"],
        slug="die-quote", title_de="Die Quote", title_ar="النسبة",
        line1=("lena", "Die Quote ist hoch: die Schätzung ist gut und die Ausdrucksweise ist klar!", "يوم الدقّة"),
        lines_rest=[
            ("yusuf", "Was ist die Quote?", "استفسار"),
            ("lena", "Die Quote zeigt ein Verhältnis in Prozent.", "تعريف"),
            ("yusuf", "Und die Schätzung?", "استفسار"),
            ("lena", "Die Schätzung ist eine Zahl ohne genaue Messung.", "تفسير"),
            ("yusuf", "Und die Ausdrucksweise?", "استفسار"),
            ("lena", "Die Ausdrucksweise zeigt, wie wir etwas sagen.", "مبدأ"),
            ("yusuf", "Gut. Ich achte auf meine Worte.", "إغلاق")],
        ziel_ar="اليوم السادس: النسبة والتقدير وأسلوب التعبير!",
        canDo=["يصف النسبة والتقدير! (die Quote! die Schätzung!)", "يصف أسلوب التعبير! (die Ausdrucksweise!)"],
        warmup=["statistik", "prognose"],
        pretest=[("«النسبة مرتفعة.»؟", "quote"), ("«أسلوب التعبير واضح.»؟", "ausdrucksweise")],
        task_goal_de="Quote, Schätzung, Ausdrucksweise: Wir schreiben zusammen!",
        task_goal_ar="اليوم السادس من الوحدة 8! (النسبة! التقدير! الأسلوب!)",
        task_sit_de="Quote, Schätzung, Ausdrucksweise — zusammen schreiben.",
        task_sit_ar="نسبة! تقدير! أسلوب! — نكتب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Quote (die! على -e!) وdie Schätzung (die! -ung!) وdie Ausdrucksweise (die! مركّبة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Schätzung machen! die Ausdrucksweise üben!"],
        gap_extra=[("Die ___ ist wichtig.", "Statistik"), ("Die ___ ist klar.", "Prognose"), ("Die ___ ist gut.", "Tendenz")],
        hunt_extra=[("~~der Quote ist hoch.~~", "Die Quote ist hoch.", "die Quote (die! على -e!) لا der Quote!"),
            ("~~das Schätzung ist gut.~~", "Die Schätzung ist gut.", "die Schätzung (die! -ung!) لا das Schätzung!")],
        speak_extra=["statistik", "prognose", "tendenz"],
        warn=[("der Quote!", "~~der Quote ist hoch.~~", "die Quote!", "Die Quote ist hoch.", "___ Quote ist hoch.", "die",
               "العربية: «النسبة» مؤنثة! والألمانية: die Quote (die! على -e!) (خريطة التداخل 10-ي!)"),
              ("das Schätzung!", "~~das Schätzung ist gut.~~", "die Schätzung!", "Die Schätzung ist gut.", "___ Schätzung ist gut.", "die",
               "الألمانية: die Schätzung (die! -ung مؤنثة دائماً!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Ausdrucksweise!", "~~der Ausdrucksweise ist klar.~~", "die Ausdrucksweise!", "Die Ausdrucksweise ist klar.", "___ Ausdrucksweise ist klar.", "die",
               "العربية: «الأسلوب» مذكّر! والألمانية: die Ausdrucksweise (die! مركّبة على Weise!) (خريطة التداخل 10-ي!)")]),
}

UNIT_NAME = "الوحدة 8 (النقل والعالم!)"

def duden(word_id, de):
    head = de.split(" ", 1)[1] if " " in de else de
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("é", "e")):
        head = head.replace(a, b)
    return f"https://www.duden.de/rechtschreibung/{head}"


def build_words():
    for wid, w in WORDS.items():
        day = next(d for d, v in DAYS.items() if wid in v["words"])
        doc = {
            "schemaVersion": "1.0.0", "id": wid, "de": w["de"],
        }
        if w.get("article"):
            doc["article"] = w["article"]
        doc["gender"] = w["gender"]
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
        doc["unit"] = 8
        doc["goetheList"] = []
        doc["thema"] = "Mobilität & Welt"
        doc["isFunctionWord"] = False
        doc["usedInLessons"] = [day]
        doc["srsCardTypes"] = (["production", "comprehension", "gender", "kollocation"]
                               if w["wordClass"] == "noun" else ["production", "comprehension", "audio"])
        if w.get("kollocation"):
            de, ar, verb = w["kollocation"]
            doc["kollocation"] = {"de": de, "ar": ar, "verb": verb}
        (W / f"{wid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"words: {len(WORDS)}")


def build_dialogues():
    for lid, v in DAYS.items():
        lines = [v["line1"]] + v["lines_rest"]
        doc = {
            "schemaVersion": "1.0.0",
            "id": f"{lid}-{v['slug']}",
            "kind": "dialogue",
            "level": "B2",
            "title": {"de": v["title_de"], "ar": v["title_ar"]},
            "usedIn": [lid],
            "lengthScale": 1.1,
            "lines": [
                {"id": f"b2u8d{lid[-1]}-l{i+1}", "speaker": sp, "text": tx, "direction": dr}
                for i, (sp, tx, dr) in enumerate(lines)
            ],
        }
        (SCRIPTS / f"{lid}-{v['slug']}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"dialogues: {len(DAYS)}")


def build_lessons():
    tpl = json.loads((ROOT / "content/lessons/b2/b2-u7-d1.json").read_text(encoding="utf-8"))
    for lid, v in DAYS.items():
        words = v["words"]
        d = json.loads(json.dumps(tpl))
        d["id"] = lid
        d["level"] = "B2"
        d["unit"] = 8
        d["day"] = int(lid[-1])
        line1_de = v["line1"][1]
        d["ziel"] = {"de": line1_de, "ar": f"{UNIT_NAME} {v['ziel_ar']}"}
        d["canDoDaily"] = v["canDo"]
        d["warmup"] = {"cardIds": v["inter"]}
        d["einstieg"] = {"pretestItems": [
            {"prompt": {"ar": q}, "choices": [
                sent_for(wid), wrong1_for(wid), wrong2_for(wid)], "answer": sent_for(wid), "revealNextSession": True}
            for q, wid in v["pretest"]]}
        d["praesentation"] = {
            "wordIds": words,
            "borrowedWords": [],
            "grammarArsenalIds": ["ars-praesentation", "ars-fragerunde"],
            "storySentenceIds": [f"story-b2-u8-s{d['day']}"],
            "dualCodingRequired": True,
            "riskFlagsShown": sorted({r for wid in words for r in WORDS[wid]["phoneticRisks"]}),
        }
        w3 = [WORDS[w] for w in words]
        gend = lambda w: w["de"]
        inter = v["inter"]
        d["uebung"] = {
            "communicativeTask": {
                "goal": {"de": v["task_goal_de"], "ar": v["task_goal_ar"]},
                "situation": {"de": v["task_sit_de"], "ar": v["task_sit_ar"]},
                "successCriteria": v["task_success"],
            },
            "stations": [
                {"type": "match", "explanationRequired": True, "hints": ["الأداة أولاً!", "المعنى بالعربية!"],
                 "interleavedWith": inter,
                 "items": [
                     {"pairs": [{"de": gend(w), "ar": w["ar"][0]} for w in w3],
                      "why": " · ".join(f"{gend(w)} {w['ar'][0]} ({w['article'] if 'article' in w else '—'}! {suffix_note(w)})" for w in w3)},
                     {"pairs": [{"de": old_de(o), "ar": old_ar(o)} for o in inter],
                      "why": "استدعاء سابق: " + " · ".join(f"{old_de(o)} {old_ar(o)}" for o in inter)},
                     {"pairs": [{"de": gend(w3[0]), "ar": w3[0]["ar"][0]}, {"de": old_de(inter[0]), "ar": old_ar(inter[0])}, {"de": gend(w3[1]), "ar": w3[1]["ar"][0]}],
                      "why": "خلط جديد وقديم: الجديد يُضاف إلى المحفوظ!"},
                 ]},
                {"type": "gap-fill", "explanationRequired": True, "hints": ["الأداة أولاً!", "المعنى بالعربية!"],
                 "interleavedWith": inter,
                 "items": gap_items(v, w3)},
                {"type": "error-hunt", "explanationRequired": True, "hints": ["الأداة أولاً!", "المعنى بالعربية!"],
                 "interleavedWith": inter,
                 "items": [{"q": f"~~{bad.strip(chr(126))}~~", "a": good, "why": why}
                           for bad, _ba, _ga, good, _q, _a, why in v["warn"]]
                         + hunt_inter_items(inter)},
                {"type": "speaking", "explanationRequired": True, "hints": ["الأداة أولاً!", "المعنى بالعربية!"],
                 "interleavedWith": inter,
                 "items": [
                     {"q": f"ابدأ بـ{WORDS[words[0]]['ar'][0]}! (جملتان!)", "a": f"{WORDS[words[0]]['sample'][0]} {WORDS[words[1]]['sample'][0]}", "why": f"{WORDS[words[0]]['ar'][0]} أولًا!"},
                     {"q": f"تحدّث عن {WORDS[words[1]]['ar'][0]}! (جملتان!)", "a": f"{WORDS[words[1]]['sample'][0]} Das ist gut.", "why": f"{WORDS[words[1]]['ar'][0]} — تحدّث بجملة كاملة!"},
                     {"q": f"تحدّث عن {WORDS[words[2]]['ar'][0]}! (جملتان!)", "a": f"{WORDS[words[2]]['sample'][0]} {WORDS[words[2]]['de']} hilft.", "why": f"{WORDS[words[2]]['ar'][0]} — تحدّث بجملة كاملة!"},
                 ] + [{"q": f"كوّن جملة فيها «{old_de(o)}» («{old_ar(o)}») ثم تحدّث بها.", "a": old_sample(o),
                       "why": f"استعمل «{old_de(o)}» («{old_ar(o)}») في جملة كاملة — الجملة النموذجية توضح الاستعمال."} for o in inter]},
                {"type": "listening", "explanationRequired": True, "interleavedWith": inter,
                 "items": [
                     {"audioId": f"word-{w}", "speakText": WORDS[w]["de"] + ".", "q": "استمع: ماذا تعني الكلمة؟",
                      "choices": [WORDS[w]["ar"][0], WORDS[words[(i + 1) % 3]]["ar"][0], WORDS[words[(i + 2) % 3]]["ar"][0]],
                      "a": WORDS[w]["ar"][0],
                      "why": f"الصوت يقول «{WORDS[w]['de']}» — معناها «{WORDS[w]['ar'][0]}». ركّز على الصوت لا على الشكل!"}
                     for i, w in enumerate(words)]
                 + [{"audioId": f"word-{o}", "speakText": old_de(o) + ".", "q": ("استمع: أي معنى صحيح؟" if i % 2 == 0 else "استمع جيداً: ما الكلمة؟"),
                     "choices": [old_ar(o), old_ar(inter[(i + 1) % len(inter)]), WORDS[words[i % 3]]["ar"][0]], "a": old_ar(o),
                     "why": f"الكلمة المسموعة «{old_de(o)}» تعني «{old_ar(o)}». قارنها بالخيارات الأخرى صوتياً."}
                    for i, o in enumerate([inter[0], inter[1], inter[2], inter[0]])]},
                {"type": "dictation", "explanationRequired": True, "interleavedWith": inter[:2],
                 "items": [
                     {"audioId": f"word-{w}", "speakText": WORDS[w]["de"] + ".", "a": WORDS[w]["de"],
                      "why": f"اكتب ما تسمعه حرفياً: «{WORDS[w]['de']}» تعني «{WORDS[w]['ar'][0]}». انتبه للحروف الكبيرة!"}
                     for w in words[:2]]
                 + [{"audioId": f"word-{o}", "speakText": old_de(o) + ".", "a": old_de(o),
                     "why": f"اكتب ما تسمعه حرفياً: «{old_de(o)}» تعني «{old_ar(o)}». انتبه للحروف الكبيرة!"}
                    for o in inter[:2]]},
            ],
        }
        d["quiz"] = {"variants": quiz_variants(v)}
        d["zusammenfassung"] = {
            "summary": {
                "de": zus_de(v),
                "ar": f"{UNIT_NAME} {v['ziel_ar']} نتعلّم اليوم: " + " و".join(WORDS[w]["ar"][0] for w in words) + "!",
            },
            "srsBundleWordIds": words,
            "warningCards": [
                {"commonError": {"ar": bad_ar, "de": bad_de}, "correct": {"ar": good_ar, "de": good_de},
                 "exercise": {"q": ex_q, "a": ex_a},
                 "whyArabicSpeakerFails": why}
                for bad_ar, bad_de, good_ar, good_de, ex_q, ex_a, why in v["warn"]
            ],
        }
        d["gReferences"] = {"duden": [duden(w, WORDS[w]["de"]) for w in words]}
        d["usedArsenalIds"] = ["ars-praesentation", "ars-fragerunde"]
        d["audioManifestRefs"] = [f"word-{w}" for w in words]
        d["imageManifestRefs"] = []
        d["curriculumRef"] = {
            "netzwerkChapter": f"Netzwerk neu B2 — needs-web-verify (D417: لا تخمين حتى مصدر مُتحقَّق!) — مسار B2: {UNIT_NAME} {v['title_ar']}",
            "goetheWordListOverlap": words,
        }
        (LESSONS / f"{lid}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"lessons: {len(DAYS)}")


def suffix_note(w):
    de = w["de"]
    if de.endswith("ung"):
        return "-ung مؤنثة!"
    if de.endswith("keit"):
        return "-keit مؤنثة!"
    if de.endswith("nis"):
        return "-nis محايد!"
    if de.endswith("e") and w["gender"] == "die":
        return "-e مؤنثة!"
    return f"{w.get('article', '—')}!"


def sent_for(wid):
    w = WORDS[wid]
    return w["sample"][0]


def wrong1_for(wid):
    w = WORDS[wid]
    art = w.get("article", "die")
    bad = {"die": "Der", "der": "Das", "das": "Die"}[art]
    rest = w["sample"][0].split(" ", 1)[1]
    return f"{bad} {rest}"


def wrong2_for(wid):
    w = WORDS[wid]
    art = w.get("article", "die")
    bad = {"die": "Das", "der": "Die", "das": "Der"}[art]
    rest = w["sample"][0].split(" ", 1)[1]
    return f"{bad} {rest}"


def old_de(oid):
    d = json.loads((W / f"{oid}.json").read_text(encoding="utf-8"))
    return d["de"]


def old_ar(oid):
    d = json.loads((W / f"{oid}.json").read_text(encoding="utf-8"))
    return d["ar"][0]


def gap_items(v, w3):
    words = [w for w in v["words"] if "article" in WORDS[w]]
    items = []
    for w in words:
        ww = WORDS[w]
        de = ww["de"]
        art = ww.get("article", "")
        rest = de.split(" ", 1)[1]
        items.append({"q": f"{art} ___ ist wichtig. ({ww['ar'][0]}!)", "a": rest,
                      "why": f"{de} {ww['ar'][0]} ({ww['article'] if 'article' in ww else '—'}! {suffix_note(ww)}) — {ww['sample'][0]}"})
    for o in v["inter"]:
        wdoc = json.loads((W / f"{o}.json").read_text(encoding="utf-8"))
        de = wdoc["de"]
        form = de.split(" ", 1)[1] if " " in de else de
        sample = wdoc["sampleSentence"]["de"]
        q = sample.replace(form, "___", 1) if form in sample else f"{de} ___"
        items.append({"q": q, "a": form,
                      "why": f"الكلمة الناقصة «{form}» تعني «{wdoc['ar'][0]}» — تذكر صيغتها في السياق."})
    return items


def hunt_inter_items(inter):
    items = []
    for o in inter:
        wdoc = json.loads((W / f"{o}.json").read_text(encoding="utf-8"))
        de = wdoc["de"]
        form = de.split(" ", 1)[1] if " " in de else de
        sample = wdoc["sampleSentence"]["de"]
        bad = sample.replace(form, form[0].lower() + form[1:], 1)
        items.append({"q": f"~~{bad}~~", "a": sample,
                      "why": f"الخطأ في «{form[0].lower() + form[1:]}»! الصواب «{form}» — راجع القاعدة ({wdoc['ar'][0]})."}) 
    return items


def old_sample(oid):
    d = json.loads((W / f"{oid}.json").read_text(encoding="utf-8"))
    return d["sampleSentence"]["de"]


def quiz_variants(v):
    words = v["words"]
    v0 = [{"q": f"«{WORDS[w]['ar'][0]}»؟", "a": WORDS[w]["de"]} for w in words] + \
         [{"q": f"«{WORDS[w]['sample'][1]}»؟", "a": WORDS[w]["sample"][0]} for w in words]
    v1 = [{"q": WORDS[w]["de"], "a": WORDS[w]["ar"][0]} for w in words] + \
         [{"q": f"«{WORDS[w]['sample'][1]}»؟", "a": WORDS[w]["sample"][0]} for w in reversed(words)]
    v2 = [{"q": f"«{WORDS[w]['ar'][0]}»؟", "a": WORDS[w]["de"]} for w in reversed(words)] + \
         [{"q": WORDS[w]["de"], "a": WORDS[w]["ar"][0]} for w in words]
    return [{"items": it} for it in (v0, v1, v2)]


def zus_de(v):
    words = v["words"]
    w0, w1, w2 = (WORDS[w] for w in words)
    return f"{w0['sample'][0]} {w1['sample'][0]} {w2['sample'][0]} Die Woche der Prüfung ist gut."


def build_story():
    s = json.loads(STORY.read_text(encoding="utf-8"))
    for lid, v in DAYS.items():
        d = int(lid[-1])
        s["sentences"].append({
            "id": f"story-b2-u8-s{d}", "lessonId": lid,
            "scriptId": f"{lid}-{v['slug']}", "lineId": f"b2u8d{d}-l1",
            "speaker": v["line1"][0], "de": v["line1"][1], "contextAr": v["line1"][2],
        })
    STORY.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("story +6")


def build_upgrades():
    u = json.loads(UPGRADES.read_text(encoding="utf-8"))
    for lid, v in DAYS.items():
        phrases = []
        for w in v["words"]:
            kol = WORDS[w].get("kollocation")
            if kol and len(phrases) < 2:
                phrases.append({"de": kol[0], "whyAr": f"المفردة الثابتة ليوم {lid}! (D597)"})
        u["lessons"].append({
            "lessonId": lid, "rule": "done", "practice": "done", "quiz": "done",
            "properNouns": [], "fixedPhrases": phrases,
        })
    UPGRADES.write_text(json.dumps(u, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("upgrades +6")


def patch_arsenal():
    for rid in ["ars-praesentation", "ars-fragerunde"]:
        p = ROOT / f"content/arsenal/grammar/{rid}.json"
        r = json.loads(p.read_text(encoding="utf-8"))
        for lid in DAYS:
            if lid not in r["usedInLessons"]:
                r["usedInLessons"].append(lid)
        p.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("arsenal usedInLessons +6×2")


def build_audio():
    """صوت الكلمات الـ18 — الجديد فقط (القديم لم يُمس أبداً — D251/D578) + قياسات make_clip.
    D593: المركّبات الطويلة (die Prüfungssimulation!) قد تتجاوز 1.5s — التسريع length_scale (النص الكامل يبقى — N-043!)."""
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
        if not out.exists():
            m = ga.make_clip(text, out)
        else:
            m = None
        if tid not in existing:
            if m is None:
                m = ga.make_clip(text, out)
            ls = None
            attempt = 0
            while m["durationMs"] > 1500 and attempt < 3:
                ls = [0.85, 0.75, 0.7][attempt]
                m = ga.make_clip(text, out, length_scale=ls)
                attempt += 1
            assert m["durationMs"] <= 1500, f"{tid} أطول من 1.5s: {m['durationMs']}ms"
            vp = {"speaker": ga.VOICE_ID, "speedWpm": 110}
            if ls is not None:
                vp["lengthScale"] = ls
            manifest["tracks"].append({
                "id": tid, "file": rel, "role": "word", "isGuest": False,
                "voiceParams": vp,
                "textDe": text, "priority": "P2", "lessonRefs": [next(d for d, v in DAYS.items() if wid in v["words"])], **m,
            })
            added += 1
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"word audio: +{added} (الجديد فقط — القديم لم يُمس!)")


if __name__ == "__main__":
    build_words()
    build_dialogues()
    build_lessons()
    build_story()
    build_upgrades()
    patch_arsenal()
    build_audio()
    print("B2-U8 generated. Next: npx tsx tools/dialogue-splitter.ts --all")
