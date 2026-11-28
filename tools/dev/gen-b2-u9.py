# -*- coding: utf-8 -*-
"""D598 · بناء b2-u9 «التعليم والتعلم» (الدستور §3-ج: u9! انعكاس مهارات التعلم — Zimmerman!) — 6 دروس × 3 كلمات.
ثاني وحدات B2 المتبقية u8–u12 (D584: −992! بعد u8 صار −816) — موضوع u9 «التعليم والتعلم» · Can-do: يقيّم أداءه ويقترح خطة (بند 85!).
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

# ── الكلمات الثمانية عشر (3/يوم) — التعليم والتعلم (الدستور §3-ج: u9! Zimmerman!) ─────────
WORDS = {
    "lernstrategie": dict(de="die Lernstrategie", article="die", gender="die", plural="die Lernstrategien",
        pluralRuleNote="مركّبة مؤنثة (die! Lern+Strategie على -e) جمعها die Lernstrategien على -n.",
        ar=["استراتيجية التعلّم"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["lernen", "strategie"], kollocation=("eine Lernstrategie haben", "تملك استراتيجية تعلّم", "haben"),
        sample=("Die Lernstrategie ist klar.", "استراتيجية التعلّم واضحة.")),
    "selbstbeobachtung": dict(de="die Selbstbeobachtung", article="die", gender="die", plural="die Selbstbeobachtungen",
        pluralRuleNote="مركّبة مؤنثة (die! Selbst+Beobachtung على -ung!) جمعها die Selbstbeobachtungen.",
        ar=["ملاحظة الذات"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["selbst", "beobachtung"], kollocation=("die Selbstbeobachtung machen", "يجري ملاحظة الذات", "machen"),
        sample=("Die Selbstbeobachtung ist wichtig.", "ملاحظة الذات مهمة.")),
    "anpassung": dict(de="die Anpassung", article="die", gender="die", plural="die Anpassungen",
        pluralRuleNote="اسم مؤنث على -ung (die! -ung مؤنثة دائماً!) جمعه -en: die Anpassungen.",
        ar=["التعديل (التكيّف)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["anpassen"], kollocation=("eine Anpassung machen", "يجري تعديلاً", "machen"),
        sample=("Die Anpassung ist gut.", "التعديل جيد.")),
    "lernziel": dict(de="das Lernziel", article="das", gender="das", plural="die Lernziele",
        pluralRuleNote="مركّب محايد (das! Lern+Ziel على -e) جمعه die Lernziele.",
        ar=["هدف التعلّم"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["lernen", "ziel"], kollocation=("ein Lernziel haben", "يملك هدف تعلّم", "haben"),
        sample=("Das Lernziel ist klar.", "هدف التعلّم واضح.")),
    "lernmethode": dict(de="die Lernmethode", article="die", gender="die", plural="die Lernmethoden",
        pluralRuleNote="مركّبة مؤنثة (die! Lern+Methode على -e) جمعها die Lernmethoden على -n.",
        ar=["طريقة التعلّم"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["lernen", "methode"], kollocation=("die Lernmethode finden", "يجد طريقة التعلّم", "finden"),
        sample=("Die Lernmethode ist gut.", "طريقة التعلّم جيدة.")),
    "lernform": dict(de="die Lernform", article="die", gender="die", plural="die Lernformen",
        pluralRuleNote="مركّبة مؤنثة (die! Lern+Form على -e) جمعها die Lernformen.",
        ar=["شكل التعلّم"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["lernen", "form"], kollocation=("die Lernform haben", "تملك شكل تعلّم", "haben"),
        sample=("Die Lernform ist neu.", "شكل التعلّم جديد.")),
    "reflexion": dict(de="die Reflexion", article="die", gender="die", plural="die Reflexionen",
        pluralRuleNote="اسم مؤنث على -ion (die! -ion مؤنثة دائماً!) جمعه -en: die Reflexionen — قرض لاتيني.",
        ar=["التأمّل (التفكير في الأداء)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["reflektieren"], kollocation=("die Reflexion machen", "يجري تأملاً", "machen"),
        sample=("Die Reflexion ist wichtig.", "التأمّل مهم.")),
    "ueberpruefung": dict(de="die Überprüfung", article="die", gender="die", plural="die Überprüfungen",
        pluralRuleNote="مركّبة مؤنثة (die! Über+Prüfung على -ung!) جمعها die Überprüfungen.",
        ar=["الفحص (التحقق)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["ueberpruefen"], kollocation=("die Überprüfung machen", "يجري فحصاً", "machen"),
        sample=("Die Überprüfung ist fertig.", "الفحص جاهز.")),
    "kompetenz": dict(de="die Kompetenz", article="die", gender="die", plural="die Kompetenzen",
        pluralRuleNote="اسم مؤنث على -enz (die! -enz/-tät مؤنثة دائماً!) جمعه -en: die Kompetenzen.",
        ar=["الكفاءة (القدرة)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["kompetent"], kollocation=("die Kompetenz haben", "تملك كفاءة", "haben"),
        sample=("Die Kompetenz ist groß.", "الكفاءة كبيرة.")),
    "vorlesung": dict(de="die Vorlesung", article="die", gender="die", plural="die Vorlesungen",
        pluralRuleNote="اسم مؤنث على -ung (die! -ung مؤنثة دائماً!) جمعه -en: die Vorlesungen.",
        ar=["المحاضرة (الجامعية)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["vorlesen"], kollocation=("in die Vorlesung gehen", "يذهب إلى المحاضرة", "gehen"),
        sample=("Die Vorlesung ist lang.", "المحاضرة طويلة.")),
    "hausarbeit": dict(de="die Hausarbeit", article="die", gender="die", plural="die Hausarbeiten",
        pluralRuleNote="مركّبة مؤنثة (die! Haus+Arbeit على -t) جمعها die Hausarbeiten على -en.",
        ar=["الورقة (العمل البحثي/المنزلي)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["haus", "arbeit"], kollocation=("die Hausarbeit schreiben", "يكتب الورقة", "schreiben"),
        sample=("Die Hausarbeit ist lang.", "الورقة طويلة.")),
    "anwesenheit": dict(de="die Anwesenheit", article="die", gender="die", plural="die Anwesenheiten",
        pluralRuleNote="اسم مؤنث على -heit (die! -heit مؤنثة دائماً!) جمعه -en: die Anwesenheiten.",
        ar=["الحضور"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["anwesend"], kollocation=("die Anwesenheit zeigen", "يُظهر الحضور", "zeigen"),
        sample=("Die Anwesenheit ist wichtig.", "الحضور مهم.")),
    "lerngruppe": dict(de="die Lerngruppe", article="die", gender="die", plural="die Lerngruppen",
        pluralRuleNote="مركّبة مؤنثة (die! Lern+Gruppe على -e) جمعها die Lerngruppen على -n.",
        ar=["مجموعة التعلّم"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["lernen", "gruppe"], kollocation=("die Lerngruppe haben", "تملك مجموعة تعلّم", "haben"),
        sample=("Die Lerngruppe ist groß.", "مجموعة التعلّم كبيرة.")),
    "lernpartner": dict(de="der Lernpartner", article="der", gender="der", plural="die Lernpartner",
        pluralRuleNote="مركّب مذكّر (der! Lern+Partner) جمعه بلا تغيير: die Lernpartner.",
        ar=["زميل التعلّم"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["lernen", "partner"], kollocation=("mit dem Lernpartner üben", "يتمرّن مع زميل التعلّم", "üben"),
        sample=("Der Lernpartner ist nett.", "زميل التعلّم لطيف.")),
    "merkhilfe": dict(de="die Merkhilfe", article="die", gender="die", plural="die Merkhilfen",
        pluralRuleNote="مركّبة مؤنثة (die! Merk+Hilfe على -e) جمعها die Merkhilfen على -n.",
        ar=["وسيلة الحفظ (المساعدة على التذكّر)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["merken", "hilfe"], kollocation=("die Merkhilfe haben", "تملك وسيلة حفظ", "haben"),
        sample=("Die Merkhilfe ist gut.", "وسيلة الحفظ جيدة.")),
    "zielsetzung": dict(de="die Zielsetzung", article="die", gender="die", plural="die Zielsetzungen",
        pluralRuleNote="مركّبة مؤنثة (die! Ziel+Setzung على -ung!) جمعها die Zielsetzungen.",
        ar=["تحديد الأهداف"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["ziel", "setzen"], kollocation=("die Zielsetzung machen", "يجري تحديد أهداف", "machen"),
        sample=("Die Zielsetzung ist klar.", "تحديد الأهداف واضح.")),
    "anforderung": dict(de="die Anforderung", article="die", gender="die", plural="die Anforderungen",
        pluralRuleNote="اسم مؤنث على -ung (die! -ung مؤنثة دائماً!) جمعه -en: die Anforderungen.",
        ar=["المتطلب (الشرط)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["anfordern"], kollocation=("die Anforderung kennen", "يتعرّف على المتطلبات", "kennen"),
        sample=("Die Anforderung ist hoch.", "المتطلب مرتفع.")),
    "schulung": dict(de="die Schulung", article="die", gender="die", plural="die Schulungen",
        pluralRuleNote="اسم مؤنث على -ung (die! -ung مؤنثة دائماً!) جمعه -en: die Schulungen.",
        ar=["التدريب (الدورة)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["schulen"], kollocation=("die Schulung machen", "يجري تدريباً", "machen"),
        sample=("Die Schulung ist lang.", "التدريب طويل.")),
}

DAYS = {
    "b2-u9-d1": dict(inter=["schaetzung", "quote", "ausdrucksweise"], words=["lernstrategie", "selbstbeobachtung", "anpassung"],
        slug="die-lernstrategie", title_de="Die Lernstrategie", title_ar="استراتيجية التعلّم",
        line1=("lena", "Die Lernstrategie ist klar: die Selbstbeobachtung ist wichtig und die Anpassung ist gut!", "يوم التعلّم الذاتي"),
        lines_rest=[
            ("yusuf", "Was ist eine Lernstrategie?", "استفسار"),
            ("lena", "Eine Lernstrategie ist ein Plan für das Lernen.", "تعريف"),
            ("yusuf", "Und die Selbstbeobachtung?", "استفسار"),
            ("lena", "Bei der Selbstbeobachtung schaust du auf dein Lernen.", "تفسير"),
            ("yusuf", "Und die Anpassung?", "استفسار"),
            ("lena", "Die Anpassung heißt: du änderst, was nicht gut geht.", "مبدأ"),
            ("yusuf", "Gut. Ich beobachte mich heute.", "إغلاق")],
        ziel_ar="اليوم الأول: استراتيجية التعلّم وملاحظة الذات والتعديل!",
        canDo=["يصف استراتيجية التعلّم! (die Lernstrategie!)", "يصف ملاحظة الذات والتعديل! (die Selbstbeobachtung! die Anpassung!)"],
        warmup=["schaetzung", "quote"],
        pretest=[("«استراتيجية التعلّم واضحة.»؟", "lernstrategie"), ("«ملاحظة الذات مهمة.»؟", "selbstbeobachtung")],
        task_goal_de="Lernstrategie, Selbstbeobachtung, Anpassung: Wir lernen zusammen!",
        task_goal_ar="اليوم الأول من الوحدة 9! (الاستراتيجية! الملاحظة! التعديل!)",
        task_sit_de="Lernstrategie, Selbstbeobachtung, Anpassung — zusammen lernen.",
        task_sit_ar="استراتيجية! ملاحظة! تعديل! — نتعلّم معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Lernstrategie (die! مركّبة!) وdie Selbstbeobachtung (die! -ung!) وdie Anpassung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Lernstrategie haben! die Selbstbeobachtung machen!"],
        gap_extra=[("Die ___ ist gut.", "Schätzung"), ("Die ___ ist hoch.", "Quote"), ("Die ___ ist klar.", "Ausdrucksweise")],
        hunt_extra=[("~~das Lernstrategie ist klar.~~", "Die Lernstrategie ist klar.", "die Lernstrategie (die! مركّبة على Strategie!) لا das Lernstrategie!"),
            ("~~der Anpassung ist gut.~~", "Die Anpassung ist gut.", "die Anpassung (die! -ung مؤنثة دائماً!) لا der Anpassung!")],
        speak_extra=["schaetzung", "quote", "ausdrucksweise"],
        warn=[("das Lernstrategie!", "~~das Lernstrategie ist klar.~~", "die Lernstrategie!", "Die Lernstrategie ist klar.", "___ Lernstrategie ist klar.", "die",
               "الألمانية: die Lernstrategie (die! مركّبة على Strategie!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Selbstbeobachtung!", "~~der Selbstbeobachtung ist wichtig.~~", "die Selbstbeobachtung!", "Die Selbstbeobachtung ist wichtig.", "___ Selbstbeobachtung ist wichtig.", "die",
               "الألمانية: die Selbstbeobachtung (die! -ung مؤنثة دائماً!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
              ("der Anpassung!", "~~der Anpassung ist gut.~~", "die Anpassung!", "Die Anpassung ist gut.", "___ Anpassung ist gut.", "die",
               "العربية: «التعديل» مذكّر! والألمانية: die Anpassung (die! -ung!) (خريطة التداخل 10-ي!)")]),
    "b2-u9-d2": dict(inter=["statistik", "prognose", "tendenz"], words=["lernziel", "lernmethode", "lernform"],
        slug="das-lernziel", title_de="Das Lernziel", title_ar="هدف التعلّم",
        line1=("mueller", "Das Lernziel ist klar: die Lernmethode ist gut und die Lernform ist neu!", "يوم الأهداف"),
        lines_rest=[
            ("yusuf", "Was ist ein Lernziel?", "استفسار"),
            ("mueller", "Ein Lernziel sagt, was du lernen willst.", "تعريف"),
            ("yusuf", "Und die Lernmethode?", "استفسار"),
            ("mueller", "Die Lernmethode zeigt, wie du am besten lernst.", "تفسير"),
            ("yusuf", "Und die Lernform?", "استفسار"),
            ("mueller", "Die Lernform ist zum Beispiel allein oder in der Gruppe.", "مبدأ"),
            ("yusuf", "Gut. Ich setze mir ein Ziel.", "إغلاق")],
        ziel_ar="اليوم الثاني: هدف التعلّم وطريقة التعلّم وشكل التعلّم!",
        canDo=["يحدّد هدف التعلّم! (das Lernziel!)", "يصف الطريقة والشكل! (die Lernmethode! die Lernform!)"],
        warmup=["statistik", "prognose"],
        pretest=[("«هدف التعلّم واضح.»؟", "lernziel"), ("«طريقة التعلّم جيدة.»؟", "lernmethode")],
        task_goal_de="Lernziel, Lernmethode, Lernform: Wir finden den Weg!",
        task_goal_ar="اليوم الثاني من الوحدة 9! (الهدف! الطريقة! الشكل!)",
        task_sit_de="Lernziel, Lernmethode, Lernform — zusammen suchen.",
        task_sit_ar="هدف! طريقة! شكل! — نبحث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "das Lernziel (das! محايد!) وdie Lernmethode (die! على -e!) وdie Lernform (die! مركّبة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: ein Lernziel haben! die Lernmethode finden!"],
        gap_extra=[("Die ___ ist wichtig.", "Statistik"), ("Die ___ ist klar.", "Prognose"), ("Die ___ ist gut.", "Tendenz")],
        hunt_extra=[("~~die Lernziel ist klar.~~", "Das Lernziel ist klar.", "das Lernziel (das! محايد!) لا die Lernziel!"),
            ("~~das Lernmethode ist gut.~~", "Die Lernmethode ist gut.", "die Lernmethode (die! على -e!) لا das Lernmethode!")],
        speak_extra=["statistik", "prognose", "tendenz"],
        warn=[("die Lernziel!", "~~die Lernziel ist klar.~~", "das Lernziel!", "Das Lernziel ist klar.", "___ Lernziel ist klar.", "das",
               "العربية: «الهدف» مذكّر! والألمانية: das Lernziel (محايد!) — die Lernziel خطأ! (خريطة التداخل 10-ي!)"),
              ("das Lernmethode!", "~~das Lernmethode ist gut.~~", "die Lernmethode!", "Die Lernmethode ist gut.", "___ Lernmethode ist gut.", "die",
               "الألمانية: die Lernmethode (die! مركّبة على Methode!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Lernform!", "~~der Lernform ist neu.~~", "die Lernform!", "Die Lernform ist neu.", "___ Lernform ist neu.", "die",
               "الألمانية: die Lernform (die! مركّبة على Form!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u9-d3": dict(inter=["wissen", "kenntnis", "fachwissen"], words=["reflexion", "ueberpruefung", "kompetenz"],
        slug="die-reflexion", title_de="Die Reflexion", title_ar="التأمّل",
        line1=("lena", "Die Reflexion ist wichtig: die Überprüfung ist fertig und die Kompetenz ist groß!", "يوم التقييم"),
        lines_rest=[
            ("yusuf", "Was ist die Reflexion?", "استفسار"),
            ("lena", "Die Reflexion heißt: du denkst über dein Lernen nach.", "تعريف"),
            ("yusuf", "Und die Überprüfung?", "استفسار"),
            ("lena", "Die Überprüfung zeigt, ob alles stimmt.", "تفسير"),
            ("yusuf", "Und die Kompetenz?", "استفسار"),
            ("lena", "Die Kompetenz ist eine Fähigkeit, die du gut kannst.", "مبدأ"),
            ("yusuf", "Gut. Ich denke über meine Arbeit nach.", "إغلاق")],
        ziel_ar="اليوم الثالث: التأمّل والفحص والكفاءة!",
        canDo=["يصف التأمّل! (die Reflexion!)", "يصف الفحص والكفاءة! (die Überprüfung! die Kompetenz!)"],
        warmup=["wissen", "kenntnis"],
        pretest=[("«التأمّل مهم.»؟", "reflexion"), ("«الفحص جاهز.»؟", "ueberpruefung")],
        task_goal_de="Reflexion, Überprüfung, Kompetenz: Wir sprechen zusammen!",
        task_goal_ar="اليوم الثالث من الوحدة 9! (التأمّل! الفحص! الكفاءة!)",
        task_sit_de="Reflexion, Überprüfung, Kompetenz — zusammen sprechen.",
        task_sit_ar="تأمّل! فحص! كفاءة! — نتحدّث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Reflexion (die! مؤنثة!) وdie Überprüfung (die! -ung!) وdie Kompetenz (die! مؤنثة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Reflexion machen! die Überprüfung machen!"],
        gap_extra=[("Das ___ ist wichtig.", "Wissen"), ("Die ___ ist gut.", "Kenntnis"), ("Das ___ ist groß.", "Fachwissen")],
        hunt_extra=[("~~der Reflexion ist wichtig.~~", "Die Reflexion ist wichtig.", "die Reflexion (die! على -ion!) لا der Reflexion!"),
            ("~~das Überprüfung ist fertig.~~", "Die Überprüfung ist fertig.", "die Überprüfung (die! -ung!) لا das Überprüfung!")],
        speak_extra=["wissen", "kenntnis", "fachwissen"],
        warn=[("der Reflexion!", "~~der Reflexion ist wichtig.~~", "die Reflexion!", "Die Reflexion ist wichtig.", "___ Reflexion ist wichtig.", "die",
               "العربية: «التأمّل» مذكّر! والألمانية: die Reflexion (die! على -ion!) (خريطة التداخل 10-ي!)"),
              ("das Überprüfung!", "~~das Überprüfung ist fertig.~~", "die Überprüfung!", "Die Überprüfung ist fertig.", "___ Überprüfung ist fertig.", "die",
               "الألمانية: die Überprüfung (die! -ung مؤنثة دائماً!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("das Kompetenz!", "~~das Kompetenz ist groß.~~", "die Kompetenz!", "Die Kompetenz ist groß.", "___ Kompetenz ist groß.", "die",
               "الألمانية: die Kompetenz (die! على -enz!) — لا das أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u9-d4": dict(inter=["abschluss", "zeugnis", "pruefung"], words=["vorlesung", "hausarbeit", "anwesenheit"],
        slug="die-vorlesung", title_de="Die Vorlesung", title_ar="المحاضرة",
        line1=("mueller", "Die Vorlesung ist lang: die Hausarbeit ist schwer und die Anwesenheit ist wichtig!", "يوم الدراسة"),
        lines_rest=[
            ("yusuf", "Was ist eine Vorlesung?", "استفسار"),
            ("mueller", "Eine Vorlesung ist eine Lehrveranstaltung an der Uni.", "تعريف"),
            ("yusuf", "Und die Hausarbeit?", "استفسار"),
            ("mueller", "Die Hausarbeit ist ein langer Text für das Studium.", "تفسير"),
            ("yusuf", "Und die Anwesenheit?", "استفسار"),
            ("mueller", "Die Anwesenheit heißt: du bist da und hörst zu.", "مبدأ"),
            ("yusuf", "Gut. Ich gehe in die Vorlesung.", "إغلاق")],
        ziel_ar="اليوم الرابع: المحاضرة والورقة والحضور!",
        canDo=["يصف المحاضرة! (die Vorlesung!)", "يصف الورقة والحضور! (die Hausarbeit! die Anwesenheit!)"],
        warmup=["abschluss", "zeugnis"],
        pretest=[("«المحاضرة طويلة.»؟", "vorlesung"), ("«الحضور مهم.»؟", "anwesenheit")],
        task_goal_de="Vorlesung, Hausarbeit, Anwesenheit: Wir studieren zusammen!",
        task_goal_ar="اليوم الرابع من الوحدة 9! (المحاضرة! الورقة! الحضور!)",
        task_sit_de="Vorlesung, Hausarbeit, Anwesenheit — zusammen studieren.",
        task_sit_ar="محاضرة! ورقة! حضور! — ندرس معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Vorlesung (die! -ung!) وdie Hausarbeit (die! مركّبة!) وdie Anwesenheit (die! على -heit!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: in die Vorlesung gehen! die Hausarbeit schreiben!"],
        gap_extra=[("Der ___ ist gut.", "Abschluss"), ("Das ___ ist wichtig.", "Zeugnis"), ("Die ___ ist schwer.", "Prüfung")],
        hunt_extra=[("~~das Vorlesung ist lang.~~", "Die Vorlesung ist lang.", "die Vorlesung (die! -ung!) لا das Vorlesung!"),
            ("~~der Anwesenheit ist wichtig.~~", "Die Anwesenheit ist wichtig.", "die Anwesenheit (die! على -heit!) لا der Anwesenheit!")],
        speak_extra=["abschluss", "zeugnis", "pruefung"],
        warn=[("das Vorlesung!", "~~das Vorlesung ist lang.~~", "die Vorlesung!", "Die Vorlesung ist lang.", "___ Vorlesung ist lang.", "die",
               "العربية: «المحاضرة» مذكّر! والألمانية: die Vorlesung (die! -ung!) (خريطة التداخل 10-ي!)"),
              ("der Hausarbeit!", "~~der Hausarbeit ist schwer.~~", "die Hausarbeit!", "Die Hausarbeit ist schwer.", "___ Hausarbeit ist schwer.", "die",
               "العربية: «العمل» مذكّر! والألمانية: die Hausarbeit (die! مركّبة على Arbeit!) (خريطة التداخل 10-ي!)"),
              ("der Anwesenheit!", "~~der Anwesenheit ist wichtig.~~", "die Anwesenheit!", "Die Anwesenheit ist wichtig.", "___ Anwesenheit ist wichtig.", "die",
               "الألمانية: die Anwesenheit (die! على -heit!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u9-d5": dict(inter=["kurs", "klasse", "partner"], words=["lerngruppe", "lernpartner", "merkhilfe"],
        slug="die-lerngruppe", title_de="Die Lerngruppe", title_ar="مجموعة التعلّم",
        line1=("lena", "Die Lerngruppe ist groß: der Lernpartner ist nett und die Merkhilfe ist gut!", "يوم المجموعة"),
        lines_rest=[
            ("yusuf", "Was ist eine Lerngruppe?", "استفسار"),
            ("lena", "Eine Lerngruppe lernt zusammen für ein Ziel.", "تعريف"),
            ("yusuf", "Und der Lernpartner?", "استفسار"),
            ("lena", "Der Lernpartner ist der Mensch, mit dem du übst.", "تفسير"),
            ("yusuf", "Und die Merkhilfe?", "استفسار"),
            ("lena", "Eine Merkhilfe macht das Behalten leichter.", "مبدأ"),
            ("yusuf", "Gut. Ich suche einen Lernpartner.", "إغلاق")],
        ziel_ar="اليوم الخامس: مجموعة التعلّم وزميل التعلّم ووسيلة الحفظ!",
        canDo=["يصف مجموعة التعلّم! (die Lerngruppe!)", "يصف زميل التعلّم ووسيلة الحفظ! (der Lernpartner! die Merkhilfe!)"],
        warmup=["kurs", "klasse"],
        pretest=[("«مجموعة التعلّم كبيرة.»؟", "lerngruppe"), ("«وسيلة الحفظ جيدة.»؟", "merkhilfe")],
        task_goal_de="Lerngruppe, Lernpartner, Merkhilfe: Wir helfen uns!",
        task_goal_ar="اليوم الخامس من الوحدة 9! (المجموعة! الزميل! الحفظ!)",
        task_sit_de="Lerngruppe, Lernpartner, Merkhilfe — zusammen üben.",
        task_sit_ar="مجموعة! زميل! حفظ! — نتمرّن معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Lerngruppe (die! مركّبة!) وder Lernpartner (der! مركّب!) وdie Merkhilfe (die! مركّبة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Lerngruppe haben! mit dem Lernpartner üben!"],
        gap_extra=[("Der ___ ist gut.", "Kurs"), ("Die ___ ist groß.", "Klasse"), ("Der ___ ist nett.", "Partner")],
        hunt_extra=[("~~das Lerngruppe ist groß.~~", "Die Lerngruppe ist groß.", "die Lerngruppe (die! مركّبة على Gruppe!) لا das Lerngruppe!"),
            ("~~die Lernpartner ist nett.~~", "Der Lernpartner ist nett.", "der Lernpartner (der! مركّب مذكّر!) لا die Lernpartner!")],
        speak_extra=["kurs", "klasse", "partner"],
        warn=[("das Lerngruppe!", "~~das Lerngruppe ist groß.~~", "die Lerngruppe!", "Die Lerngruppe ist groß.", "___ Lerngruppe ist groß.", "die",
               "الألمانية: die Lerngruppe (die! مركّبة على Gruppe!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("die Lernpartner!", "~~die Lernpartner ist nett.~~", "der Lernpartner!", "Der Lernpartner ist nett.", "___ Lernpartner ist nett.", "der",
               "الألمانية: der Lernpartner (der! مركّب مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("das Merkhilfe!", "~~das Merkhilfe ist gut.~~", "die Merkhilfe!", "Die Merkhilfe ist gut.", "___ Merkhilfe ist gut.", "die",
               "العربية: «الوسيلة» مؤنثة! والألمانية: die Merkhilfe (die! مركّبة على Hilfe!) (خريطة التداخل 10-ي!)")]),
    "b2-u9-d6": dict(inter=["zeitplan", "disziplin", "konzentration"], words=["zielsetzung", "anforderung", "schulung"],
        slug="die-zielsetzung", title_de="Die Zielsetzung", title_ar="تحديد الأهداف",
        line1=("mueller", "Die Zielsetzung ist klar: die Anforderung ist hoch und die Schulung ist lang!", "يوم التخطيط"),
        lines_rest=[
            ("yusuf", "Was ist die Zielsetzung?", "استفسار"),
            ("mueller", "Die Zielsetzung macht aus Wünschen klare Ziele.", "تعريف"),
            ("yusuf", "Und die Anforderung?", "استفسار"),
            ("mueller", "Die Anforderung sagt, was du können musst.", "تفسير"),
            ("yusuf", "Und die Schulung?", "استفسار"),
            ("mueller", "In der Schulung lernst du neue Fähigkeiten.", "مبدأ"),
            ("yusuf", "Gut. Ich mache einen Plan für morgen.", "إغلاق")],
        ziel_ar="اليوم السادس: تحديد الأهداف والمتطلبات والتدريب!",
        canDo=["يصف تحديد الأهداف! (die Zielsetzung!)", "يصف المتطلبات والتدريب! (die Anforderung! die Schulung!)"],
        warmup=["zeitplan", "disziplin"],
        pretest=[("«تحديد الأهداف واضح.»؟", "zielsetzung"), ("«المتطلب مرتفع.»؟", "anforderung")],
        task_goal_de="Zielsetzung, Anforderung, Schulung: Wir machen einen Plan!",
        task_goal_ar="اليوم السادس من الوحدة 9! (الأهداف! المتطلبات! التدريب!)",
        task_sit_de="Zielsetzung, Anforderung, Schulung — zusammen planen.",
        task_sit_ar="أهداف! متطلبات! تدريب! — نخطّط معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Zielsetzung (die! -ung!) وdie Anforderung (die! -ung!) وdie Schulung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Zielsetzung machen! die Anforderung kennen!"],
        gap_extra=[("Der ___ ist wichtig.", "Zeitplan"), ("Die ___ ist gut.", "Disziplin"), ("Die ___ ist groß.", "Konzentration")],
        hunt_extra=[("~~der Zielsetzung ist klar.~~", "Die Zielsetzung ist klar.", "die Zielsetzung (die! -ung!) لا der Zielsetzung!"),
            ("~~das Anforderung ist hoch.~~", "Die Anforderung ist hoch.", "die Anforderung (die! -ung!) لا das Anforderung!")],
        speak_extra=["zeitplan", "disziplin", "konzentration"],
        warn=[("der Zielsetzung!", "~~der Zielsetzung ist klar.~~", "die Zielsetzung!", "Die Zielsetzung ist klar.", "___ Zielsetzung ist klar.", "die",
               "العربية: «التحديد» مذكّر! والألمانية: die Zielsetzung (die! -ung!) (خريطة التداخل 10-ي!)"),
              ("das Anforderung!", "~~das Anforderung ist hoch.~~", "die Anforderung!", "Die Anforderung ist hoch.", "___ Anforderung ist hoch.", "die",
               "الألمانية: die Anforderung (die! -ung مؤنثة دائماً!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Schulung!", "~~der Schulung ist lang.~~", "die Schulung!", "Die Schulung ist lang.", "___ Schulung ist lang.", "die",
               "العربية: «التدريب» مذكّر! والألمانية: die Schulung (die! -ung!) (خريطة التداخل 10-ي!)")]),
}

UNIT_NAME = "الوحدة 9 (التعليم والتعلم!)"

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
        doc["unit"] = 9
        doc["goetheList"] = []
        doc["thema"] = "Bildung & Lernen"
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
                {"id": f"b2u9d{lid[-1]}-l{i+1}", "speaker": sp, "text": tx, "direction": dr}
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
        d["unit"] = 9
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
            "storySentenceIds": [f"story-b2-u9-s{d['day']}"],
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
        m = re.search(re.escape(form) + r"\w*", sample)
        q = sample[:m.start()] + "___" + sample[m.end():] if m else f"{de} ___"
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
            "id": f"story-b2-u9-s{d}", "lessonId": lid,
            "scriptId": f"{lid}-{v['slug']}", "lineId": f"b2u9d{d}-l1",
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
                phrases.append({"de": kol[0], "whyAr": f"المفردة الثابتة ليوم {lid}! (D598)"})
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
    print("B2-U9 generated. Next: npx tsx tools/dialogue-splitter.ts --all")
