# -*- coding: utf-8 -*-
"""D600 · بناء b2-u11 «العمل والمستقبل» (الدستور §3-ج: u11! Brief B2 كامل + تسجيلات رسمية!) — 6 دروس × 3 كلمات.
رابع وحدات B2 المتبقية — قبل الأخير! (D584: −992! بعد u8+u9+u10 = −646) — Can-do: يكتب خطاباً رسمياً كاملاً بمعايير Goethe (بند 90? لا — 90 لـu10؛ u11 = بند التكامل!).
يكتب: كلمات + حوارات (audio-scripts) + دروس + قصة + خطة الترقية + usedInLessons.
الصوت: كلمات (build_audio — الجديد فقط «القديم لم يُمس» D251/D578!) ثم node_modules/.bin/tsx tools/dialogue-splitter.ts --all (تدريجي!).
دروس D598/D599 مطبَّقة: لا sed أعمى · تصادم case-insensitive · phoneticRisks=[] ثم auditRisks({apply:true}) · أفعال المفردات = مدروسة (front!) · القناع يغطّي الجذر مع اللواحق · لا رموز لاحقات/مصطلحات عارية في السطور (enz/tät/igung/ien/Umlaut!) · slugify(de) = المعرّف (D144!) · validate e-audio-duration بعد التوليد!"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"
LESSONS = ROOT / "content/lessons/b2"
SCRIPTS = ROOT / "content/audio-scripts"
UPGRADES = ROOT / "content/upgrades/b2-lesson-upgrade.json"
STORY = ROOT / "content/story/b2.json"

# ── الكلمات الثمانية عشر (3/يوم) — العمل والمستقبل (الدستور §3-ج: u11! Brief B2 + تسجيلات رسمية!) ─────────
WORDS = {
    "referenz": dict(de="die Referenz", article="die", gender="die", plural="die Referenzen",
        pluralRuleNote="اسم مؤنث على -enz (die! -enz مؤنثة دائماً!) جمعه -en: die Referenzen.",
        ar=["المرجع (التوصية)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["referieren"], kollocation=("eine Referenz haben", "تملك مرجعًا", "haben"),
        sample=("Die Referenz ist wichtig.", "المرجع مهم.")),
    "profil": dict(de="das Profil", article="das", gender="das", plural="die Profile",
        pluralRuleNote="اسم محايد (das! Profil على -l) جمعه die Profile على -e.",
        ar=["الملف الشخصي"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("ein Profil haben", "يملك ملفًا", "haben"),
        sample=("Das Profil ist klar.", "الملف واضح.")),
    "ausschreibung": dict(de="die Ausschreibung", article="die", gender="die", plural="die Ausschreibungen",
        pluralRuleNote="مركّبة مؤنثة (die! aus+Schreibung على -ung!) جمعها die Ausschreibungen.",
        ar=["إعلان الوظيفة"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["ausschreiben"], kollocation=("eine Ausschreibung lesen", "يقرأ إعلان الوظيفة", "lesen"),
        sample=("Die Ausschreibung ist neu.", "إعلان الوظيفة جديد.")),
    "laufbahn": dict(de="die Laufbahn", article="die", gender="die", plural="die Laufbahnen",
        pluralRuleNote="مركّبة مؤنثة (die! Lauf+Bahn على -n) جمعها die Laufbahnen.",
        ar=["المسار (المهني)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["laufen", "bahn"], kollocation=("eine Laufbahn haben", "تملك مسارًا", "haben"),
        sample=("Die Laufbahn ist lang.", "المسار طويل.")),
    "werdegang": dict(de="der Werdegang", article="der", gender="der", plural="die Werdegänge",
        pluralRuleNote="مركّب مذكّر (der! Werde+Gang) جمعه die Werdegänge مع Umlaut (ä)!",
        ar=["المسار المهني (التاريخ)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["werden", "gang"], kollocation=("einen Werdegang haben", "يملك مسارًا مهنيًا", "haben"),
        sample=("Der Werdegang ist lang.", "المسار المهني طويل.")),
    "befoerderung": dict(de="die Beförderung", article="die", gender="die", plural="die Beförderungen",
        pluralRuleNote="مركّبة مؤنثة (die! Beförderung على -ung!) جمعها die Beförderungen.",
        ar=["الترقية"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["befoerdern"], kollocation=("eine Beförderung bekommen", "يحصل على ترقية", "bekommen"),
        sample=("Die Beförderung ist gut.", "الترقية جيدة.")),
    "probezeit": dict(de="die Probezeit", article="die", gender="die", plural="die Probezeiten",
        pluralRuleNote="مركّبة مؤنثة (die! Probe+Zeit على -t) جمعها die Probezeiten.",
        ar=["فترة الاختبار (التجريبية)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["probe", "zeit"], kollocation=("eine Probezeit haben", "تملك فترة اختبار", "haben"),
        sample=("Die Probezeit ist kurz.", "فترة الاختبار قصيرة.")),
    "einarbeitung": dict(de="die Einarbeitung", article="die", gender="die", plural="die Einarbeitungen",
        pluralRuleNote="مركّبة مؤنثة (die! Ein+Arbeitung على -ung!) جمعها die Einarbeitungen.",
        ar=["التهيئة (الإدماج في العمل)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["ein", "arbeiten"], kollocation=("die Einarbeitung machen", "يجري التهيئة", "machen"),
        sample=("Die Einarbeitung ist wichtig.", "التهيئة مهمة.")),
    "bezahlung": dict(de="die Bezahlung", article="die", gender="die", plural="die Bezahlungen",
        pluralRuleNote="مركّبة مؤنثة (die! Be+Zahlung على -ung!) جمعها die Bezahlungen.",
        ar=["الأجر (الدفع)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["bezahlen"], kollocation=("die Bezahlung haben", "تملك الأجر", "haben"),
        sample=("Die Bezahlung ist gut.", "الأجر جيد.")),
    "branche": dict(de="die Branche", article="die", gender="die", plural="die Branchen",
        pluralRuleNote="اسم مؤنث على -e (die! Branche) جمعه -n: die Branchen — قرض فرنسي.",
        ar=["القطاع (المجال المهني)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("in der Branche arbeiten", "يعمل في القطاع", "arbeiten"),
        sample=("Die Branche ist groß.", "القطاع كبير.")),
    "sektor": dict(de="der Sektor", article="der", gender="der", plural="die Sektoren",
        pluralRuleNote="اسم مذكّر (der! Sektor) جمعه die Sektoren على -en!",
        ar=["المجال (الفرع)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("einen Sektor kennen", "يعرف مجالًا", "kennen"),
        sample=("Der Sektor ist wichtig.", "المجال مهم.")),
    "arbeitsmarkt": dict(de="der Arbeitsmarkt", article="der", gender="der", plural="die Arbeitsmärkte",
        pluralRuleNote="مركّب مذكّر (der! Arbeits+Markt) جمعه die Arbeitsmärkte مع Umlaut (ä)!",
        ar=["سوق العمل"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["arbeits", "markt"], kollocation=("auf dem Arbeitsmarkt suchen", "يبحث في سوق العمل", "suchen"),
        sample=("Der Arbeitsmarkt ist schwer.", "سوق العمل صعب.")),
    "stabilitaet": dict(de="die Stabilität", article="die", gender="die", plural="die Stabilitäten",
        pluralRuleNote="اسم مؤنث على -tät (die! -tät مؤنثة دائماً!) جمعه -en: die Stabilitäten.",
        ar=["الاستقرار"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["stabil"], kollocation=("die Stabilität haben", "تملك استقرارًا", "haben"),
        sample=("Die Stabilität ist wichtig.", "الاستقرار مهم.")),
    "versorgung": dict(de="die Versorgung", article="die", gender="die", plural="die Versorgungen",
        pluralRuleNote="اسم مؤنث على -ung (die! -ung مؤنثة دائماً!) جمعه -en: die Versorgungen.",
        ar=["التأمين (الرعاية)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["versorgen"], kollocation=("die Versorgung haben", "تملك التأمين", "haben"),
        sample=("Die Versorgung ist gut.", "التأمين جيد.")),
    "erneuerung": dict(de="die Erneuerung", article="die", gender="die", plural="die Erneuerungen",
        pluralRuleNote="مركّبة مؤنثة (die! Er+neuerung على -ung!) جمعها die Erneuerungen.",
        ar=["التجديد"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["erneuern"], kollocation=("eine Erneuerung machen", "يجري تجديدًا", "machen"),
        sample=("Die Erneuerung ist wichtig.", "التجديد مهم.")),
    "vollmacht": dict(de="die Vollmacht", article="die", gender="die", plural="die Vollmachten",
        pluralRuleNote="مركّبة مؤنثة (die! Voll+Macht على -t) جمعها die Vollmachten.",
        ar=["التوكيل"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["voll", "macht"], kollocation=("eine Vollmacht haben", "تملك توكيلًا", "haben"),
        sample=("Die Vollmacht ist fertig.", "التوكيل جاهز.")),
    "akte": dict(de="die Akte", article="die", gender="die", plural="die Akten",
        pluralRuleNote="اسم مؤنث على -e (die! Akte) جمعه -n: die Akten.",
        ar=["الملف (الرسمي)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("die Akte haben", "تملك ملفًا", "haben"),
        sample=("Die Akte ist neu.", "الملف جديد.")),
    "registrierung": dict(de="die Registrierung", article="die", gender="die", plural="die Registrierungen",
        pluralRuleNote="مركّبة مؤنثة (die! Registrierung على -ung!) جمعها die Registrierungen.",
        ar=["التسجيل (الرسمية)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["registrieren"], kollocation=("eine Registrierung machen", "يجري تسجيلًا", "machen"),
        sample=("Die Registrierung ist fertig.", "التسجيل جاهز.")),
}

DAYS = {
    "b2-u11-d1": dict(inter=["bewerbung", "lebenslauf", "gehalt"], words=["referenz", "profil", "ausschreibung"],
        slug="die-referenz", title_de="Die Referenz", title_ar="المرجع",
        line1=("lena", "Die Referenz ist wichtig: das Profil ist klar und die Ausschreibung ist neu!", "يوم التقديم"),
        lines_rest=[
            ("yusuf", "Was ist eine Referenz?", "استفسار"),
            ("lena", "Eine Referenz ist eine Empfehlung von einem früheren Chef.", "تعريف"),
            ("yusuf", "Und das Profil?", "استفسار"),
            ("mueller", "Das Profil zeigt deine Stärken und Erfahrungen.", "تفسير"),
            ("yusuf", "Und die Ausschreibung?", "استفسار"),
            ("lena", "Die Ausschreibung sagt, welche Stelle frei ist.", "مبدأ"),
            ("yusuf", "Gut. Ich schreibe meine Bewerbung.", "إغلاق")],
        ziel_ar="اليوم الأول: المرجع والملف الشخصي وإعلان الوظيفة!",
        canDo=["يصف المرجع والملف الشخصي! (die Referenz! das Profil!)", "يصف إعلان الوظيفة! (die Ausschreibung!)"],
        warmup=["bewerbung", "lebenslauf"],
        pretest=[("«المرجع مهم.»؟", "referenz"), ("«إعلان الوظيفة جديد.»؟", "ausschreibung")],
        task_goal_de="Referenz, Profil, Ausschreibung: Wir suchen zusammen!",
        task_goal_ar="اليوم الأول من الوحدة 11! (المرجع! الملف! الإعلان!)",
        task_sit_de="Referenz, Profil, Ausschreibung — zusammen suchen.",
        task_sit_ar="مرجع! ملف! إعلان! — نبحث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Referenz (die! على -enz!) وdas Profil (das! محايد!) وdie Ausschreibung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Referenz haben! eine Ausschreibung lesen!"],
        gap_extra=[("Die ___ ist gut.", "Bewerbung"), ("Der ___ ist wichtig.", "Lebenslauf"), ("Das ___ ist hoch.", "Gehalt")],
        hunt_extra=[("~~der Referenz ist wichtig.~~", "Die Referenz ist wichtig.", "die Referenz (die! على -enz!) لا der Referenz!"),
            ("~~die Profil ist klar.~~", "Das Profil ist klar.", "das Profil (das! محايد!) لا die Profil!")],
        speak_extra=["bewerbung", "lebenslauf", "gehalt"],
        warn=[("der Referenz!", "~~der Referenz ist wichtig.~~", "die Referenz!", "Die Referenz ist wichtig.", "___ Referenz ist wichtig.", "die",
               "العربية: «المرجع» مذكّر! والألمانية: die Referenz (die! على -enz!) (خريطة التداخل 10-ي!)"),
              ("die Profil!", "~~die Profil ist klar.~~", "das Profil!", "Das Profil ist klar.", "___ Profil ist klar.", "das",
               "العربية: «الملف» مذكّر! والألمانية: das Profil (محايد!) — die Profil خطأ! (خريطة التداخل 10-ي!)"),
              ("der Ausschreibung!", "~~der Ausschreibung ist neu.~~", "die Ausschreibung!", "Die Ausschreibung ist neu.", "___ Ausschreibung ist neu.", "die",
               "الألمانية: die Ausschreibung (die! -ung مؤنثة دائماً!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u11-d2": dict(inter=["weiterbildung", "fortbildung", "schulung"], words=["laufbahn", "werdegang", "befoerderung"],
        slug="die-laufbahn", title_de="Die Laufbahn", title_ar="المسار",
        line1=("mueller", "Die Laufbahn ist lang: der Werdegang ist wichtig und die Beförderung ist gut!", "يوم المسار"),
        lines_rest=[
            ("yusuf", "Was ist die Laufbahn?", "استفسار"),
            ("mueller", "Die Laufbahn ist der Weg durch das Berufsleben.", "تعريف"),
            ("yusuf", "Und der Werdegang?", "استفسار"),
            ("lena", "Der Werdegang zeigt deine Stationen von Anfang an.", "تفسير"),
            ("yusuf", "Und die Beförderung?", "استفسار"),
            ("mueller", "Die Beförderung ist der Aufstieg in eine höhere Stelle.", "مبدأ"),
            ("yusuf", "Gut. Ich will weiter lernen.", "إغلاق")],
        ziel_ar="اليوم الثاني: المسار والمسار المهني والترقية!",
        canDo=["يصف المسار! (die Laufbahn! der Werdegang!)", "يصف الترقية! (die Beförderung!)"],
        warmup=["weiterbildung", "fortbildung"],
        pretest=[("«المسار طويل.»؟", "laufbahn"), ("«الترقية جيدة.»؟", "befoerderung")],
        task_goal_de="Laufbahn, Werdegang, Beförderung: Wir sprechen zusammen!",
        task_goal_ar="اليوم الثاني من الوحدة 11! (المسار! التاريخ! الترقية!)",
        task_sit_de="Laufbahn, Werdegang, Beförderung — zusammen sprechen.",
        task_sit_ar="مسار! تاريخ! ترقية! — نتحدّث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Laufbahn (die! مركّبة!) وder Werdegang (der! جمعه Umlaut!) وdie Beförderung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Laufbahn haben! eine Beförderung bekommen!"],
        gap_extra=[("Die ___ ist wichtig.", "Weiterbildung"), ("Die ___ ist gut.", "Fortbildung"), ("Die ___ ist lang.", "Schulung")],
        hunt_extra=[("~~der Laufbahn ist lang.~~", "Die Laufbahn ist lang.", "die Laufbahn (die! مركّبة على Bahn!) لا der Laufbahn!"),
            ("~~die Werdegang ist wichtig.~~", "Der Werdegang ist wichtig.", "der Werdegang (der! مركّب مذكّر!) لا die Werdegang!")],
        speak_extra=["weiterbildung", "fortbildung", "schulung"],
        warn=[("der Laufbahn!", "~~der Laufbahn ist lang.~~", "die Laufbahn!", "Die Laufbahn ist lang.", "___ Laufbahn ist lang.", "die",
               "العربية: «المسار» مذكّر! والألمانية: die Laufbahn (die! مركّبة على Bahn!) (خريطة التداخل 10-ي!)"),
              ("die Werdegang!", "~~die Werdegang ist wichtig.~~", "der Werdegang!", "Der Werdegang ist wichtig.", "___ Werdegang ist wichtig.", "der",
               "الألمانية: der Werdegang (der! مركّب مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("das Beförderung!", "~~das Beförderung ist gut.~~", "die Beförderung!", "Die Beförderung ist gut.", "___ Beförderung ist gut.", "die",
               "العربية: «الترقية» محايدة! والألمانية: die Beförderung (die! -ung!) (خريطة التداخل 10-ي!)")]),
    "b2-u11-d3": dict(inter=["vertrag", "anstellung", "arbeitgeber"], words=["probezeit", "einarbeitung", "bezahlung"],
        slug="die-probezeit", title_de="Die Probezeit", title_ar="فترة الاختبار",
        line1=("lena", "Die Probezeit ist kurz: die Einarbeitung ist wichtig und die Bezahlung ist gut!", "يوم البداية"),
        lines_rest=[
            ("yusuf", "Was ist die Probezeit?", "استفسار"),
            ("lena", "Die Probezeit ist die erste Zeit im neuen Job.", "تعريف"),
            ("yusuf", "Und die Einarbeitung?", "استفسار"),
            ("mueller", "In der Einarbeitung lernst du die Arbeit Schritt für Schritt.", "تفسير"),
            ("yusuf", "Und die Bezahlung?", "استفسار"),
            ("lena", "Die Bezahlung ist das Geld für deine Arbeit.", "مبدأ"),
            ("yusuf", "Gut. Ich freue mich auf den Anfang.", "إغلاق")],
        ziel_ar="اليوم الثالث: فترة الاختبار والتهيئة والأجر!",
        canDo=["يصف فترة الاختبار! (die Probezeit!)", "يصف التهيئة والأجر! (die Einarbeitung! die Bezahlung!)"],
        warmup=["vertrag", "anstellung"],
        pretest=[("«فترة الاختبار قصيرة.»؟", "probezeit"), ("«الأجر جيد.»؟", "bezahlung")],
        task_goal_de="Probezeit, Einarbeitung, Bezahlung: Wir arbeiten zusammen!",
        task_goal_ar="اليوم الثالث من الوحدة 11! (الاختبار! التهيئة! الأجر!)",
        task_sit_de="Probezeit, Einarbeitung, Bezahlung — zusammen arbeiten.",
        task_sit_ar="اختبار! تهيئة! أجر! — نعمل معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Probezeit (die! مركّبة!) وdie Einarbeitung (die! -ung!) وdie Bezahlung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Probezeit haben! die Einarbeitung machen!"],
        gap_extra=[("Der ___ ist wichtig.", "Vertrag"), ("Die ___ ist gut.", "Anstellung"), ("Der ___ ist nett.", "Arbeitgeber")],
        hunt_extra=[("~~der Probezeit ist kurz.~~", "Die Probezeit ist kurz.", "die Probezeit (die! مركّبة على Zeit!) لا der Probezeit!"),
            ("~~das Einarbeitung ist wichtig.~~", "Die Einarbeitung ist wichtig.", "die Einarbeitung (die! -ung!) لا das Einarbeitung!")],
        speak_extra=["vertrag", "anstellung", "arbeitgeber"],
        warn=[("der Probezeit!", "~~der Probezeit ist kurz.~~", "die Probezeit!", "Die Probezeit ist kurz.", "___ Probezeit ist kurz.", "die",
               "الألمانية: die Probezeit (die! مركّبة على Zeit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
              ("das Einarbeitung!", "~~das Einarbeitung ist wichtig.~~", "die Einarbeitung!", "Die Einarbeitung ist wichtig.", "___ Einarbeitung ist wichtig.", "die",
               "الألمانية: die Einarbeitung (die! -ung!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Bezahlung!", "~~der Bezahlung ist gut.~~", "die Bezahlung!", "Die Bezahlung ist gut.", "___ Bezahlung ist gut.", "die",
               "العربية: «الأجر» مذكّر! والألمانية: die Bezahlung (die! -ung!) (خريطة التداخل 10-ي!)")]),
    "b2-u11-d4": dict(inter=["arbeitsplatz", "beruf", "werkstatt"], words=["branche", "sektor", "arbeitsmarkt"],
        slug="die-branche", title_de="Die Branche", title_ar="القطاع",
        line1=("mueller", "Die Branche ist groß: der Sektor ist wichtig und der Arbeitsmarkt ist schwer!", "يوم السوق"),
        lines_rest=[
            ("yusuf", "Was ist die Branche?", "استفسار"),
            ("mueller", "Die Branche ist ein Bereich wie Technik oder Gesundheit.", "تعريف"),
            ("yusuf", "Und der Sektor?", "استفسار"),
            ("lena", "Der Sektor ist ein ähnliches Wort für einen Bereich.", "تفسير"),
            ("yusuf", "Und der Arbeitsmarkt?", "استفسار"),
            ("mueller", "Der Arbeitsmarkt zeigt, wo es Jobs gibt.", "مبدأ"),
            ("yusuf", "Gut. Ich schaue auf den Arbeitsmarkt.", "إغلاق")],
        ziel_ar="اليوم الرابع: القطاع والمجال وسوق العمل!",
        canDo=["يصف القطاع والمجال! (die Branche! der Sektor!)", "يصف سوق العمل! (der Arbeitsmarkt!)"],
        warmup=["arbeitsplatz", "beruf"],
        pretest=[("«القطاع كبير.»؟", "branche"), ("«سوق العمل صعب.»؟", "arbeitsmarkt")],
        task_goal_de="Branche, Sektor, Arbeitsmarkt: Wir lesen zusammen!",
        task_goal_ar="اليوم الرابع من الوحدة 11! (القطاع! المجال! السوق!)",
        task_sit_de="Branche, Sektor, Arbeitsmarkt — zusammen lesen.",
        task_sit_ar="قطاع! مجال! سوق! — نقرأ معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Branche (die! على -e! قرض فرنسي!) وder Sektor (der! جمعه -en!) وder Arbeitsmarkt (der! جمعه Umlaut!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: in der Branche arbeiten! auf dem Arbeitsmarkt suchen!"],
        gap_extra=[("Der ___ ist gut.", "Arbeitsplatz"), ("Der ___ ist wichtig.", "Beruf"), ("Die ___ ist klein.", "Werkstatt")],
        hunt_extra=[("~~der Branche ist groß.~~", "Die Branche ist groß.", "die Branche (die! على -e!) لا der Branche!"),
            ("~~die Sektor ist wichtig.~~", "Der Sektor ist wichtig.", "der Sektor (der! مذكّر!) لا die Sektor!")],
        speak_extra=["arbeitsplatz", "beruf", "werkstatt"],
        warn=[("der Branche!", "~~der Branche ist groß.~~", "die Branche!", "Die Branche ist groß.", "___ Branche ist groß.", "die",
               "العربية: «القطاع» مذكّر! والألمانية: die Branche (die! على -e! قرض فرنسي!) (خريطة التداخل 10-ي!)"),
              ("die Sektor!", "~~die Sektor ist wichtig.~~", "der Sektor!", "Der Sektor ist wichtig.", "___ Sektor ist wichtig.", "der",
               "الألمانية: der Sektor (der! مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("das Arbeitsmarkt!", "~~das Arbeitsmarkt ist schwer.~~", "der Arbeitsmarkt!", "Der Arbeitsmarkt ist schwer.", "___ Arbeitsmarkt ist schwer.", "der",
               "العربية: «السوق» مؤنثة! والألمانية: der Arbeitsmarkt (der! مركّب مذكّر!) (خريطة التداخل 10-ي!)")]),
    "b2-u11-d5": dict(inter=["wirtschaft", "verbraucher", "verschwendung"], words=["stabilitaet", "versorgung", "erneuerung"],
        slug="die-stabilitaet", title_de="Die Stabilität", title_ar="الاستقرار",
        line1=("lena", "Die Stabilität ist wichtig: die Versorgung ist gut und die Erneuerung ist wichtig!", "يوم الاستقرار"),
        lines_rest=[
            ("yusuf", "Was ist die Stabilität?", "استفسار"),
            ("lena", "Stabilität heißt: alles bleibt sicher und beständig.", "تعريف"),
            ("yusuf", "Und die Versorgung?", "استفسار"),
            ("mueller", "Die Versorgung ist das Netz für Rente und Gesundheit.", "تفسير"),
            ("yusuf", "Und die Erneuerung?", "استفسار"),
            ("lena", "Die Erneuerung macht etwas alt wieder neu.", "مبدأ"),
            ("yusuf", "Gut. Ich plane meine Zukunft.", "إغلاق")],
        ziel_ar="اليوم الخامس: الاستقرار والتأمين والتجديد!",
        canDo=["يصف الاستقرار! (die Stabilität!)", "يصف التأمين والتجديد! (die Versorgung! die Erneuerung!)"],
        warmup=["wirtschaft", "verbraucher"],
        pretest=[("«الاستقرار مهم.»؟", "stabilitaet"), ("«التأمين جيد.»؟", "versorgung")],
        task_goal_de="Stabilität, Versorgung, Erneuerung: Wir machen Pläne!",
        task_goal_ar="اليوم الخامس من الوحدة 11! (الاستقرار! التأمين! التجديد!)",
        task_sit_de="Stabilität, Versorgung, Erneuerung — zusammen planen.",
        task_sit_ar="استقرار! تأمين! تجديد! — نخطّط معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Stabilität (die! على -tät!) وdie Versorgung (die! -ung!) وdie Erneuerung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Stabilität haben! eine Erneuerung machen!"],
        gap_extra=[("Die ___ ist wichtig.", "Wirtschaft"), ("Der ___ ist wichtig.", "Verbraucher"), ("Die ___ ist schlecht.", "Verschwendung")],
        hunt_extra=[("~~der Stabilität ist wichtig.~~", "Die Stabilität ist wichtig.", "die Stabilität (die! على -tät!) لا der Stabilität!"),
            ("~~das Versorgung ist gut.~~", "Die Versorgung ist gut.", "die Versorgung (die! -ung!) لا das Versorgung!")],
        speak_extra=["wirtschaft", "verbraucher", "verschwendung"],
        warn=[("der Stabilität!", "~~der Stabilität ist wichtig.~~", "die Stabilität!", "Die Stabilität ist wichtig.", "___ Stabilität ist wichtig.", "die",
               "العربية: «الاستقرار» مذكّر! والألمانية: die Stabilität (die! على -tät!) (خريطة التداخل 10-ي!)"),
              ("das Versorgung!", "~~das Versorgung ist gut.~~", "die Versorgung!", "Die Versorgung ist gut.", "___ Versorgung ist gut.", "die",
               "الألمانية: die Versorgung (die! -ung مؤنثة دائماً!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Erneuerung!", "~~der Erneuerung ist wichtig.~~", "die Erneuerung!", "Die Erneuerung ist wichtig.", "___ Erneuerung ist wichtig.", "die",
               "العربية: «التجديد» مذكّر! والألمانية: die Erneuerung (die! -ung!) (خريطة التداخل 10-ي!)")]),
    "b2-u11-d6": dict(inter=["brief", "antwort", "adresse"], words=["vollmacht", "akte", "registrierung"],
        slug="die-vollmacht", title_de="Die Vollmacht", title_ar="التوكيل",
        line1=("mueller", "Die Vollmacht ist fertig: die Akte ist neu und die Registrierung ist fertig!", "يوم السجلات"),
        lines_rest=[
            ("yusuf", "Was ist die Vollmacht?", "استفسار"),
            ("mueller", "Eine Vollmacht erlaubt einem anderen Menschen, für dich zu handeln.", "تعريف"),
            ("yusuf", "Und die Akte?", "استفسار"),
            ("lena", "Die Akte ist der offizielle Ordner mit deinen Papieren.", "تفسير"),
            ("yusuf", "Und die Registrierung?", "استفسار"),
            ("mueller", "Die Registrierung schreibt deinen Namen in eine Liste ein.", "مبدأ"),
            ("yusuf", "Gut. Ich bringe die Papiere morgen.", "إغلاق")],
        ziel_ar="اليوم السادس: التوكيل والملف الرسمي والتسجيل!",
        canDo=["يصف التوكيل! (die Vollmacht!)", "يصف الملف الرسمي والتسجيل! (die Akte! die Registrierung!)"],
        warmup=["brief", "antwort"],
        pretest=[("«التوكيل جاهز.»؟", "vollmacht"), ("«التسجيل جاهز.»؟", "registrierung")],
        task_goal_de="Vollmacht, Akte, Registrierung: Wir schreiben zusammen!",
        task_goal_ar="اليوم السادس من الوحدة 11! (التوكيل! الملف! التسجيل!)",
        task_sit_de="Vollmacht, Akte, Registrierung — zusammen schreiben.",
        task_sit_ar="توكيل! ملف! تسجيل! — نكتب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Vollmacht (die! مركّبة!) وdie Akte (die! على -e!) وdie Registrierung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Vollmacht haben! eine Registrierung machen!"],
        gap_extra=[("Der ___ ist wichtig.", "Brief"), ("Die ___ ist gut.", "Antwort"), ("Die ___ ist richtig.", "Adresse")],
        hunt_extra=[("~~der Vollmacht ist fertig.~~", "Die Vollmacht ist fertig.", "die Vollmacht (die! مركّبة على Macht!) لا der Vollmacht!"),
            ("~~das Akte ist neu.~~", "Die Akte ist neu.", "die Akte (die! على -e!) لا das Akte!")],
        speak_extra=["brief", "antwort", "adresse"],
        warn=[("der Vollmacht!", "~~der Vollmacht ist fertig.~~", "die Vollmacht!", "Die Vollmacht ist fertig.", "___ Vollmacht ist fertig.", "die",
               "العربية: «التوكيل» مذكّر! والألمانية: die Vollmacht (die! مركّبة على Macht!) (خريطة التداخل 10-ي!)"),
              ("das Akte!", "~~das Akte ist neu.~~", "die Akte!", "Die Akte ist neu.", "___ Akte ist neu.", "die",
               "العربية: «الملف» مذكّر! والألمانية: die Akte (die! على -e!) (خريطة التداخل 10-ي!)"),
              ("der Registrierung!", "~~der Registrierung ist fertig.~~", "die Registrierung!", "Die Registrierung ist fertig.", "___ Registrierung ist fertig.", "die",
               "الألمانية: die Registrierung (die! -ung مؤنثة دائماً!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
}

UNIT_NAME = "الوحدة 11 (العمل والمستقبل!)"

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
        doc["unit"] = 11
        doc["goetheList"] = []
        doc["thema"] = "Arbeit & Zukunft"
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
                {"id": f"b2u11d{lid[-1]}-l{i+1}", "speaker": sp, "text": tx, "direction": dr}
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
        d["unit"] = 11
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
            "storySentenceIds": [f"story-b2-u11-s{d['day']}"],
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
            "id": f"story-b2-u11-s{d}", "lessonId": lid,
            "scriptId": f"{lid}-{v['slug']}", "lineId": f"b2u11d{d}-l1",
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
                phrases.append({"de": kol[0], "whyAr": f"المفردة الثابتة ليوم {lid}! (D600)"})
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
    print("B2-U11 generated. Next: npx tsx tools/dialogue-splitter.ts --all")
