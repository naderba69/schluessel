# -*- coding: utf-8 -*-
"""D599 · بناء b2-u10 «نقد المصادر» (الدستور §3-ج: u10! مهام الفحص والاستنتاج!) — 6 دروس × 3 كلمات.
ثالث وحدات B2 المتبقية (D584: −992! بعد u8+u9 = −731) — موضوع u10 «نقد المصادر» · Can-do: يتحقق من معلومة ويحكم على مصداقية مصدر (بند 90!).
يكتب: كلمات + حوارات (audio-scripts) + دروس + قصة + خطة الترقية + usedInLessons.
الصوت: كلمات (build_audio — الجديد فقط «القديم لم يُمس» D251/D578!) ثم node_modules/.bin/tsx tools/dialogue-splitter.ts --all (تدريجي!).
درس N-384/N-385/N-386/D598: لا sed أعمى · تصادم case-insensitive · phoneticRisks فارغة ثم auditRisks({apply:true}) · أفعال المفردات = مدروسة (front!) · القناع يغطّي الجذر مع اللواحق · لا لاحقات لاتينية عارية في السطور (enz/tät/heit!) · validate e-audio-duration بعد التوليد!"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"
LESSONS = ROOT / "content/lessons/b2"
SCRIPTS = ROOT / "content/audio-scripts"
UPGRADES = ROOT / "content/upgrades/b2-lesson-upgrade.json"
STORY = ROOT / "content/story/b2.json"

# ── الكلمات الثمانية عشر (3/يوم) — نقد المصادر (الدستور §3-ج: u10! الفحص والاستنتاج!) ─────────
WORDS = {
    "annahme": dict(de="die Annahme", article="die", gender="die", plural="die Annahmen",
        pluralRuleNote="اسم مؤنث على -e (die! Annahme) جمعه -n: die Annahmen.",
        ar=["الافتراض"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["annehmen"], kollocation=("eine Annahme machen", "يجري افتراضًا", "machen"),
        sample=("Die Annahme ist klar.", "الافتراض واضح.")),
    "zitat": dict(de="das Zitat", article="das", gender="das", plural="die Zitate",
        pluralRuleNote="اسم محايد (das! Zitat على -t) جمعه die Zitate على -e.",
        ar=["الاقتباس (النص المنقول)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["zitieren"], kollocation=("ein Zitat finden", "يجد اقتباسًا", "finden"),
        sample=("Das Zitat ist lang.", "الاقتباس طويل.")),
    "interpretation": dict(de="die Interpretation", article="die", gender="die", plural="die Interpretationen",
        pluralRuleNote="اسم مؤنث على -tion (die! -tion مؤنثة دائماً!) جمعه -en: die Interpretationen.",
        ar=["التأويل (التفسير)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["interpretieren"], kollocation=("die Interpretation geben", "يقدّم تأويلًا", "geben"),
        sample=("Die Interpretation ist neu.", "التأويل جديد.")),
    "faktum": dict(de="das Faktum", article="das", gender="das", plural="die Fakten",
        pluralRuleNote="اسم محايد لاتيني (das! Faktum على -um!) جمعه die Fakten على -en!",
        ar=["الحقيقة (المعلومة الثابتة)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["faktisch"], kollocation=("ein Faktum zeigen", "يُظهر حقيقة", "zeigen"),
        sample=("Das Faktum ist wichtig.", "الحقيقة مهمة.")),
    "irrtum": dict(de="der Irrtum", article="der", gender="der", plural="die Irrtümer",
        pluralRuleNote="اسم مذكّر (der! Irrtum على -um!) جمعه die Irrtümer مع Umlaut (ü)!",
        ar=["الخطأ (الزلل)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["irren"], kollocation=("einen Irrtum haben", "يملك خطأً", "haben"),
        sample=("Der Irrtum ist groß.", "الخطأ كبير.")),
    "taeuschung": dict(de="die Täuschung", article="die", gender="die", plural="die Täuschungen",
        pluralRuleNote="اسم مؤنث على -ung (die! -ung مؤنثة دائماً!) جمعه -en: die Täuschungen.",
        ar=["الخدعة (الإيهام)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["taeuschen"], kollocation=("eine Täuschung sein", "يكون خدعة", "sein"),
        sample=("Die Täuschung ist alt.", "الخدعة قديمة.")),
    "zuverlaessigkeit": dict(de="die Zuverlässigkeit", article="die", gender="die", plural="die Zuverlässigkeiten",
        pluralRuleNote="اسم مؤنث على -igkeit (die! -igkeit مؤنثة دائماً!) جمعه -en: die Zuverlässigkeiten.",
        ar=["الموثوقية"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["zuverlaessig"], kollocation=("die Zuverlässigkeit haben", "تملك موثوقية", "haben"),
        sample=("Die Zuverlässigkeit ist wichtig.", "الموثوقية مهمة.")),
    "objektivitaet": dict(de="die Objektivität", article="die", gender="die", plural="die Objektivitäten",
        pluralRuleNote="اسم مؤنث على -tät (die! -tät/-enz مؤنثة دائماً!) جمعه -en: die Objektivitäten.",
        ar=["الموضوعية"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["objektiv"], kollocation=("die Objektivität haben", "تملك موضوعية", "haben"),
        sample=("Die Objektivität ist groß.", "الموضوعية كبيرة.")),
    "neutralitaet": dict(de="die Neutralität", article="die", gender="die", plural="die Neutralitäten",
        pluralRuleNote="اسم مؤنث على -tät (die! -tät مؤنثة دائماً!) جمعه -en: die Neutralitäten.",
        ar=["الحياد"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["neutral"], kollocation=("die Neutralität zeigen", "يُظهر الحياد", "zeigen"),
        sample=("Die Neutralität ist wichtig.", "الحياد مهم.")),
    "kriterium": dict(de="das Kriterium", article="das", gender="das", plural="die Kriterien",
        pluralRuleNote="اسم محايد لاتيني (das! Kriterium على -um!) جمعه die Kriterien على -ien!",
        ar=["المعيار (المحك)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["kritisch"], kollocation=("ein Kriterium haben", "يملك معيارًا", "haben"),
        sample=("Das Kriterium ist klar.", "المعيار واضح.")),
    "plausibilitaet": dict(de="die Plausibilität", article="die", gender="die", plural="die Plausibilitäten",
        pluralRuleNote="اسم مؤنث على -tät (die! -tät مؤنثة دائماً!) جمعه -en: die Plausibilitäten.",
        ar=["المعقولية (القبول العقلي)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["plausibel"], kollocation=("die Plausibilität zeigen", "تُظهر المعقولية", "zeigen"),
        sample=("Die Plausibilität ist wichtig.", "المعقولية مهمة.")),
    "indiz": dict(de="das Indiz", article="das", gender="das", plural="die Indizien",
        pluralRuleNote="اسم محايد لاتيني (das! Indiz) جمعه die Indizien على -ien!",
        ar=["القرينة (الدليل غير المباشر)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=[], kollocation=("ein Indiz finden", "يجد قرينة", "finden"),
        sample=("Das Indiz ist klein.", "القرينة صغيرة.")),
    "schlussfolgerung": dict(de="die Schlussfolgerung", article="die", gender="die", plural="die Schlussfolgerungen",
        pluralRuleNote="مركّبة مؤنثة (die! Schluss+Folgerung على -ung!) جمعها die Schlussfolgerungen.",
        ar=["الاستنتاج"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["schluss", "folgerung"], kollocation=("eine Schlussfolgerung machen", "يجري استنتاجًا", "machen"),
        sample=("Die Schlussfolgerung ist klar.", "الاستنتاج واضح.")),
    "konsequenz": dict(de="die Konsequenz", article="die", gender="die", plural="die Konsequenzen",
        pluralRuleNote="اسم مؤنث على -enz (die! -enz مؤنثة دائماً!) جمعه -en: die Konsequenzen.",
        ar=["النتيجة (العاقبة)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["konsequent"], kollocation=("die Konsequenz haben", "تملك نتيجة", "haben"),
        sample=("Die Konsequenz ist wichtig.", "النتيجة مهمة.")),
    "analyse": dict(de="die Analyse", article="die", gender="die", plural="die Analysen",
        pluralRuleNote="اسم مؤنث على -e (die! Analyse) جمعه -n: die Analysen — قرض يوناني.",
        ar=["التحليل"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["analysieren"], kollocation=("eine Analyse machen", "يجري تحليلًا", "machen"),
        sample=("Die Analyse ist fertig.", "التحليل جاهز.")),
    "beurteilung": dict(de="die Beurteilung", article="die", gender="die", plural="die Beurteilungen",
        pluralRuleNote="مركّبة مؤنثة (die! Beurteilung على -ung!) جمعها die Beurteilungen.",
        ar=["التقييم (الحكم)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["beurteilen"], kollocation=("die Beurteilung geben", "يقدّم تقييمًا", "geben"),
        sample=("Die Beurteilung ist gut.", "التقييم جيد.")),
    "grundlage": dict(de="die Grundlage", article="die", gender="die", plural="die Grundlagen",
        pluralRuleNote="اسم مؤنث على -e (die! Grundlage) جمعه -n: die Grundlagen.",
        ar=["الأساس"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["grund", "lage"], kollocation=("die Grundlage haben", "تملك أساسًا", "haben"),
        sample=("Die Grundlage ist wichtig.", "الأساس مهم.")),
    "veroeffentlichung": dict(de="die Veröffentlichung", article="die", gender="die", plural="die Veröffentlichungen",
        pluralRuleNote="مركّبة مؤنثة (die! Veröffentlichung على -ung!) جمعها die Veröffentlichungen.",
        ar=["النشر (العمل المنشور)"], wordClass="noun", phoneticRisks=[],
        grammarRisks=["needs-ein"], wordFamily=["veroeffentlichen"], kollocation=("die Veröffentlichung lesen", "يقرأ النشر", "lesen"),
        sample=("Die Veröffentlichung ist neu.", "النشر جديد.")),
}

DAYS = {
    "b2-u10-d1": dict(inter=["hinweis", "behauptung", "klaerung"], words=["annahme", "zitat", "interpretation"],
        slug="die-annahme", title_de="Die Annahme", title_ar="الافتراض",
        line1=("lena", "Die Annahme ist klar: das Zitat ist lang und die Interpretation ist neu!", "يوم القول"),
        lines_rest=[
            ("yusuf", "Was ist eine Annahme?", "استفسار"),
            ("lena", "Eine Annahme ist eine Idee, die noch nicht sicher ist.", "تعريف"),
            ("yusuf", "Und das Zitat?", "استفسار"),
            ("lena", "Ein Zitat sind die genauen Worte von einem Menschen.", "تفسير"),
            ("yusuf", "Und die Interpretation?", "استفسار"),
            ("lena", "Die Interpretation sagt, was ein Text bedeutet.", "مبدأ"),
            ("yusuf", "Gut. Ich lese das Zitat noch einmal.", "إغلاق")],
        ziel_ar="اليوم الأول: الافتراض والاقتباس والتأويل!",
        canDo=["يصف الافتراض! (die Annahme!)", "يصف الاقتباس والتأويل! (das Zitat! die Interpretation!)"],
        warmup=["hinweis", "behauptung"],
        pretest=[("«الافتراض واضح.»؟", "annahme"), ("«الاقتباس طويل.»؟", "zitat")],
        task_goal_de="Annahme, Zitat, Interpretation: Wir sprechen zusammen!",
        task_goal_ar="اليوم الأول من الوحدة 10! (الافتراض! الاقتباس! التأويل!)",
        task_sit_de="Annahme, Zitat, Interpretation — zusammen sprechen.",
        task_sit_ar="افتراض! اقتباس! تأويل! — نتحدّث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Annahme (die! مؤنثة!) وdas Zitat (das! محايد!) وdie Interpretation (die! مؤنثة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Annahme machen! ein Zitat finden!"],
        gap_extra=[("Der ___ ist wichtig.", "Hinweis"), ("Die ___ ist falsch.", "Behauptung"), ("Die ___ ist fertig.", "Klärung")],
        hunt_extra=[("~~der Annahme ist klar.~~", "Die Annahme ist klar.", "die Annahme (die! على -e!) لا der Annahme!"),
            ("~~die Zitat ist lang.~~", "Das Zitat ist lang.", "das Zitat (das! محايد!) لا die Zitat!")],
        speak_extra=["hinweis", "behauptung", "klaerung"],
        warn=[("der Annahme!", "~~der Annahme ist klar.~~", "die Annahme!", "Die Annahme ist klar.", "___ Annahme ist klar.", "die",
               "العربية: «الافتراض» مذكّر! والألمانية: die Annahme (die! على -e!) (خريطة التداخل 10-ي!)"),
              ("die Zitat!", "~~die Zitat ist lang.~~", "das Zitat!", "Das Zitat ist lang.", "___ Zitat ist lang.", "das",
               "العربية: «الاقتباس» مذكّر! والألمانية: das Zitat (محايد!) — die Zitat خطأ! (خريطة التداخل 10-ي!)"),
              ("der Interpretation!", "~~der Interpretation ist neu.~~", "die Interpretation!", "Die Interpretation ist neu.", "___ Interpretation ist neu.", "die",
               "الألمانية: die Interpretation (die! على -tion!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u10-d2": dict(inter=["ursache", "zusammenhang", "bedingung"], words=["faktum", "irrtum", "taeuschung"],
        slug="das-faktum", title_de="Das Faktum", title_ar="الحقيقة",
        line1=("mueller", "Das Faktum ist wichtig: der Irrtum ist groß und die Täuschung ist alt!", "يوم الحقيقة"),
        lines_rest=[
            ("yusuf", "Was ist ein Faktum?", "استفسار"),
            ("mueller", "Ein Faktum ist eine sichere, wahre Information.", "تعريف"),
            ("yusuf", "Und der Irrtum?", "استفسار"),
            ("mueller", "Ein Irrtum ist ein Fehler im Denken.", "تفسير"),
            ("yusuf", "Und die Täuschung?", "استفسار"),
            ("mueller", "Eine Täuschung macht etwas falsch richtig aussehen.", "مبدأ"),
            ("yusuf", "Gut. Ich prüfe die Fakten.", "إغلاق")],
        ziel_ar="اليوم الثاني: الحقيقة والخطأ والخدعة!",
        canDo=["يصف الحقيقة! (das Faktum!)", "يصف الخطأ والخدعة! (der Irrtum! die Täuschung!)"],
        warmup=["ursache", "zusammenhang"],
        pretest=[("«الحقيقة مهمة.»؟", "faktum"), ("«الخطأ كبير.»؟", "irrtum")],
        task_goal_de="Faktum, Irrtum, Täuschung: Wir suchen zusammen!",
        task_goal_ar="اليوم الثاني من الوحدة 10! (الحقيقة! الخطأ! الخدعة!)",
        task_sit_de="Faktum, Irrtum, Täuschung — zusammen suchen.",
        task_sit_ar="حقيقة! خطأ! خدعة! — نبحث معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "das Faktum (das! محايد!) وder Irrtum (der! مذكّر! جمعه بالقلب!) وdie Täuschung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: ein Faktum zeigen! einen Irrtum haben!"],
        gap_extra=[("Die ___ ist wichtig.", "Ursache"), ("Der ___ ist klar.", "Zusammenhang"), ("Die ___ ist wichtig.", "Bedingung")],
        hunt_extra=[("~~der Faktum ist wichtig.~~", "Das Faktum ist wichtig.", "das Faktum (das! محايد!) لا der Faktum!"),
            ("~~die Irrtum ist groß.~~", "Der Irrtum ist groß.", "der Irrtum (der! مذكّر!) لا die Irrtum!")],
        speak_extra=["ursache", "zusammenhang", "bedingung"],
        warn=[("der Faktum!", "~~der Faktum ist wichtig.~~", "das Faktum!", "Das Faktum ist wichtig.", "___ Faktum ist wichtig.", "das",
               "العربية: «الحقيقة» مؤنثة! والألمانية: das Faktum (محايد لاتيني!) (خريطة التداخل 10-ي!)"),
              ("die Irrtum!", "~~die Irrtum ist groß.~~", "der Irrtum!", "Der Irrtum ist groß.", "___ Irrtum ist groß.", "der",
               "العربية: «الخطأ» مؤنث! والألمانية: der Irrtum (der! مذكّر!) (خريطة التداخل 10-ي!)"),
              ("das Täuschung!", "~~das Täuschung ist alt.~~", "die Täuschung!", "Die Täuschung ist alt.", "___ Täuschung ist alt.", "die",
               "الألمانية: die Täuschung (die! -ung مؤنثة دائماً!) — لا das أبداً! (خريطة التداخل 10-ي!)")]),
    "b2-u10-d3": dict(inter=["statistik", "erhebung", "stichprobe"], words=["zuverlaessigkeit", "objektivitaet", "neutralitaet"],
        slug="die-zuverlaessigkeit", title_de="Die Zuverlässigkeit", title_ar="الموثوقية",
        line1=("lena", "Die Zuverlässigkeit ist wichtig: die Objektivität ist groß und die Neutralität ist wichtig!", "يوم المصداقية"),
        lines_rest=[
            ("yusuf", "Was ist die Zuverlässigkeit?", "استفسار"),
            ("lena", "Zuverlässigkeit heißt: man kann der Quelle vertrauen.", "تعريف"),
            ("yusuf", "Und die Objektivität?", "استفسار"),
            ("lena", "Objektivität heißt: eine Sache ohne eigene Meinung zeigen.", "تفسير"),
            ("yusuf", "Und die Neutralität?", "استفسار"),
            ("lena", "Neutralität heißt: nicht für eine Seite sein.", "مبدأ"),
            ("yusuf", "Gut. Ich achte auf die Quelle.", "إغلاق")],
        ziel_ar="اليوم الثالث: الموثوقية والموضوعية والحياد!",
        canDo=["يصف الموثوقية! (die Zuverlässigkeit!)", "يصف الموضوعية والحياد! (die Objektivität! die Neutralität!)"],
        warmup=["statistik", "erhebung"],
        pretest=[("«الموثوقية مهمة.»؟", "zuverlaessigkeit"), ("«الحياد مهم.»؟", "neutralitaet")],
        task_goal_de="Zuverlässigkeit, Objektivität, Neutralität: Wir lesen zusammen!",
        task_goal_ar="اليوم الثالث من الوحدة 10! (الموثوقية! الموضوعية! الحياد!)",
        task_sit_de="Zuverlässigkeit, Objektivität, Neutralität — zusammen lesen.",
        task_sit_ar="موثوقية! موضوعية! حياد! — نقرأ معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Zuverlässigkeit (die! مؤنثة!) وdie Objektivität (die! مؤنثة!) وdie Neutralität (die! مؤنثة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Zuverlässigkeit haben! die Neutralität zeigen!"],
        gap_extra=[("Die ___ ist wichtig.", "Statistik"), ("Die ___ ist gut.", "Erhebung"), ("Die ___ ist klein.", "Stichprobe")],
        hunt_extra=[("~~der Zuverlässigkeit ist wichtig.~~", "Die Zuverlässigkeit ist wichtig.", "die Zuverlässigkeit (die! على -igkeit!) لا der Zuverlässigkeit!"),
            ("~~das Objektivität ist groß.~~", "Die Objektivität ist groß.", "die Objektivität (die! على -tät!) لا das Objektivität!")],
        speak_extra=["statistik", "erhebung", "stichprobe"],
        warn=[("der Zuverlässigkeit!", "~~der Zuverlässigkeit ist wichtig.~~", "die Zuverlässigkeit!", "Die Zuverlässigkeit ist wichtig.", "___ Zuverlässigkeit ist wichtig.", "die",
               "الألمانية: die Zuverlässigkeit (die! على -igkeit!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
              ("das Objektivität!", "~~das Objektivität ist groß.~~", "die Objektivität!", "Die Objektivität ist groß.", "___ Objektivität ist groß.", "die",
               "الألمانية: die Objektivität (die! على -tät!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Neutralität!", "~~der Neutralität ist wichtig.~~", "die Neutralität!", "Die Neutralität ist wichtig.", "___ Neutralität ist wichtig.", "die",
               "العربية: «الحياد» مذكّر! والألمانية: die Neutralität (die! على -tät!) (خريطة التداخل 10-ي!)")]),
    "b2-u10-d4": dict(inter=["erkenntnis", "experiment", "innovation"], words=["kriterium", "plausibilitaet", "indiz"],
        slug="das-kriterium", title_de="Das Kriterium", title_ar="المعيار",
        line1=("mueller", "Das Kriterium ist klar: die Plausibilität ist wichtig und das Indiz ist klein!", "يوم الفحص"),
        lines_rest=[
            ("yusuf", "Was ist ein Kriterium?", "استفسار"),
            ("mueller", "Ein Kriterium ist eine Regel für die Prüfung.", "تعريف"),
            ("yusuf", "Und die Plausibilität?", "استفسار"),
            ("lena", "Plausibilität heißt: etwas klingt richtig und logisch.", "تفسير"),
            ("yusuf", "Und das Indiz?", "استفسار"),
            ("mueller", "Ein Indiz ist ein kleiner Hinweis auf die Wahrheit.", "مبدأ"),
            ("yusuf", "Gut. Ich prüfe nach den Kriterien.", "إغلاق")],
        ziel_ar="اليوم الرابع: المعيار والمعقولية والقرينة!",
        canDo=["يصف المعيار! (das Kriterium!)", "يصف المعقولية والقرينة! (die Plausibilität! das Indiz!)"],
        warmup=["erkenntnis", "experiment"],
        pretest=[("«المعيار واضح.»؟", "kriterium"), ("«القرينة صغيرة.»؟", "indiz")],
        task_goal_de="Kriterium, Plausibilität, Indiz: Wir machen eine Prüfung!",
        task_goal_ar="اليوم الرابع من الوحدة 10! (المعيار! المعقولية! القرينة!)",
        task_sit_de="Kriterium, Plausibilität, Indiz — zusammen prüfen.",
        task_sit_ar="معيار! معقولية! قرينة! — نفحص معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "das Kriterium (das! محايد!) وdie Plausibilität (die! مؤنثة!) وdas Indiz (das! محايد!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: ein Kriterium haben! die Plausibilität zeigen!"],
        gap_extra=[("Die ___ ist wichtig.", "Erkenntnis"), ("Das ___ ist gut.", "Experiment"), ("Die ___ ist neu.", "Innovation")],
        hunt_extra=[("~~der Kriterium ist klar.~~", "Das Kriterium ist klar.", "das Kriterium (das! محايد!) لا der Kriterium!"),
            ("~~die Indiz ist klein.~~", "Das Indiz ist klein.", "das Indiz (das! محايد!) لا die Indiz!")],
        speak_extra=["erkenntnis", "experiment", "innovation"],
        warn=[("der Kriterium!", "~~der Kriterium ist klar.~~", "das Kriterium!", "Das Kriterium ist klar.", "___ Kriterium ist klar.", "das",
               "العربية: «المعيار» مذكّر! والألمانية: das Kriterium (محايد لاتيني!) (خريطة التداخل 10-ي!)"),
              ("der Plausibilität!", "~~der Plausibilität ist wichtig.~~", "die Plausibilität!", "Die Plausibilität ist wichtig.", "___ Plausibilität ist wichtig.", "die",
               "الألمانية: die Plausibilität (die! على -tät!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
              ("die Indiz!", "~~die Indiz ist klein.~~", "das Indiz!", "Das Indiz ist klein.", "___ Indiz ist klein.", "das",
               "العربية: «القرينة» مؤنثة! والألمانية: das Indiz (محايد!) — die Indiz خطأ! (خريطة التداخل 10-ي!)")]),
    "b2-u10-d5": dict(inter=["these", "sichtweise", "vermutung"], words=["schlussfolgerung", "konsequenz", "analyse"],
        slug="die-schlussfolgerung", title_de="Die Schlussfolgerung", title_ar="الاستنتاج",
        line1=("lena", "Die Schlussfolgerung ist klar: die Konsequenz ist wichtig und die Analyse ist fertig!", "يوم الاستنتاج"),
        lines_rest=[
            ("yusuf", "Was ist die Schlussfolgerung?", "استفسار"),
            ("lena", "Die Schlussfolgerung ist das Ergebnis des Denkens.", "تعريف"),
            ("yusuf", "Und die Konsequenz?", "استفسار"),
            ("lena", "Die Konsequenz ist das, was danach kommt.", "تفسير"),
            ("yusuf", "Und die Analyse?", "استفسار"),
            ("lena", "Die Analyse zerlegt etwas in kleine Teile.", "مبدأ"),
            ("yusuf", "Gut. Ich denke über die Konsequenzen nach.", "إغلاق")],
        ziel_ar="اليوم الخامس: الاستنتاج والنتيجة والتحليل!",
        canDo=["يصف الاستنتاج! (die Schlussfolgerung!)", "يصف النتيجة والتحليل! (die Konsequenz! die Analyse!)"],
        warmup=["these", "sichtweise"],
        pretest=[("«الاستنتاج واضح.»؟", "schlussfolgerung"), ("«التحليل جاهز.»؟", "analyse")],
        task_goal_de="Schlussfolgerung, Konsequenz, Analyse: Wir schreiben zusammen!",
        task_goal_ar="اليوم الخامس من الوحدة 10! (الاستنتاج! النتيجة! التحليل!)",
        task_sit_de="Schlussfolgerung, Konsequenz, Analyse — zusammen schreiben.",
        task_sit_ar="استنتاج! نتيجة! تحليل! — نكتب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Schlussfolgerung (die! -ung! مركّبة!) وdie Konsequenz (die! مؤنثة!) وdie Analyse (die! مؤنثة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Schlussfolgerung machen! eine Analyse machen!"],
        gap_extra=[("Die ___ ist wichtig.", "These"), ("Die ___ ist klar.", "Sichtweise"), ("Die ___ ist möglich.", "Vermutung")],
        hunt_extra=[("~~der Schlussfolgerung ist klar.~~", "Die Schlussfolgerung ist klar.", "die Schlussfolgerung (die! -ung!) لا der Schlussfolgerung!"),
            ("~~das Konsequenz ist wichtig.~~", "Die Konsequenz ist wichtig.", "die Konsequenz (die! على -enz!) لا das Konsequenz!")],
        speak_extra=["these", "sichtweise", "vermutung"],
        warn=[("der Schlussfolgerung!", "~~der Schlussfolgerung ist klar.~~", "die Schlussfolgerung!", "Die Schlussfolgerung ist klar.", "___ Schlussfolgerung ist klar.", "die",
               "العربية: «الاستنتاج» مذكّر! والألمانية: die Schlussfolgerung (die! -ung!) (خريطة التداخل 10-ي!)"),
              ("das Konsequenz!", "~~das Konsequenz ist wichtig.~~", "die Konsequenz!", "Die Konsequenz ist wichtig.", "___ Konsequenz ist wichtig.", "die",
               "الألمانية: die Konsequenz (die! على -enz!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der Analyse!", "~~der Analyse ist fertig.~~", "die Analyse!", "Die Analyse ist fertig.", "___ Analyse ist fertig.", "die",
               "العربية: «التحليل» مذكّر! والألمانية: die Analyse (die! على -e!) (خريطة التداخل 10-ي!)")]),
    "b2-u10-d6": dict(inter=["argument", "argumentation", "vortrag"], words=["beurteilung", "grundlage", "veroeffentlichung"],
        slug="die-beurteilung", title_de="Die Beurteilung", title_ar="التقييم",
        line1=("mueller", "Die Beurteilung ist gut: die Grundlage ist wichtig und die Veröffentlichung ist neu!", "يوم الحكم"),
        lines_rest=[
            ("yusuf", "Was ist die Beurteilung?", "استفسار"),
            ("mueller", "Die Beurteilung sagt, wie gut oder schlecht etwas ist.", "تعريف"),
            ("yusuf", "Und die Grundlage?", "استفسار"),
            ("lena", "Die Grundlage ist das Fundament für eine Entscheidung.", "تفسير"),
            ("yusuf", "Und die Veröffentlichung?", "استفسار"),
            ("mueller", "Die Veröffentlichung macht einen Text öffentlich.", "مبدأ"),
            ("yusuf", "Gut. Ich schreibe meine Beurteilung.", "إغلاق")],
        ziel_ar="اليوم السادس: التقييم والأساس والنشر!",
        canDo=["يصف التقييم! (die Beurteilung!)", "يصف الأساس والنشر! (die Grundlage! die Veröffentlichung!)"],
        warmup=["argument", "argumentation"],
        pretest=[("«التقييم جيد.»؟", "beurteilung"), ("«الأساس مهم.»؟", "grundlage")],
        task_goal_de="Beurteilung, Grundlage, Veröffentlichung: Wir lesen den Text!",
        task_goal_ar="اليوم السادس من الوحدة 10! (التقييم! الأساس! النشر!)",
        task_sit_de="Beurteilung, Grundlage, Veröffentlichung — zusammen lesen.",
        task_sit_ar="تقييم! أساس! نشر! — نقرأ معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Beurteilung (die! -ung!) وdie Grundlage (die! على -e!) وdie Veröffentlichung (die! -ung!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: die Beurteilung geben! die Grundlage haben!"],
        gap_extra=[("Das ___ ist wichtig.", "Argument"), ("Die ___ ist klar.", "Argumentation"), ("Der ___ ist gut.", "Vortrag")],
        hunt_extra=[("~~das Beurteilung ist gut.~~", "Die Beurteilung ist gut.", "die Beurteilung (die! -ung!) لا das Beurteilung!"),
            ("~~der Grundlage ist wichtig.~~", "Die Grundlage ist wichtig.", "die Grundlage (die! على -e!) لا der Grundlage!")],
        speak_extra=["argument", "argumentation", "vortrag"],
        warn=[("das Beurteilung!", "~~das Beurteilung ist gut.~~", "die Beurteilung!", "Die Beurteilung ist gut.", "___ Beurteilung ist gut.", "die",
               "العربية: «التقييم» مذكّر! والألمانية: die Beurteilung (die! -ung!) (خريطة التداخل 10-ي!)"),
              ("der Grundlage!", "~~der Grundlage ist wichtig.~~", "die Grundlage!", "Die Grundlage ist wichtig.", "___ Grundlage ist wichtig.", "die",
               "العربية: «الأساس» مذكّر! والألمانية: die Grundlage (die! على -e!) (خريطة التداخل 10-ي!)"),
              ("das Veröffentlichung!", "~~das Veröffentlichung ist neu.~~", "die Veröffentlichung!", "Die Veröffentlichung ist neu.", "___ Veröffentlichung ist neu.", "die",
               "الألمانية: die Veröffentlichung (die! -ung!) — لا das أبداً! (خريطة التداخل 10-ي!)")]),
}

UNIT_NAME = "الوحدة 10 (نقد المصادر!)"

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
        doc["unit"] = 10
        doc["goetheList"] = []
        doc["thema"] = "Quellenkritik"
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
                {"id": f"b2u10d{lid[-1]}-l{i+1}", "speaker": sp, "text": tx, "direction": dr}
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
        d["unit"] = 10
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
            "storySentenceIds": [f"story-b2-u10-s{d['day']}"],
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
            "id": f"story-b2-u10-s{d}", "lessonId": lid,
            "scriptId": f"{lid}-{v['slug']}", "lineId": f"b2u10d{d}-l1",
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
                phrases.append({"de": kol[0], "whyAr": f"المفردة الثابتة ليوم {lid}! (D599)"})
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
    print("B2-U10 generated. Next: npx tsx tools/dialogue-splitter.ts --all")
