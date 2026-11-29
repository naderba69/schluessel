# -*- coding: utf-8 -*-
"""D602 · بناء a2-u15 «الكلمات الرسمية» (الدفعة الرسمية الأولى!) — 6 دروس × 3 كلمات (9 جديدة من ذيول Goethe fit1 + 9 مراجعة!).
أول دفعات القوائم الرسمية (2026-11-29: المراجع متاحة!) — التحقق من الإيجابيات الكاذبة أولاً (D602): 20 صفّاً → 11 إيجابة كاذبة (تكرارات رسمية + انقسام معانٍ + آلية مطابقة) أُصلحت في المطابقة! والـ9 الباقية تُعلَّم هنا.
الجديد فقط يُكتب؛ كلمات المراجعة تُقرأ من مدخلاتها ولا تُمس (D251!). goetheList يُشتق بـ goethe-audit --apply (D110: لا يُكتب يدوياً!).
الصوت: كلمات جديدة فقط ثم node_modules/.bin/tsx tools/dialogue-splitter.ts --all. slugify(de) = المعرّف (D144!) — tennis-spielen معلَّن (مثل wie-gehts!)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"
LESSONS = ROOT / "content/lessons/a2"
SCRIPTS = ROOT / "content/audio-scripts"
UPGRADES = ROOT / "content/upgrades/a2-lesson-upgrade.json"
STORY = ROOT / "content/story/a2.json"

# ── الكلمات: 9 جديدة (ذيول القوائم الرسمية fit1!) + 9 مراجعة (تُقرأ من مدخلاتها — لا تُمس!) ─────────
WORDS = {
    "klassenarbeit": dict(de="die Klassenarbeit", article="die", gender="die", plural="die Klassenarbeiten",
        pluralRuleNote="مركّبة مؤنثة (die! Klassen+Arbeit على -t) جمعها die Klassenarbeiten.",
        ar=["الاختبار المدرسي"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["klasse", "arbeit"], kollocation=("eine Klassenarbeit schreiben", "يكتب اختبارًا مدرسيًا", "schreiben"),
        sample=("Die Klassenarbeit ist morgen.", "الاختبار المدرسي غدًا.")),
    "radiergummi": dict(de="der Radiergummi", article="der", gender="der", plural="die Radiergummis",
        pluralRuleNote="مركّب مذكّر (der! Radier+Gummi) جمعه die Radiergummis.",
        ar=["الممحاة"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=[], kollocation=("den Radiergummi haben", "يملك الممحاة", "haben"),
        sample=("Der Radiergummi ist weiß.", "الممحاة بيضاء.")),
    "marktplatz": dict(de="der Marktplatz", article="der", gender="der", plural="die Marktplätze",
        pluralRuleNote="مركّب مذكّر (der! Markt+Platz) جمعه die Marktplätze مع Umlaut (ä)!",
        ar=["ساحة السوق"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["markt"], kollocation=("auf den Marktplatz gehen", "يذهب إلى الساحة", "gehen"),
        sample=("Der Marktplatz ist groß.", "الساحة كبيرة.")),
    "quatsch": dict(de="der Quatsch", article="der", gender="der", plural="die Quatsche",
        pluralRuleNote="اسم مذكّر (der! Quatsch على -sch) جمعه die Quatsche (نادر!).",
        ar=["الهراء (الكلام الفارغ!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=[], kollocation=("Das ist Quatsch", "هذا هراء", "sein"),
        sample=("Das ist Quatsch.", "هذا هراء.")),
    "kakao": dict(de="der Kakao", article="der", gender="der", plural="die Kakaos",
        pluralRuleNote="اسم مذكّر (der! Kakao قرض إسباني!) جمعه die Kakaos (نادر!).",
        ar=["الكاكاو (المشروب!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=[], kollocation=("Kakao trinken", "يشرب الكاكاو", "trinken"),
        sample=("Der Kakao ist warm.", "الكاكاو دافئ.")),
    "ohrring": dict(de="der Ohrring", article="der", gender="der", plural="die Ohrringe",
        pluralRuleNote="مركّب مذكّر (der! Ohr+Ring) جمعه die Ohrringe.",
        ar=["حلقة الأذن"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["ohr"], kollocation=("einen Ohrring tragen", "يرتدي حلقة", "tragen"),
        sample=("Der Ohrring ist schön.", "الحلقة جميلة.")),
    "tennis-spielen": dict(de="Tennis spielen", article=None, gender=None, plural=None,
        pluralRuleNote=None,
        ar=["يلعب التنس"], wordClass="chunk", phoneticRisks=[], grammarRisks=[],
        wordFamily=["tennis", "spielen"], kollocation=("Tennis spielen", "يلعب التنس", "spielen"),
        sample=("Wir spielen Tennis.", "نلعب التنس.")),
    "verrueckt": dict(de="verrückt", article=None, gender=None, plural=None,
        pluralRuleNote=None,
        ar=["مجنون (مضحك!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[],
        wordFamily=[], kollocation=("verrückt sein", "يكون مجنونًا", "sein"),
        sample=("Das ist verrückt!", "هذا مجنون!")),
    "mail": dict(de="die Mail", article="die", gender="die", plural="die Mails",
        pluralRuleNote="اسم مؤنث (die! Mail قرض إنجليزي على -s!) جمعه die Mails.",
        ar=["الرسالة (البريد الإلكتروني!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["e-mail"], kollocation=("eine Mail schreiben", "يكتب رسالة", "schreiben"),
        sample=("Die Mail ist neu.", "الرسالة جديدة.")),
}

REVIEW_IDS = ["stift", "markt", "tee", "tennis", "fussball", "kleid", "hemd", "e-mail", "mailbox"]


def load_review_words():
    """كلمات المراجعة: تُقرأ من مدخلاتها الحالية — لا إعادة كتابة ولا إعادة صوت (D251!)."""
    for rid in REVIEW_IDS:
        e = json.loads((W / f"{rid}.json").read_text(encoding="utf-8"))
        WORDS[rid] = dict(
            de=e["de"], article=e.get("article"), gender=e.get("gender"), plural=e.get("plural"),
            pluralRuleNote=e.get("pluralRuleNote"), ar=e["ar"], wordClass=e.get("wordClass", "noun"),
            phoneticRisks=e.get("phoneticRisks", []), grammarRisks=e.get("grammarRisks", []),
            wordFamily=e.get("wordFamily", []),
            kollocation=(e["kollocation"]["de"], e["kollocation"]["ar"], e["kollocation"]["verb"]) if e.get("kollocation") else None,
            sample=(e["sampleSentence"]["de"], e["sampleSentence"]["ar"]),
        )

DAYS = {
    "a2-u15-d1": dict(inter=["schule", "heft", "tafel"], words=["klassenarbeit", "radiergummi", "stift"],
        slug="die-klassenarbeit", title_de="Die Klassenarbeit", title_ar="الاختبار المدرسي",
        line1=("lena", "Die Klassenarbeit ist morgen: der Radiergummi ist weiß und der Stift ist neu!", "يوم المدرسة"),
        lines_rest=[
            ("yusuf", "Was ist eine Klassenarbeit?", "استفسار"),
            ("lena", "Eine Klassenarbeit ist ein Test in der Schule.", "تعريف"),
            ("yusuf", "Und der Radiergummi?", "استفسار"),
            ("mueller", "Der Radiergummi macht Fehler weg.", "تفسير"),
            ("yusuf", "Und der Stift?", "استفسار"),
            ("lena", "Mit dem Stift schreibst du alles auf.", "مبدأ"),
            ("yusuf", "Gut. Ich lerne für morgen.", "إغلاق")],
        ziel_ar="اليوم الأول: الاختبار المدرسي والممحاة والقلم!",
        canDo=["يصف الاختبار المدرسي! (die Klassenarbeit!)", "يصف الممحاة والقلم! (der Radiergummi! der Stift!)"],
        warmup=["schule", "heft"],
        pretest=[("«الاختبار المدرسي غدًا.»؟", "klassenarbeit"), ("«الممحاة بيضاء.»؟", "radiergummi")],
        task_goal_de="Klassenarbeit, Radiergummi, Stift: Wir schreiben zusammen!",
        task_goal_ar="اليوم الأول من الوحدة 15 (الكلمات الرسمية!)! (الاختبار! الممحاة! القلم!)",
        task_sit_de="Klassenarbeit, Radiergummi, Stift — zusammen schreiben.",
        task_sit_ar="اختبار! ممحاة! قلم! — نكتب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Klassenarbeit (مؤنثة! والجمع Klassenarbeiten!) وder Radiergummi (مذكّر! والجمع Radiergummis!) وder Stift (مذكّر! والجمع Stifte!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Klassenarbeit schreiben! den Radiergummi haben!"],
        gap_extra=[("Die ___ ist wichtig.", "Schule"), ("Das ___ ist neu.", "Heft"), ("Die ___ ist grün.", "Tafel")],
        hunt_extra=[("~~der Klassenarbeit ist morgen.~~", "Die Klassenarbeit ist morgen.", "die Klassenarbeit (die! مركّبة على Arbeit!) لا der Klassenarbeit!"),
            ("~~die Radiergummi ist weiß.~~", "Der Radiergummi ist weiß.", "der Radiergummi (der! مركّب مذكّر!) لا die Radiergummi!")],
        speak_extra=["schule", "heft", "tafel"],
        warn=[("der Klassenarbeit!", "~~der Klassenarbeit ist morgen.~~", "die Klassenarbeit!", "Die Klassenarbeit ist morgen.", "___ Klassenarbeit ist morgen.", "die",
               "العربية: «الاختبار» مذكّر! والألمانية: die Klassenarbeit (die! مركّبة!) (خريطة التداخل 10-ي!)"),
              ("die Radiergummi!", "~~die Radiergummi ist weiß.~~", "der Radiergummi!", "Der Radiergummi ist weiß.", "___ Radiergummi ist weiß.", "der",
               "الألمانية: der Radiergummi (der! مركّب مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
              ("das Stift!", "~~das Stift ist neu.~~", "der Stift!", "Der Stift ist neu.", "___ Stift ist neu.", "der",
               "العربية: «القلم» محايد! والألمانية: der Stift (der! مذكّر!) (خريطة التداخل 10-ي!)")]),
    "a2-u15-d2": dict(inter=["supermarkt", "flohmarkt", "strasse"], words=["marktplatz", "quatsch", "markt"],
        slug="der-marktplatz", title_de="Der Marktplatz", title_ar="ساحة السوق",
        line1=("mueller", "Der Marktplatz ist groß: das ist Quatsch und der Markt ist klein!", "يوم المدينة"),
        lines_rest=[
            ("yusuf", "Was ist der Marktplatz?", "استفسار"),
            ("mueller", "Der Marktplatz ist der große Platz in der Stadt.", "تعريف"),
            ("yusuf", "Und Quatsch?", "استفسار"),
            ("lena", "Quatsch ist etwas Sinnloses — kein wichtiger Inhalt.", "تفسير"),
            ("yusuf", "Und der Markt?", "استفسار"),
            ("mueller", "Auf dem Markt kaufst du frische Sachen.", "مبدأ"),
            ("yusuf", "Gut. Ich gehe zum Marktplatz.", "إغلاق")],
        ziel_ar="اليوم الثاني: الساحة والهراء والسوق!",
        canDo=["يصف الساحة والسوق! (der Marktplatz! der Markt!)", "يصف الهراء! (der Quatsch!)"],
        warmup=["supermarkt", "flohmarkt"],
        pretest=[("«الساحة كبيرة.»؟", "marktplatz"), ("«هذا هراء.»؟", "quatsch")],
        task_goal_de="Marktplatz, Quatsch, Markt: Wir gehen zusammen!",
        task_goal_ar="اليوم الثاني من الوحدة 15! (الساحة! الهراء! السوق!)",
        task_sit_de="Marktplatz, Quatsch, Markt — zusammen gehen.",
        task_sit_ar="ساحة! هراء! سوق! — نذهب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "der Marktplatz (مذكّر! والجمع Marktplätze مع التحويل!) وder Quatsch (مذكّر! بلا جمع شائع!) وder Markt (مذكّر! والجمع Märkte مع التحويل!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: auf den Marktplatz gehen! Das ist Quatsch!"],
        gap_extra=[("Der ___ ist groß.", "Supermarkt"), ("Der ___ ist alt.", "Flohmarkt"), ("Die ___ ist lang.", "Straße")],
        hunt_extra=[("~~die Marktplatz ist groß.~~", "Der Marktplatz ist groß.", "der Marktplatz (der! مركّب مذكّر!) لا die Marktplatz!"),
            ("~~das Quatsch ist sinnlos.~~", "Der Quatsch ist sinnlos.", "der Quatsch (der! مذكّر!) لا das Quatsch!")],
        speak_extra=["supermarkt", "flohmarkt", "strasse"],
        warn=[("die Marktplatz!", "~~die Marktplatz ist groß.~~", "der Marktplatz!", "Der Marktplatz ist groß.", "___ Marktplatz ist groß.", "der",
               "العربية: «الساحة» مؤنثة! والألمانية: der Marktplatz (der! مركّب على Platz!) (خريطة التداخل 10-ي!)"),
              ("das Quatsch!", "~~das Quatsch ist sinnlos.~~", "der Quatsch!", "Der Quatsch ist sinnlos.", "___ Quatsch ist sinnlos.", "der",
               "العربية: «الهراء» محايد! والألمانية: der Quatsch (der! مذكّر!) (خريطة التداخل 10-ي!)"),
              ("die Markt!", "~~die Markt ist klein.~~", "der Markt!", "Der Markt ist klein.", "___ Markt ist klein.", "der",
               "الألمانية: der Markt (der! مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)")]),
    "a2-u15-d3": dict(inter=["trinken", "wasser", "milch"], words=["kakao", "ohrring", "tee"],
        slug="der-kakao", title_de="Der Kakao", title_ar="الكاكاو",
        line1=("lena", "Der Kakao ist warm: der Ohrring ist schön und der Tee ist heiß!", "يوم المشروبات"),
        lines_rest=[
            ("yusuf", "Was ist der Kakao?", "استفسار"),
            ("lena", "Kakao ist ein warmes Getränk aus Schokolade.", "تعريف"),
            ("yusuf", "Und der Ohrring?", "استفسار"),
            ("mueller", "Der Ohrring ist ein Schmuck am Ohr.", "تفسير"),
            ("yusuf", "Und der Tee?", "استفسار"),
            ("lena", "Tee ist ein Getränk aus Blättern.", "مبدأ"),
            ("yusuf", "Gut. Ich trinke Kakao.", "إغلاق")],
        ziel_ar="اليوم الثالث: الكاكاو وحلقة الأذن والشاي!",
        canDo=["يصف الكاكاو والشاي! (der Kakao! der Tee!)", "يصف حلقة الأذن! (der Ohrring!)"],
        warmup=["trinken", "wasser"],
        pretest=[("«الكاكاو دافئ.»؟", "kakao"), ("«الحلقة جميلة.»؟", "ohrring")],
        task_goal_de="Kakao, Ohrring, Tee: Wir trinken zusammen!",
        task_goal_ar="اليوم الثالث من الوحدة 15! (الكاكاو! الحلقة! الشاي!)",
        task_sit_de="Kakao, Ohrring, Tee — zusammen trinken.",
        task_sit_ar="كاكاو! حلقة! شاي! — نشرب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "der Kakao (مذكّر! والجمع Kakaos نادر!) وder Ohrring (مذكّر! والجمع Ohrringe!) وder Tee (مذكّر! والجمع Tees!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: Kakao trinken! einen Ohrring tragen!"],
        gap_extra=[("Er ___ Wasser.", "trinkt"), ("Das ___ ist kalt.", "Wasser"), ("Die ___ ist weiß.", "Milch")],
        hunt_extra=[("~~das Kakao ist warm.~~", "Der Kakao ist warm.", "der Kakao (der! مذكّر!) لا das Kakao!"),
            ("~~die Ohrring ist schön.~~", "Der Ohrring ist schön.", "der Ohrring (der! مركّب على Ring!) لا die Ohrring!")],
        speak_extra=["trinken", "wasser", "milch"],
        warn=[("das Kakao!", "~~das Kakao ist warm.~~", "der Kakao!", "Der Kakao ist warm.", "___ Kakao ist warm.", "der",
               "العربية: «الكاكاو» محايد! والألمانية: der Kakao (der! مذكّر!) (خريطة التداخل 10-ي!)"),
              ("die Ohrring!", "~~die Ohrring ist schön.~~", "der Ohrring!", "Der Ohrring ist schön.", "___ Ohrring ist schön.", "der",
               "العربية: «الحلقة» مؤنثة! والألمانية: der Ohrring (der! مركّب!) (خريطة التداخل 10-ي!)"),
              ("die Tee!", "~~die Tee ist heiß.~~", "der Tee!", "Der Tee ist heiß.", "___ Tee ist heiß.", "der",
               "الألمانية: der Tee (der! مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)")]),
    "a2-u15-d4": dict(inter=["spielen", "sport", "ball"], words=["tennis-spielen", "tennis", "fussball"],
        slug="tennis-spielen", title_de="Tennis spielen", title_ar="لعب التنس",
        line1=("mueller", "Tennis spielen macht Spaß: das Tennis ist gut und der Fußball ist groß!", "يوم التسالي"),
        lines_rest=[
            ("yusuf", "Was heißt Tennis spielen?", "استفسار"),
            ("mueller", "Tennis spielen heißt: mit dem Schläger den Ball schlagen.", "تعريف"),
            ("yusuf", "Und das Tennis?", "استفسار"),
            ("lena", "Tennis ist die Sportart selbst.", "تفسير"),
            ("yusuf", "Und der Fußball?", "استفسار"),
            ("mueller", "Fußball ist die Sportart mit dem großen Ball.", "مبدأ"),
            ("yusuf", "Gut. Ich spiele Tennis.", "إغلاق")],
        ziel_ar="اليوم الرابع: لعب التنس والتنس وكرة القدم!",
        canDo=["يصف لعب التنس! (Tennis spielen!)", "يصف التنس وكرة القدم! (das Tennis! der Fußball!)"],
        warmup=["spielen", "sport"],
        pretest=[("«نلعب التنس.»؟", "tennis-spielen"), ("«كرة القدم كبيرة.»؟", "fussball")],
        task_goal_de="Tennis spielen, Tennis, Fußball: Wir spielen zusammen!",
        task_goal_ar="اليوم الرابع من الوحدة 15! (العب! التنس! القدم!)",
        task_sit_de="Tennis spielen, Tennis, Fußball — zusammen spielen.",
        task_sit_ar="لعب! تنس! قدم! — نلعب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "Tennis spielen (عبارة فعلية!) وdas Tennis (محايد!) وder Fußball (مذكّر! والجمع Fussbälle مع التحويل!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: Tennis spielen! Fußball spielen!"],
        gap_extra=[("Wir ___ Karten.", "spielen"), ("Der ___ ist wichtig.", "Sport"), ("Der ___ ist rund.", "Ball")],
        hunt_extra=[("~~das Tennis spielen macht Spaß.~~", "Tennis spielen macht Spaß.", "Tennis spielen (عبارة فعلية!) بلا أداة!"),
            ("~~die Fußball ist groß.~~", "Der Fußball ist groß.", "der Fußball (der! مركّب مذكّر!) لا die Fußball!")],
        speak_extra=["spielen", "sport", "ball"],
        warn=[("das Tennis spielen!", "~~das Tennis spielen macht Spaß.~~", "Tennis spielen!", "Tennis spielen macht Spaß.", "Tennis spielen macht Spaß.", "بلا أداة!",
               "«Tennis spielen» عبارة فعلية — لا أداة ولا جمع! (خريطة التداخل 10-ي!)"),
              ("die Fußball!", "~~die Fußball ist groß.~~", "der Fußball!", "Der Fußball ist groß.", "___ Fußball ist groß.", "der",
               "العربية: «الكرة» مؤنثة! والألمانية: der Fußball (der! مركّب مذكّر!) (خريطة التداخل 10-ي!)"),
              ("das Ball!", "~~das Ball ist rund.~~", "der Ball!", "Der Ball ist rund.", "___ Ball ist rund.", "der",
               "العربية: «الكرة» محايدة! والألمانية: der Ball (der! مذكّر!) (خريطة التداخل 10-ي!)")]),
    "a2-u15-d5": dict(inter=["hose", "schuh", "schoen"], words=["verrueckt", "kleid", "hemd"],
        slug="verrueckt", title_de="verrückt", title_ar="مجنون",
        line1=("lena", "Das ist verrückt: das Kleid ist schön und das Hemd ist weiß!", "يوم المظهر"),
        lines_rest=[
            ("yusuf", "Was heißt verrückt?", "استفسار"),
            ("lena", "Verrückt heißt: ganz ungewöhnlich oder lustig.", "تعريف"),
            ("yusuf", "Und das Kleid?", "استفسار"),
            ("mueller", "Das Kleid ist ein langes Stück Stoff.", "تفسير"),
            ("yusuf", "Und das Hemd?", "استفسار"),
            ("lena", "Das Hemd trägst du oben am Körper.", "مبدأ"),
            ("yusuf", "Gut. Das ist wirklich verrückt!", "إغلاق")],
        ziel_ar="اليوم الخامس: مجنون والثوب والقميص!",
        canDo=["يصف الجنون! (verrückt!)", "يصف الثوب والقميص! (das Kleid! das Hemd!)"],
        warmup=["hose", "schuh"],
        pretest=[("«هذا مجنون!»؟", "verrueckt"), ("«الثوب جميل.»؟", "kleid")],
        task_goal_de="verrückt, Kleid, Hemd: Wir lachen zusammen!",
        task_goal_ar="اليوم الخامس من الوحدة 15! (مجنون! ثوب! قميص!)",
        task_sit_de="verrückt, Kleid, Hemd — zusammen lachen.",
        task_sit_ar="مجنون! ثوب! قميص! — نضحك معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "verrückt (صفة بلا أداة!) وdas Kleid (محايد! والجمع Kleider!) وdas Hemd (محايد! والجمع Hemden!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: verrückt sein! das Kleid tragen!"],
        gap_extra=[("Die ___ ist blau.", "Hose"), ("Der ___ ist neu.", "Schuh"), ("Das ist ___!", "schön")],
        hunt_extra=[("~~das Verrückt ist groß.~~", "Das ist verrückt.", "verrückt (صفة!) بلا أداة ولا جمع!"),
            ("~~der Kleid ist schön.~~", "Das Kleid ist schön.", "das Kleid (محايد!) لا der Kleid!")],
        speak_extra=["hose", "schuh", "schoen"],
        warn=[("das Verrückt!", "~~das Verrückt ist groß.~~", "verrückt!", "Das ist verrückt.", "Das ist ___!", "بلا أداة!",
               "«verrückt» صفة — لا أداة ولا جمع! (خريطة التداخل 10-ي!)"),
              ("der Kleid!", "~~der Kleid ist schön.~~", "das Kleid!", "Das Kleid ist schön.", "___ Kleid ist schön.", "das",
               "العربية: «الثوب» مذكّر! والألمانية: das Kleid (محايد!) (خريطة التداخل 10-ي!)"),
              ("die Hemd!", "~~die Hemd ist weiß.~~", "das Hemd!", "Das Hemd ist weiß.", "___ Hemd ist weiß.", "das",
               "العربية: «القميص» مذكّر! والألمانية: das Hemd (محايد!) (خريطة التداخل 10-ي!)")]),
    "a2-u15-d6": dict(inter=["schreiben", "lesen", "brief"], words=["mail", "e-mail", "mailbox"],
        slug="die-mail", title_de="Die Mail", title_ar="الرسالة",
        line1=("mueller", "Die Mail ist neu: die E-Mail ist kurz und die Mailbox ist voll!", "يوم الاتصال"),
        lines_rest=[
            ("yusuf", "Was ist eine Mail?", "استفسار"),
            ("mueller", "Eine Mail ist eine kurze Nachricht am Computer.", "تعريف"),
            ("yusuf", "Und die E-Mail?", "استفسار"),
            ("lena", "E-Mail ist das längere Wort für Mail.", "تفسير"),
            ("yusuf", "Und die Mailbox?", "استفسار"),
            ("mueller", "Die Mailbox speichert Nachrichten am Telefon.", "مبدأ"),
            ("yusuf", "Gut. Ich schreibe eine Mail.", "إغلاق")],
        ziel_ar="اليوم السادس: الرسالة والإيميل والصندوق!",
        canDo=["يصف الرسالة والإيميل! (die Mail! die E-Mail!)", "يصف الصندوق! (die Mailbox!)"],
        warmup=["schreiben", "lesen"],
        pretest=[("«الرسالة جديدة.»؟", "mail"), ("«الصندوق ممتلئ.»؟", "mailbox")],
        task_goal_de="Mail, E-Mail, Mailbox: Wir schreiben zusammen!",
        task_goal_ar="اليوم السادس (الأخير!) من الوحدة 15! (الرسالة! الإيميل! الصندوق!)",
        task_sit_de="Mail, E-Mail, Mailbox — zusammen schreiben.",
        task_sit_ar="رسالة! إيميل! صندوق! — نكتب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "die Mail (مؤنثة! والجمع Mails!) وdie E-Mail (مؤنثة! والجمع E-Mails!) وdie Mailbox (مؤنثة! والجمع Mailboxen!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Mail schreiben! die Mail lesen!"],
        gap_extra=[("Ich ___ einen Brief.", "schreibe"), ("Er ___ das Buch.", "liest"), ("Der ___ ist alt.", "Brief")],
        hunt_extra=[("~~der Mail ist neu.~~", "Die Mail ist neu.", "die Mail (die! مؤنثة!) لا der Mail!"),
            ("~~das Mailbox ist voll.~~", "Die Mailbox ist voll.", "die Mailbox (die! مؤنثة على -x!) لا das Mailbox!")],
        speak_extra=["schreiben", "lesen", "brief"],
        warn=[("der Mail!", "~~der Mail ist neu.~~", "die Mail!", "Die Mail ist neu.", "___ Mail ist neu.", "die",
               "العربية: «الرسالة» مذكّرة! والألمانية: die Mail (die! مؤنثة!) (خريطة التداخل 10-ي!)"),
              ("das Mailbox!", "~~das Mailbox ist voll.~~", "die Mailbox!", "Die Mailbox ist voll.", "___ Mailbox ist voll.", "die",
               "الألمانية: die Mailbox (die! مؤنثة!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
              ("der E-Mail!", "~~der E-Mail ist kurz.~~", "die E-Mail!", "Die E-Mail ist kurz.", "___ E-Mail ist kurz.", "die",
               "الألمانية: die E-Mail (die! مؤنثة!) — لا der أبداً! (خريطة التداخل 10-ي!)")]),
}

UNIT_NAME = "الوحدة 15 (الكلمات الرسمية!)"

load_review_words()

def duden(word_id, de):
    head = de.split(" ", 1)[1] if " " in de else de
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("é", "e")):
        head = head.replace(a, b)
    return f"https://www.duden.de/rechtschreibung/{head}"


def build_words():
    n_written = 0
    for wid, w in WORDS.items():
        if (W / f"{wid}.json").exists():
            continue  # D251: المدخلات القائمة (المراجعة!) لا تُمس!
        n_written += 1
        day = next(d for d, v in DAYS.items() if wid in v["words"])
        doc = {
            "schemaVersion": "1.0.0", "id": wid, "de": w["de"],
        }
        if w.get("article"):
            doc["article"] = w["article"]
        if w.get("gender"):
            doc["gender"] = w["gender"]
        if w.get("plural") is not None:
            doc["plural"] = w["plural"]
            doc["pluralRuleNote"] = w["pluralRuleNote"]
        doc["ar"] = w["ar"]
        doc["wordClass"] = w["wordClass"]
        doc["phoneticRisks"] = w["phoneticRisks"]
        doc["grammarRisks"] = w["grammarRisks"]
        doc["chunk"] = w.get("wordClass") == "chunk"
        doc["wordFamily"] = w["wordFamily"]
        doc["sampleSentence"] = {"de": w["sample"][0], "ar": w["sample"][1], "sourceLesson": day}
        doc["level"] = "A2"
        doc["unit"] = 15
        doc["goetheList"] = []
        doc["thema"] = "Offizielle Wörter"
        doc["isFunctionWord"] = False
        doc["usedInLessons"] = [day]
        doc["srsCardTypes"] = (["production", "comprehension", "gender", "kollocation"]
                               if w["wordClass"] == "noun" else ["production", "comprehension", "audio"])
        if w.get("kollocation"):
            de, ar, verb = w["kollocation"]
            doc["kollocation"] = {"de": de, "ar": ar, "verb": verb}
        (W / f"{wid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"words written: {n_written} (مراجعة {len(REVIEW_IDS)} بلا مس!)")


def build_dialogues():
    for lid, v in DAYS.items():
        lines = [v["line1"]] + v["lines_rest"]
        doc = {
            "schemaVersion": "1.0.0",
            "id": f"{lid}-{v['slug']}",
            "kind": "dialogue",
            "level": "A2",
            "title": {"de": v["title_de"], "ar": v["title_ar"]},
            "usedIn": [lid],
            "lengthScale": 1.1,
            "lines": [
                {"id": f"a2u15d{lid[-1]}-l{i+1}", "speaker": sp, "text": tx, "direction": dr}
                for i, (sp, tx, dr) in enumerate(lines)
            ],
        }
        (SCRIPTS / f"{lid}-{v['slug']}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"dialogues: {len(DAYS)}")


def build_lessons():
    tpl = json.loads((ROOT / "content/lessons/a2/a2-u8-d1.json").read_text(encoding="utf-8"))
    for lid, v in DAYS.items():
        words = v["words"]
        d = json.loads(json.dumps(tpl))
        d["id"] = lid
        d["level"] = "A2"
        d["unit"] = 15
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
            "storySentenceIds": [f"story-a2-u15-s{d['day']}"],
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
                      "why": " · ".join(f"{gend(w)} {w['ar'][0]} ({w.get('article') or '—'}! {suffix_note(w)})" for w in w3)},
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
            "netzwerkChapter": f"Netzwerk neu A2 — needs-web-verify (D417: لا تخمين حتى مصدر مُتحقَّق!) — مسار B2: {UNIT_NAME} {v['title_ar']}",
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
    art = w.get("article")
    if not art:  # عبارة/صفة بلا أداة: إجابة خاطئة = جملة أخرى لا علاقة لها
        return "Der Stift ist neu."
    bad = {"die": "Der", "der": "Das", "das": "Die"}[art]
    rest = w["sample"][0].split(" ", 1)[1]
    return f"{bad} {rest}"


def wrong2_for(wid):
    w = WORDS[wid]
    art = w.get("article")
    if not art:
        return "Die Klassenarbeit ist morgen."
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
    words = [w for w in v["words"] if WORDS[w].get("article")]
    items = []
    for w in words:
        ww = WORDS[w]
        de = ww["de"]
        art = ww.get("article", "")
        rest = de.split(" ", 1)[1] if " " in de else de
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
            "id": f"story-a2-u15-s{d}", "lessonId": lid,
            "scriptId": f"{lid}-{v['slug']}", "lineId": f"a2u15d{d}-l1",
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
                phrases.append({"de": kol[0], "whyAr": f"المفردة الثابتة ليوم {lid}! (D602)"})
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
    print("A2-U15 generated. Next: npx tsx tools/dialogue-splitter.ts --all")
