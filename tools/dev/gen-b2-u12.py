# -*- coding: utf-8 -*-
"""D601 · بناء b2-u12 «تركيز الامتحان» (الدستور §3-ج: u12! توليف + توقيت 100% + معادلة الجاهزية!) — 6 دروس × 3 كلمات.
الأخيرة في B2! (D584: −992! بعد u8–u11 = −682!) — Can-do: يجتاز محاكاة B2 كاملة بالتوقيت الحقيقي! الوحدة 12 = تكتمل B2!
يكتب: كلمات + حوارات (audio-scripts) + دروس + قصة + خطة الترقية + usedInLessons.
الصوت: كلمات (build_audio — الجديد فقط «القديم لم يُمس» D251/D578!) ثم node_modules/.bin/tsx tools/dialogue-splitter.ts --all (تدريجي!).
دروس D598/D599/D600 مطبَّقة: لا sed أعمى · تصادم case-insensitive · phoneticRisks=[] ثم auditRisks({apply:true}) · أفعال المفردات = مدروسة (front!) · القناع يغطّي الجذر مع اللواحق · لا رموز لاحقات/مصطلحات عارية في السطور (enz/tät/igung/ien/ion/schaft/keit/Umlaut!) · slugify(de) = المعرّف (D144!) · validate e-audio-duration بعد التوليد!"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"
LESSONS = ROOT / "content/lessons/b2"
SCRIPTS = ROOT / "content/audio-scripts"
UPGRADES = ROOT / "content/upgrades/b2-lesson-upgrade.json"
STORY = ROOT / "content/story/b2.json"

# ── الكلمات الثمانية عشر (3/يوم) — تركيز الامتحان (الدستور §3-ج: u12! توليف + توقيت 100% + معادلة الجاهزية!) ─────────
WORDS = {
    "fokus": dict(de="der Fokus", article="der", gender="der", plural="die Fokusse",
        pluralRuleNote="اسم مذكّر لاتيني (der! Fokus على -us) جمعه die Fokusse.",
        ar=["التركيز"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("den Fokus finden", "يجد التركيز", "finden"),
        sample=("Der Fokus ist wichtig.", "التركيز مهم.")),
    "ablenkung": dict(de="die Ablenkung", article="die", gender="die", plural="die Ablenkungen",
        pluralRuleNote="مركّبة مؤنثة (die! Ablenkung على -ung!) جمعها die Ablenkungen.",
        ar=["التشتت (الإلهاء)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["ablenken"], kollocation=("eine Ablenkung haben", "يملك تشتتًا", "haben"),
        sample=("Die Ablenkung ist schlecht.", "التشتت سيء.")),
    "wachsamkeit": dict(de="die Wachsamkeit", article="die", gender="die", plural="die Wachsamkeiten",
        pluralRuleNote="مركّبة مؤنثة (die! Wachsamkeit على -keit!) جمعها die Wachsamkeiten (نادرة!).",
        ar=["اليقظة"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["wachsam"], kollocation=("die Wachsamkeit haben", "تملك اليقظة", "haben"),
        sample=("Die Wachsamkeit ist wichtig.", "اليقظة مهمة.")),
    "aufregung": dict(de="die Aufregung", article="die", gender="die", plural="die Aufregungen",
        pluralRuleNote="مركّبة مؤنثة (die! Aufregung على -ung!) جمعها die Aufregungen.",
        ar=["الانفعال (القلق)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["aufregen"], kollocation=("die Aufregung haben", "يملك انفعالًا", "haben"),
        sample=("Die Aufregung ist groß.", "الانفعال كبير.")),
    "stille": dict(de="die Stille", article="die", gender="die", plural="die Stillen",
        pluralRuleNote="اسم مؤنث على -e (die! Stille) جمعه die Stillen (نادر! أدبي!).",
        ar=["الصمت (الهدوء)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["still"], kollocation=("die Stille haben", "يملك الصمت", "haben"),
        sample=("In der Stille ist Ruhe.", "في الصمت راحة.")),
    "beharrlichkeit": dict(de="die Beharrlichkeit", article="die", gender="die", plural="die Beharrlichkeiten",
        pluralRuleNote="مركّبة مؤنثة (die! Beharrlichkeit على -keit!) جمعها die Beharrlichkeiten (نادرة!).",
        ar=["المثابرة"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["beharren"], kollocation=("die Beharrlichkeit haben", "تملك المثابرة", "haben"),
        sample=("Die Beharrlichkeit ist wichtig.", "المثابرة مهمة.")),
    "bereitschaft": dict(de="die Bereitschaft", article="die", gender="die", plural="die Bereitschaften",
        pluralRuleNote="مركّبة مؤنثة (die! Bereitschaft على -schaft!) جمعها die Bereitschaften.",
        ar=["الاستعداد (الجاهزية)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["bereit"], kollocation=("die Bereitschaft zeigen", "يُظهر الاستعداد", "zeigen"),
        sample=("Die Bereitschaft ist wichtig.", "الاستعداد مهم.")),
    "selbstbewusstsein": dict(de="das Selbstbewusstsein", article="das", gender="das", plural="die Selbstbewusstseine",
        pluralRuleNote="مركّب محايد (das! Selbst+Bewusstsein) جمعه die Selbstbewusstseine (نادر!).",
        ar=["الثقة بالنفس"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["selbstbewusst"], kollocation=("das Selbstbewusstsein haben", "يملك الثقة بالنفس", "haben"),
        sample=("Das Selbstbewusstsein ist wichtig.", "الثقة بالنفس مهمة.")),
    "sorgfalt": dict(de="die Sorgfalt", article="die", gender="die", plural="die Sorgfalten",
        pluralRuleNote="مركّبة مؤنثة (die! Sorgfalt على -t) جمعها die Sorgfalten (نادرة!).",
        ar=["العناية (الدقّة)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["sorgfaeltig"], kollocation=("mit Sorgfalt arbeiten", "يعمل بعناية", "arbeiten"),
        sample=("Die Sorgfalt ist wichtig.", "العناية مهمة.")),
    "simulation": dict(de="die Simulation", article="die", gender="die", plural="die Simulationen",
        pluralRuleNote="اسم مؤنث على -ion (die! -ion مؤنثة دائماً!) جمعه -en: die Simulationen.",
        ar=["المحاكاة"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["simulieren"], kollocation=("eine Simulation machen", "يجري محاكاة", "machen"),
        sample=("Die Simulation ist realistisch.", "المحاكاة واقعية.")),
    "probepruefung": dict(de="die Probeprüfung", article="die", gender="die", plural="die Probeprüfungen",
        pluralRuleNote="مركّبة مؤنثة (die! Probe+Prüfung على -ung!) جمعها die Probeprüfungen.",
        ar=["الامتحان التجريبي"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["probe", "pruefung"], kollocation=("eine Probeprüfung machen", "يجري امتحانًا تجريبيًا", "machen"),
        sample=("Die Probeprüfung ist morgen.", "الامتحان التجريبي غدًا.")),
    "musterklausur": dict(de="die Musterklausur", article="die", gender="die", plural="die Musterklausuren",
        pluralRuleNote="مركّبة مؤنثة (die! Muster+Klausur على -ur) جمعها die Musterklausuren.",
        ar=["الورقة النموذجية (الامتحان النموذجي)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["muster", "klausur"], kollocation=("eine Musterklausur lesen", "يقرأ ورقة نموذجية", "lesen"),
        sample=("Die Musterklausur ist lang.", "الورقة النموذجية طويلة.")),
    "tempo": dict(de="das Tempo", article="das", gender="das", plural="die Tempi",
        pluralRuleNote="اسم محايد لاتيني/إيطالي (das! Tempo) جمعه die Tempi (إيطالي!).",
        ar=["السرعة (الوتيرة)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("das Tempo haben", "يملك السرعة", "haben"),
        sample=("Das Tempo ist hoch.", "السرعة عالية.")),
    "rhythmus": dict(de="der Rhythmus", article="der", gender="der", plural="die Rhythmen",
        pluralRuleNote="اسم مذكّر لاتيني (der! Rhythmus على -us) جمعه die Rhythmen.",
        ar=["الإيقاع"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("einen Rhythmus haben", "يملك إيقاعًا", "haben"),
        sample=("Der Rhythmus ist gut.", "الإيقاع جيد.")),
    "takt": dict(de="der Takt", article="der", gender="der", plural="die Takte",
        pluralRuleNote="اسم مذكّر (der! Takt) جمعه die Takte.",
        ar=["النبض (الإيقاع الثابت)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("im Takt bleiben", "يبقى في الإيقاع", "bleiben"),
        sample=("Der Takt ist gleich.", "الإيقاع ثابت.")),
    "pruefungstag": dict(de="der Prüfungstag", article="der", gender="der", plural="die Prüfungstage",
        pluralRuleNote="مركّب مذكّر (der! Prüfungs+Tag) جمعه die Prüfungstage.",
        ar=["يوم الامتحان"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["pruefung", "tag"], kollocation=("den Prüfungstag haben", "يملك يوم الامتحان", "haben"),
        sample=("Der Prüfungstag ist morgen.", "يوم الامتحان غدًا.")),
    "klausur": dict(de="die Klausur", article="die", gender="die", plural="die Klausuren",
        pluralRuleNote="اسم مؤنث (die! Klausur على -ur) جمعه die Klausuren.",
        ar=["الامتحان المكتوب (الورقة)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("die Klausur schreiben", "يكتب الورقة", "schreiben"),
        sample=("Die Klausur ist schwer.", "الورقة صعبة.")),
    "wertung": dict(de="die Wertung", article="die", gender="die", plural="die Wertungen",
        pluralRuleNote="مركّبة مؤنثة (die! Wertung على -ung!) جمعها die Wertungen.",
        ar=["التقييم (التنقيط)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["werten"], kollocation=("die Wertung bekommen", "يحصل على التقييم", "bekommen"),
        sample=("Die Wertung ist fair.", "التقييم عادل.")),
}

DAYS = {
    "b2-u12-d1": dict(inter=["konzentration", "kopf", "zeit"], words=["fokus", "ablenkung", "wachsamkeit"],
        slug="der-fokus", title_de="Der Fokus", title_ar="التركيز",
        line1=("mueller", "Der Fokus ist wichtig: die Ablenkung ist schlecht und die Wachsamkeit ist wichtig!", "يوم التركيز"),
        lines_rest=[
            ("yusuf", "Was ist der Fokus?", "استفسار"),
            ("mueller", "Der Fokus richtet deine Gedanken auf eine Sache.", "تعريف"),
            ("yusuf", "Und die Ablenkung?", "استفسار"),
            ("lena", "Die Ablenkung zieht deine Gedanken weg.", "تفسير"),
            ("yusuf", "Und die Wachsamkeit?", "استفسار"),
            ("mueller", "Wachsamkeit heißt: du achtest auf jedes Detail.", "مبدأ"),
            ("yusuf", "Gut. Ich konzentriere mich.", "إغلاق")],
        ziel_ar="اليوم الأول: التركيز والتشتت واليقظة!",
        canDo=["يصف التركيز والتشتت! (der Fokus! die Ablenkung!)", "يصف اليقظة! (die Wachsamkeit!)"],
        warmup=["konzentration", "kopf"],
        pretest=[("«التركيز مهم.»؟", "fokus"), ("«اليقظة مهمة.»؟", "wachsamkeit")],
        task_goal_de="Fokus, Ablenkung, Wachsamkeit: Wir achten zusammen!",
        task_goal_ar="اليوم الأول من الوحدة 12 (الأخيرة!)! (التركيز! التشتت! اليقظة!)",
        task_sit_de="Fokus, Ablenkung, Wachsamkeit — zusammen achten.",
        task_sit_ar="تركيز! تشتت! يقظة! — ننتبه معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "der Fokus (مذكّر! والجمع Fokusse!) وdie Ablenkung (مؤنثة! والجمع Ablenkungen!) وdie Wachsamkeit (مؤنثة! والجمع Wachsamkeiten!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: den Fokus finden! eine Ablenkung haben!"],
        gap_extra=[("Die ___ ist wichtig.", "Konzentration"), ("Der ___ ist wichtig.", "Kopf"), ("Die ___ ist kurz.", "Zeit")],
        hunt_extra=[("~~der Ablenkung ist schlecht.~~", "Die Ablenkung ist schlecht.", "die Ablenkung (die! مركّبة على -ung!) لا der Ablenkung!"),
            ("~~die Fokus ist wichtig.~~", "Der Fokus ist wichtig.", "der Fokus (der! مذكّر لاتيني!) لا die Fokus!")],
        speak_extra=["konzentration", "kopf", "zeit"],
        warn=[("der Ablenkung!", "~~der Ablenkung ist schlecht.~~", "die Ablenkung!", "Die Ablenkung ist schlecht.", "___ Ablenkung ist schlecht.", "die",
               "العربية: «التشتت» مذكّر! والألمانية: die Ablenkung (die! مركّبة!) (خريطة التداخل 10-ي!)"),
              ("die Fokus!", "~~die Fokus ist wichtig.~~", "der Fokus!", "Der Fokus ist wichtig.", "___ Fokus ist wichtig.", "der",
               "الألمانية: der Fokus (der! لاتيني مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("das Wachsamkeit!", "~~das Wachsamkeit ist wichtig.~~", "die Wachsamkeit!", "Die Wachsamkeit ist wichtig.", "___ Wachsamkeit ist wichtig.", "die",
               "العربية: «اليقظة» محايدة! والألمانية: die Wachsamkeit (die! مؤنثة!) (خريطة التداخل 10-ي!)")]),
    "b2-u12-d2": dict(inter=["geduld", "mut", "angst"], words=["aufregung", "stille", "beharrlichkeit"],
        slug="die-aufregung", title_de="Die Aufregung", title_ar="الانفعال",
        line1=("lena", "Die Aufregung ist groß: die Stille ist gut und die Beharrlichkeit ist wichtig!", "يوم الطمأنينة"),
        lines_rest=[
            ("yusuf", "Was ist die Aufregung?", "استفسار"),
            ("lena", "Aufregung ist das starke Gefühl vor einem wichtigen Tag.", "تعريف"),
            ("yusuf", "Und die Stille?", "استفسار"),
            ("mueller", "Die Stille beruhigt deine Gedanken.", "تفسير"),
            ("yusuf", "Und die Beharrlichkeit?", "استفسار"),
            ("lena", "Beharrlichkeit heißt: du gibst nicht auf.", "مبدأ"),
            ("yusuf", "Gut. Ich bleibe ruhig.", "إغلاق")],
        ziel_ar="اليوم الثاني: الانفعال والصمت والمثابرة!",
        canDo=["يصف الانفعال والصمت! (die Aufregung! die Stille!)", "يصف المثابرة! (die Beharrlichkeit!)"],
        warmup=["geduld", "mut"],
        pretest=[("«الانفعال كبير.»؟", "aufregung"), ("«المثابرة مهمة.»؟", "beharrlichkeit")],
        task_goal_de="Aufregung, Stille, Beharrlichkeit: Wir bleiben zusammen!",
        task_goal_ar="اليوم الثاني من الوحدة 12! (الانفعال! الصمت! المثابرة!)",
        task_sit_de="Aufregung, Stille, Beharrlichkeit — zusammen bleiben.",
        task_sit_ar="انفعال! صمت! مثابرة! — نبقى معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Aufregung (مؤنثة! والجمع Aufregungen!) وdie Stille (مؤنثة! والجمع Stillen نادر!) وdie Beharrlichkeit (مؤنثة! والجمع Beharrlichkeiten!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Aufregung haben! die Beharrlichkeit haben!"],
        gap_extra=[("Die ___ ist wichtig.", "Geduld"), ("Der ___ ist groß.", "Mut"), ("Die ___ ist schlecht.", "Angst")],
        hunt_extra=[("~~der Aufregung ist groß.~~", "Die Aufregung ist groß.", "die Aufregung (die! مركّبة على -ung!) لا der Aufregung!"),
            ("~~das Stille ist gut.~~", "Die Stille ist gut.", "die Stille (die! مؤنثة!) لا das Stille!")],
        speak_extra=["geduld", "mut", "angst"],
        warn=[("der Aufregung!", "~~der Aufregung ist groß.~~", "die Aufregung!", "Die Aufregung ist groß.", "___ Aufregung ist groß.", "die",
               "العربية: «الانفعال» مذكّر! والألمانية: die Aufregung (die! مركّبة!) (خريطة التداخل 10-ي!)"),
              ("das Stille!", "~~das Stille ist gut.~~", "die Stille!", "Die Stille ist gut.", "___ Stille ist gut.", "die",
               "الألمانية: die Stille (die! مؤنثة على -e!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Beharrlichkeit!", "~~der Beharrlichkeit ist wichtig.~~", "die Beharrlichkeit!", "Die Beharrlichkeit ist wichtig.", "___ Beharrlichkeit ist wichtig.", "die",
               "العربية: «المثابرة» مذكّرة! والألمانية: die Beharrlichkeit (die! مؤنثة!) (خريطة التداخل 10-ي!)")]),
    "b2-u12-d3": dict(inter=["erfahrung", "uebung", "sicherheit"], words=["bereitschaft", "selbstbewusstsein", "sorgfalt"],
        slug="die-bereitschaft", title_de="Die Bereitschaft", title_ar="الاستعداد",
        line1=("mueller", "Die Bereitschaft ist wichtig: das Selbstbewusstsein ist gut und die Sorgfalt ist wichtig!", "يوم الجاهزية"),
        lines_rest=[
            ("yusuf", "Was ist die Bereitschaft?", "استفسار"),
            ("mueller", "Bereitschaft heißt: du bist ganz vorbereitet.", "تعريف"),
            ("yusuf", "Und das Selbstbewusstsein?", "استفسار"),
            ("lena", "Selbstbewusstsein ist der Glaube an deine Fähigkeiten.", "تفسير"),
            ("yusuf", "Und die Sorgfalt?", "استفسار"),
            ("mueller", "Sorgfalt macht deine Arbeit genau und richtig.", "مبدأ"),
            ("yusuf", "Gut. Ich bin bereit.", "إغلاق")],
        ziel_ar="اليوم الثالث: الاستعداد والثقة بالنفس والعناية!",
        canDo=["يصف الاستعداد! (die Bereitschaft!)", "يصف الثقة والعناية! (das Selbstbewusstsein! die Sorgfalt!)"],
        warmup=["erfahrung", "uebung"],
        pretest=[("«الاستعداد مهم.»؟", "bereitschaft"), ("«الثقة بالنفس مهمة.»؟", "selbstbewusstsein")],
        task_goal_de="Bereitschaft, Selbstbewusstsein, Sorgfalt: Wir arbeiten zusammen!",
        task_goal_ar="اليوم الثالث من الوحدة 12! (الاستعداد! الثقة! العناية!)",
        task_sit_de="Bereitschaft, Selbstbewusstsein, Sorgfalt — zusammen arbeiten.",
        task_sit_ar="استعداد! ثقة! عناية! — نعمل معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Bereitschaft (مؤنثة! والجمع Bereitschaften!) وdas Selbstbewusstsein (محايد! والجمع Selbstbewusstseine نادر!) وdie Sorgfalt (مؤنثة! والجمع Sorgfalten نادر!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Bereitschaft zeigen! mit Sorgfalt arbeiten!"],
        gap_extra=[("Die ___ ist wichtig.", "Erfahrung"), ("Die ___ ist gut.", "Übung"), ("Die ___ ist wichtig.", "Sicherheit")],
        hunt_extra=[("~~der Bereitschaft ist wichtig.~~", "Die Bereitschaft ist wichtig.", "die Bereitschaft (die! مركّبة على -schaft!) لا der Bereitschaft!"),
            ("~~die Selbstbewusstsein ist gut.~~", "Das Selbstbewusstsein ist gut.", "das Selbstbewusstsein (محايد! مركّب!) لا die Selbstbewusstsein!")],
        speak_extra=["erfahrung", "uebung", "sicherheit"],
        warn=[("der Bereitschaft!", "~~der Bereitschaft ist wichtig.~~", "die Bereitschaft!", "Die Bereitschaft ist wichtig.", "___ Bereitschaft ist wichtig.", "die",
               "الألمانية: die Bereitschaft (die! مركّبة على -schaft!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
              ("die Selbstbewusstsein!", "~~die Selbstbewusstsein ist gut.~~", "das Selbstbewusstsein!", "Das Selbstbewusstsein ist gut.", "___ Selbstbewusstsein ist gut.", "das",
               "الألمانية: das Selbstbewusstsein (محايد! Selbst+Bewusstsein!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("der Sorgfalt!", "~~der Sorgfalt ist wichtig.~~", "die Sorgfalt!", "Die Sorgfalt ist wichtig.", "___ Sorgfalt ist wichtig.", "die",
               "العربية: «العناية» مذكّرة! والألمانية: die Sorgfalt (die! مؤنثة!) (خريطة التداخل 10-ي!)")]),
    "b2-u12-d4": dict(inter=["pruefung", "aufgabe", "heft"], words=["simulation", "probepruefung", "musterklausur"],
        slug="die-simulation", title_de="Die Simulation", title_ar="المحاكاة",
        line1=("lena", "Die Simulation ist realistisch: die Probeprüfung ist morgen und die Musterklausur ist lang!", "يوم المحاكاة"),
        lines_rest=[
            ("yusuf", "Was ist die Simulation?", "استفسار"),
            ("lena", "Die Simulation ist ein echter Probelauf wie im Examen.", "تعريف"),
            ("yusuf", "Und die Probeprüfung?", "استفسار"),
            ("mueller", "Die Probeprüfung ist die echte Übung unter echten Regeln.", "تفسير"),
            ("yusuf", "Und die Musterklausur?", "استفسار"),
            ("lena", "Die Musterklausur zeigt dir die echte Prüfung vorher.", "مبدأ"),
            ("yusuf", "Gut. Ich übe mit der Musterklausur.", "إغلاق")],
        ziel_ar="اليوم الرابع: المحاكاة والامتحان التجريبي والورقة النموذجية!",
        canDo=["يصف المحاكاة! (die Simulation!)", "يصف الامتحان التجريبي والورقة النموذجية! (die Probeprüfung! die Musterklausur!)"],
        warmup=["pruefung", "aufgabe"],
        pretest=[("«المحاكاة واقعية.»؟", "simulation"), ("«الامتحان التجريبي غدًا.»؟", "probepruefung")],
        task_goal_de="Simulation, Probeprüfung, Musterklausur: Wir schreiben zusammen!",
        task_goal_ar="اليوم الرابع من الوحدة 12! (المحاكاة! التجريبي! النموذجية!)",
        task_sit_de="Simulation, Probeprüfung, Musterklausur — zusammen schreiben.",
        task_sit_ar="محاكاة! تجريبي! نموذجية! — نكتب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Simulation (مؤنثة! والجمع Simulationen!) وdie Probeprüfung (مؤنثة! والجمع Probeprüfungen!) وdie Musterklausur (مؤنثة! والجمع Musterklausuren!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Simulation machen! eine Musterklausur lesen!"],
        gap_extra=[("Die ___ ist wichtig.", "Prüfung"), ("Die ___ ist schwer.", "Aufgabe"), ("Das ___ ist neu.", "Heft")],
        hunt_extra=[("~~der Simulation ist realistisch.~~", "Die Simulation ist realistisch.", "die Simulation (die! مؤنثة!) لا der Simulation!"),
            ("~~das Probeprüfung ist morgen.~~", "Die Probeprüfung ist morgen.", "die Probeprüfung (die! مركّبة على -ung!) لا das Probeprüfung!")],
        speak_extra=["pruefung", "aufgabe", "heft"],
        warn=[("der Simulation!", "~~der Simulation ist realistisch.~~", "die Simulation!", "Die Simulation ist realistisch.", "___ Simulation ist realistisch.", "die",
               "العربية: «المحاكاة» مذكّرة! والألمانية: die Simulation (die! مؤنثة!) (خريطة التداخل 10-ي!)"),
              ("das Probeprüfung!", "~~das Probeprüfung ist morgen.~~", "die Probeprüfung!", "Die Probeprüfung ist morgen.", "___ Probeprüfung ist morgen.", "die",
               "الألمانية: die Probeprüfung (die! مركّبة على -ung!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Musterklausur!", "~~der Musterklausur ist lang.~~", "die Musterklausur!", "Die Musterklausur ist lang.", "___ Musterklausur ist lang.", "die",
               "العربية: «الورقة» مذكّرة! والألمانية: die Musterklausur (die! مركّبة!) (خريطة التداخل 10-ي!)")]),
    "b2-u12-d5": dict(inter=["zeit", "minute", "stunde"], words=["tempo", "rhythmus", "takt"],
        slug="das-tempo", title_de="Das Tempo", title_ar="السرعة",
        line1=("mueller", "Das Tempo ist hoch: der Rhythmus ist gut und der Takt ist gleich!", "يوم التوقيت"),
        lines_rest=[
            ("yusuf", "Was ist das Tempo?", "استفسار"),
            ("mueller", "Das Tempo zeigt, wie schnell du arbeitest.", "تعريف"),
            ("yusuf", "Und der Rhythmus?", "استفسار"),
            ("lena", "Der Rhythmus ist die wiederkehrende Ordnung deiner Arbeit.", "تفسير"),
            ("yusuf", "Und der Takt?", "استفسار"),
            ("mueller", "Der Takt ist das gleichmäßige Maß wie ein Metronom.", "مبدأ"),
            ("yusuf", "Gut. Ich halte mein Tempo.", "إغلاق")],
        ziel_ar="اليوم الخامس: السرعة والإيقاع والنبض الثابت!",
        canDo=["يصف السرعة! (das Tempo!)", "يصف الإيقاع الثابت! (der Rhythmus! der Takt!)"],
        warmup=["zeit", "minute"],
        pretest=[("«السرعة عالية.»؟", "tempo"), ("«الإيقاع جيد.»؟", "rhythmus")],
        task_goal_de="Tempo, Rhythmus, Takt: Wir machen zusammen!",
        task_goal_ar="اليوم الخامس من الوحدة 12! (السرعة! الإيقاع! النبض!)",
        task_sit_de="Tempo, Rhythmus, Takt — zusammen machen.",
        task_sit_ar="سرعة! إيقاع! نبض! — نعمل معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "das Tempo (محايد! والجمع Tempi إيطالي!) وder Rhythmus (مذكّر! والجمع Rhythmen!) وder Takt (مذكّر! والجمع Takte!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: das Tempo haben! im Takt bleiben!"],
        gap_extra=[("Die ___ ist kurz.", "Zeit"), ("Die ___ ist kurz.", "Minute"), ("Die ___ ist lang.", "Stunde")],
        hunt_extra=[("~~der Tempo ist hoch.~~", "Das Tempo ist hoch.", "das Tempo (محايد! لاتيني!) لا der Tempo!"),
            ("~~die Rhythmus ist gut.~~", "Der Rhythmus ist gut.", "der Rhythmus (der! مذكّر لاتيني!) لا die Rhythmus!")],
        speak_extra=["zeit", "minute", "stunde"],
        warn=[("der Tempo!", "~~der Tempo ist hoch.~~", "das Tempo!", "Das Tempo ist hoch.", "___ Tempo ist hoch.", "das",
               "العربية: «السرعة» مؤنثة! والألمانية: das Tempo (محايد! لاتيني!) (خريطة التداخل 10-ي!)"),
              ("die Rhythmus!", "~~die Rhythmus ist gut.~~", "der Rhythmus!", "Der Rhythmus ist gut.", "___ Rhythmus ist gut.", "der",
               "الألمانية: der Rhythmus (der! مذكّر لاتيني على -us!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("das Takt!", "~~das Takt ist gleich.~~", "der Takt!", "Der Takt ist gleich.", "___ Takt ist gleich.", "der",
               "العربية: «النبض» محايد! والألمانية: der Takt (der! مذكّر!) (خريطة التداخل 10-ي!)")]),
    "b2-u12-d6": dict(inter=["pruefung", "zeugnis", "zertifikat"], words=["pruefungstag", "klausur", "wertung"],
        slug="der-pruefungstag", title_de="Der Prüfungstag", title_ar="يوم الامتحان",
        line1=("lena", "Der Prüfungstag ist morgen: die Klausur ist schwer und die Wertung ist fair!", "يوم الامتحان"),
        lines_rest=[
            ("yusuf", "Was ist der Prüfungstag?", "استفسار"),
            ("lena", "Der Prüfungstag ist der Tag, an dem alles zählt.", "تعريف"),
            ("yusuf", "Und die Klausur?", "استفسار"),
            ("mueller", "Die Klausur ist die schriftliche Prüfung auf Papier.", "تفسير"),
            ("yusuf", "Und die Wertung?", "استفسار"),
            ("lena", "Die Wertung gibt dir Punkte für deine Arbeit.", "مبدأ"),
            ("yusuf", "Gut. Ich bin bereit für morgen.", "إغلاق")],
        ziel_ar="اليوم السادس: يوم الامتحان والورقة والتقييم!",
        canDo=["يصف يوم الامتحان! (der Prüfungstag!)", "يصف الورقة والتقييم! (die Klausur! die Wertung!)"],
        warmup=["pruefung", "zeugnis"],
        pretest=[("«يوم الامتحان غدًا.»؟", "pruefungstag"), ("«التقييم عادل.»؟", "wertung")],
        task_goal_de="Prüfungstag, Klausur, Wertung: Wir schreiben zusammen!",
        task_goal_ar="اليوم السادس (الأخير!) من الوحدة 12! (يوم الامتحان! الورقة! التقييم!)",
        task_sit_de="Prüfungstag, Klausur, Wertung — zusammen schreiben.",
        task_sit_ar="يوم الامتحان! ورقة! تقييم! — نكتب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "der Prüfungstag (مذكّر! والجمع Prüfungstage!) وdie Klausur (مؤنثة! والجمع Klausuren!) وdie Wertung (مؤنثة! والجمع Wertungen!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Klausur schreiben! die Wertung bekommen!"],
        gap_extra=[("Die ___ ist wichtig.", "Prüfung"), ("Das ___ ist gut.", "Zeugnis"), ("Das ___ ist wichtig.", "Zertifikat")],
        hunt_extra=[("~~die Prüfungstag ist morgen.~~", "Der Prüfungstag ist morgen.", "der Prüfungstag (der! مركّب مذكّر!) لا die Prüfungstag!"),
            ("~~das Klausur ist schwer.~~", "Die Klausur ist schwer.", "die Klausur (die! مؤنثة!) لا das Klausur!")],
        speak_extra=["pruefung", "zeugnis", "zertifikat"],
        warn=[("die Prüfungstag!", "~~die Prüfungstag ist morgen.~~", "der Prüfungstag!", "Der Prüfungstag ist morgen.", "___ Prüfungstag ist morgen.", "der",
               "العربية: «اليوم» مذكّر! والألمانية: der Prüfungstag (der! مركّب على Tag!) (خريطة التداخل 10-ي!)"),
              ("das Klausur!", "~~das Klausur ist schwer.~~", "die Klausur!", "Die Klausur ist schwer.", "___ Klausur ist schwer.", "die",
               "العربية: «الورقة» محايدة! والألمانية: die Klausur (die! مؤنثة!) (خريطة التداخل 10-ي!)"),
              ("der Wertung!", "~~der Wertung ist fair.~~", "die Wertung!", "Die Wertung ist fair.", "___ Wertung ist fair.", "die",
               "الألمانية: die Wertung (die! مركّبة على -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
}

UNIT_NAME = "الوحدة 12 (تركيز الامتحان!)"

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
        doc["unit"] = 12
        doc["goetheList"] = []
        doc["thema"] = "Prüfungsfokus"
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
                {"id": f"b2u12d{lid[-1]}-l{i+1}", "speaker": sp, "text": tx, "direction": dr}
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
        d["unit"] = 12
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
            "storySentenceIds": [f"story-b2-u12-s{d['day']}"],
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
            "id": f"story-b2-u12-s{d}", "lessonId": lid,
            "scriptId": f"{lid}-{v['slug']}", "lineId": f"b2u12d{d}-l1",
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
                phrases.append({"de": kol[0], "whyAr": f"المفردة الثابتة ليوم {lid}! (D601)"})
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
    print("B2-U12 generated. Next: npx tsx tools/dialogue-splitter.ts --all")
