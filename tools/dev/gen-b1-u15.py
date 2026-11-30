# -*- coding: utf-8 -*-
"""D603 · بناء b1-u15 «الكلمات الرسمية» (الدفعة الرسمية الثانية!) — 6 دروس × 3 كلمات (18 كلمة رسمية من قائمة goethe-b1!).
الخانة الحرة b1-u15 (قبل b2-u1 مباشرة) — نفس نمط a2-u15 (D602!). goetheList يُشتق بـ goethe-audit --apply (D110!).
الصوت: الجديد فقط ثم node_modules/.bin/tsx tools/dialogue-splitter.ts --all. slugify(de) = المعرّف (D144!) — sich-amuesieren/sich-anstrengen معلَّنان (مثل wie-gehts!)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
W = ROOT / "content/words"
LESSONS = ROOT / "content/lessons/b1"
SCRIPTS = ROOT / "content/audio-scripts"
UPGRADES = ROOT / "content/upgrades/b1-lesson-upgrade.json"
STORY = ROOT / "content/story/b1.json"

# ── كلمات b1-u15: 18 كلمة رسمية من قائمة goethe-b1 (الدفعة الرسمية الثانية!) ─────────
WORDS = {
    "abonnieren": dict(de="abonnieren", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["يشترك (في خدمة!)"], wordClass="verb", phoneticRisks=[], grammarRisks=["trennbar"],
        wordFamily=["abonnement"], kollocation=("eine Zeitung abonnieren", "يشترك في جريدة", "abonnieren"),
        sample=("Ich abonniere eine Zeitung.", "أشترك في جريدة.")),
    "abonnement": dict(de="das Abonnement", article="das", gender="das", plural="die Abonnements",
        pluralRuleNote="قرض فرنسي محايد (das! Abonnement على -ent!) جمعه die Abonnements.",
        ar=["الاشتراك"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["abonnieren"], kollocation=("ein Abonnement haben", "يملك اشتراكًا", "haben"),
        sample=("Das Abonnement ist neu.", "الاشتراك جديد.")),
    "ankuendigen": dict(de="ankündigen", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["يعلن (خبرًا!)"], wordClass="verb", phoneticRisks=[], grammarRisks=["trennbar"],
        wordFamily=[], kollocation=("eine Nachricht ankündigen", "يعلن خبرًا", "ankündigen"),
        sample=("Wir kündigen das Fest an.", "نعلن العيد.")),
    "altenheim": dict(de="das Altenheim", article="das", gender="das", plural="die Altenheime",
        pluralRuleNote="مركّب محايد (das! Alt+Heim!) جمعه die Altenheime.",
        ar=["دار المسنين (الرعاية!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["alt", "heim"], kollocation=("in das Altenheim gehen", "يذهب إلى الدار", "gehen"),
        sample=("Mein Opa ist im Altenheim.", "جدي في دار المسنين.")),
    "angehoerige": dict(de="der Angehörige", article="der", gender="der", plural="die Angehörigen",
        pluralRuleNote="اسم من صفة (n-dekl! مثل der Deutsche!) جمعه die Angehörigen.",
        ar=["القريب (من العائلة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein", "n-deklination"],
        wordFamily=["angehoerig"], kollocation=("ein Angehöriger besuchen", "يزور قريبًا", "besuchen"),
        sample=("Der Angehörige besucht uns.", "يزورنا القريب.")),
    "anwesend": dict(de="anwesend", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["حاضر (في المكان!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[],
        wordFamily=[], kollocation=("anwesend sein", "يكون حاضرًا", "sein"),
        sample=("Alle sind anwesend.", "الجميع حاضر.")),
    "arbeiter": dict(de="der Arbeiter", article="der", gender="der", plural="die Arbeiter",
        pluralRuleNote="مذكّر (der! Arbeiter على -er!) جمعه die Arbeiter بلا تغيير.",
        ar=["العامل"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["arbeit", "arbeiten"], kollocation=("der Arbeiter arbeitet", "العامل يعمل", "arbeiten"),
        sample=("Der Arbeiter arbeitet viel.", "العامل يعمل كثيرًا.")),
    "arbeitslosigkeit": dict(de="die Arbeitslosigkeit", article="die", gender="die", plural="die Arbeitslosigkeiten",
        pluralRuleNote="مؤنثة مجرّدة (die! على -keit!) جمعها die Arbeitslosigkeiten (نادر!).",
        ar=["البطالة (الحالة!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["arbeit", "los"], kollocation=("die Arbeitslosigkeit ist hoch", "البطالة مرتفعة", "sein"),
        sample=("Die Arbeitslosigkeit ist ein Problem.", "البطالة مشكلة.")),
    "bargeld": dict(de="das Bargeld", article="das", gender="das", plural="die Bargelder",
        pluralRuleNote="مركّب محايد (das! Bar+Geld!) جمعه die Bargelder (نادر!).",
        ar=["النقد (المال النقدي!)"], wordClass="noun", phoneticRisks=[], grammarRisks=["needs-ein"],
        wordFamily=["geld", "bar"], kollocation=("mit Bargeld zahlen", "يدفع نقدًا", "zahlen"),
        sample=("Ich zahle mit Bargeld.", "أدفع نقدًا.")),
    "aengstlich": dict(de="ängstlich", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["قلق (خائف!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[],
        wordFamily=["angst"], kollocation=("ängstlich sein", "يكون قلقًا", "sein"),
        sample=("Das Kind ist ängstlich.", "الطفل قلق.")),
    "sich-amuesieren": dict(de="sich amüsieren", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["يستمتع (وقتًا ممتعًا!)"], wordClass="verb", phoneticRisks=[], grammarRisks=["reflexive"],
        wordFamily=[], kollocation=("sich amüsieren", "يستمتع", "amüsieren"),
        sample=("Wir amüsieren uns gut.", "نستمتع جيدًا.")),
    "sich-anstrengen": dict(de="sich anstrengen", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["يبذل جهدًا"], wordClass="verb", phoneticRisks=[], grammarRisks=["reflexive", "trennbar"],
        wordFamily=[], kollocation=("sich anstrengen", "يبذل الجهد", "anstrengen"),
        sample=("Ich streng mich an.", "أبذل جهدًا.")),
    "absolut": dict(de="absolut", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["مطلق (تمامًا!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[],
        wordFamily=[], kollocation=("absolut richtig", "صحيح تمامًا", "sein"),
        sample=("Das ist absolut richtig.", "هذا صحيح تمامًا.")),
    "allgemein": dict(de="allgemein", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["عام (غير خاص!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[],
        wordFamily=[], kollocation=("allgemein bekannt", "معروف عمومًا", "sein"),
        sample=("Das ist allgemein bekannt.", "هذا معروف عمومًا.")),
    "alternativ": dict(de="alternativ", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["بديل (آخر!)"], wordClass="adjective", phoneticRisks=[], grammarRisks=[],
        wordFamily=[], kollocation=("alternativ sein", "يكون بديلًا", "sein"),
        sample=("Das ist eine alternative Lösung.", "هذا حل بديل.")),
    "abwaerts": dict(de="abwärts", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["إلى الأسفل"], wordClass="adverb", phoneticRisks=[], grammarRisks=[],
        wordFamily=["ab"], kollocation=("abwärts gehen", "ينزل", "gehen"),
        sample=("Die Straße geht abwärts.", "الشارع ينزل.")),
    "aufwaerts": dict(de="aufwärts", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["إلى الأعلى"], wordClass="adverb", phoneticRisks=[], grammarRisks=[],
        wordFamily=["auf"], kollocation=("aufwärts gehen", "يصعد", "gehen"),
        sample=("Der Weg geht aufwärts.", "الطريق يصعد.")),
    "atmen": dict(de="atmen", article=None, gender=None, plural=None, pluralRuleNote=None,
        ar=["يتنفس"], wordClass="verb", phoneticRisks=[], grammarRisks=[],
        wordFamily=[], kollocation=("schnell atmen", "يتنفس بسرعة", "atmen"),
        sample=("Er atmet schnell.", "يتنفس بسرعة.")),
}

DAYS = {
    "b1-u15-d1": dict(inter=["telefon", "zeitung", "schreiben"], words=["abonnieren", "abonnement", "ankuendigen"],
        slug="das-abonnement", title_de="Das Abonnement", title_ar="الاشتراك",
        line1=("lena", "Ich abonniere eine Zeitung: das Abonnement ist neu und wir kündigen das Fest an!", "يوم الاشتراك"),
        lines_rest=[
            ("yusuf", "Was heißt abonnieren?", "استفسار"),
            ("lena", "Abonnieren heißt: jeden Monat etwas bekommen und zahlen.", "تعريف"),
            ("yusuf", "Und das Abonnement?", "استفسار"),
            ("mueller", "Das Abonnement ist der Vertrag dafür.", "تفسير"),
            ("yusuf", "Und ankündigen?", "استفسار"),
            ("lena", "Ankündigen heißt: ein Stück Wahrheit vorher sagen.", "مبدأ"),
            ("yusuf", "Gut. Ich abonniere eine Zeitung.", "إغلاق")],
        ziel_ar="اليوم الأول: الاشتراك والإعلان!",
        canDo=["يصف الاشتراك! (das Abonnement! abonnieren!)", "يعلن خبرًا! (ankündigen!)"],
        warmup=["telefon", "zeitung"],
        pretest=[("«الاشتراك جديد.»؟", "abonnement"), ("«نعلن العيد.»؟", "ankuendigen")],
        task_goal_de="Abonnieren, Abonnement, ankündigen: Wir abonnieren zusammen!",
        task_goal_ar="اليوم الأول من الوحدة 15 (الكلمات الرسمية B1!)! (اشترك! عقد! أعلِن!)",
        task_sit_de="Abonnieren, Abonnement, ankündigen — zusammen abonnieren.",
        task_sit_ar="اشتراك! عقد! إعلان! — نشترك معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "abonnieren (فعل منفصل! abonniert ab!) وdas Abonnement (محايد! والجمع Abonnements!) وankündigen (فعل منفصل! kündigt an!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: eine Zeitung abonnieren! ein Abonnement haben!"],
        gap_extra=[("Er ___ am Telefon.", "spricht"), ("Die ___ ist alt.", "Zeitung"), ("Ich ___ einen Brief.", "schreibe")],
        hunt_extra=[("~~Ich abonniere eine Zeitung ab.~~", "Ich abonniere eine Zeitung.", "abonnieren (فعل منفصل!) ينفصل في آخر الجملة فقط — لا «abonnieren ... ab» هنا!"),
            ("~~das Abonnement ist neu.~~", "Das Abonnement ist neu.", "das Abonnement (محايد!) لا der Abonnement!")],
        speak_extra=["telefon", "zeitung", "schreiben"],
        warn=[("der Abonnement!", "~~der Abonnement ist neu.~~", "das Abonnement!", "Das Abonnement ist neu.", "___ Abonnement ist neu.", "das",
               "العربية: «العقد/الاشتراك» مذكّر! والألمانية: das Abonnement (محايد! قرض فرنسي!) (خريطة التداخل 10‑ي!)"),
              ("die Abonnement!", "~~die Abonnement ist neu.~~", "das Abonnement!", "Das Abonnement ist neu.", "___ Abonnement ist neu.", "das",
               "الألمانية: das Abonnement (محايد!) — لا die أبداً! (خريطة التداخل 10‑ي!)"),
              ("das Zeitung!", "~~das Zeitung ist alt.~~", "die Zeitung!", "Die Zeitung ist alt.", "___ Zeitung ist alt.", "die",
               "العربية: «الجريدة» محايدة! والألمانية: die Zeitung (die! مؤنثة!) (خريطة التداخل 10‑ي!)")]),
    "b1-u15-d2": dict(inter=["familie", "mutter", "vater"], words=["altenheim", "angehoerige", "anwesend"],
        slug="das-altenheim", title_de="Das Altenheim", title_ar="دار المسنين",
        line1=("mueller", "Mein Opa ist im Altenheim: die Angehörigen sind anwesend und die Familie ist groß!", "يوم العائلة"),
        lines_rest=[
            ("yusuf", "Was ist ein Altenheim?", "استفسار"),
            ("mueller", "Ein Altenheim ist ein Haus für alte Menschen.", "تعريف"),
            ("yusuf", "Und die Angehörigen?", "استفسار"),
            ("lena", "Angehörige sind die Menschen aus der Familie.", "تفسير"),
            ("yusuf", "Und anwesend?", "استفسار"),
            ("mueller", "Anwesend heißt: hier und nicht weg.", "مبدأ"),
            ("yusuf", "Gut. Die Familie ist anwesend.", "إغلاق")],
        ziel_ar="اليوم الثاني: الدار والأقارب والحضور!",
        canDo=["يصف الدار والعائلة! (das Altenheim! der Angehörige!)", "يصف الحضور! (anwesend!)"],
        warmup=["familie", "mutter"],
        pretest=[("«جدي في دار المسنين.»؟", "altenheim"), ("«الجميع حاضر.»؟", "anwesend")],
        task_goal_de="Altenheim, Angehörige, anwesend: Wir sind zusammen!",
        task_goal_ar="اليوم الثاني من الوحدة 15! (الدار! القريب! الحضور!)",
        task_sit_de="Altenheim, Angehörige, anwesend — zusammen sein.",
        task_sit_ar="دار! قريب! حاضر! — نكون معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "das Altenheim (محايد! والجمع Altenheime!) وdie Angehörige (مؤنثة! والجمع Angehörigen!) وanwesend (صفة بلا أداة!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: in das Altenheim gehen! anwesend sein!"],
        gap_extra=[("Meine ___ ist nett.", "Mutter"), ("Mein ___ ist groß.", "Vater"), ("Die ___ ist zusammen.", "Familie")],
        hunt_extra=[("~~der Altenheim ist groß.~~", "Das Altenheim ist groß.", "das Altenheim (محايد! مركّب على Heim!) لا der Altenheim!"),
            ("~~das Angehörige kommt.~~", "Die Angehörige kommt.", "die Angehörige (مذكّر! n-dekl!) لا das Angehörige!")],
        speak_extra=["familie", "mutter", "vater"],
        warn=[("der Altenheim!", "~~der Altenheim ist groß.~~", "das Altenheim!", "Das Altenheim ist groß.", "___ Altenheim ist groß.", "das",
               "العربية: «الدار» مؤنثة! والألمانية: das Altenheim (محايد! مركّب!) (خريطة التداخل 10‑ي!)"),
              ("das Angehörige!", "~~das Angehörige kommt.~~", "der Angehörige!", "Die Angehörige kommt.", "___ Angehörige kommt.", "der",
               "العربية: «القريب» محايد! والألمانية: die Angehörige (مذكّر! اسم من صفة!) (خريطة التداخل 10‑ي!)"),
              ("der Familie!", "~~der Familie ist groß.~~", "die Familie!", "Die Familie ist groß.", "___ Familie ist groß.", "die",
               "الألمانية: die Familie (die! مؤنثة على -ie!) — لا der أبداً! (خريطة التداخل 10‑ي!)")]),
    "b1-u15-d3": dict(inter=["arbeit", "geld", "bezahlen"], words=["arbeiter", "arbeitslosigkeit", "bargeld"],
        slug="der-arbeiter", title_de="Der Arbeiter", title_ar="العامل",
        line1=("lena", "Der Arbeiter arbeitet: die Arbeitslosigkeit ist hoch und ich zahle mit Bargeld!", "يوم العمل"),
        lines_rest=[
            ("yusuf", "Wer ist der Arbeiter?", "استفسار"),
            ("lena", "Der Arbeiter macht die schwere Arbeit.", "تعريف"),
            ("yusuf", "Und die Arbeitslosigkeit?", "استفسار"),
            ("mueller", "Arbeitslosigkeit heißt: viele Menschen haben keine Arbeit.", "تفسير"),
            ("yusuf", "Und Bargeld?", "استفسار"),
            ("lena", "Bargeld ist das Geld in der Hand.", "مبدأ"),
            ("yusuf", "Gut. Ich zahle mit Bargeld.", "إغلاق")],
        ziel_ar="اليوم الثالث: العامل والبطالة والنقد!",
        canDo=["يصف العامل والعمل! (der Arbeiter! die Arbeitslosigkeit!)", "يصف الدفع النقدي! (das Bargeld!)"],
        warmup=["arbeit", "geld"],
        pretest=[("«العامل يعمل كثيرًا.»؟", "arbeiter"), ("«أدفع نقدًا.»؟", "bargeld")],
        task_goal_de="Arbeiter, Arbeitslosigkeit, Bargeld: Wir arbeiten zusammen!",
        task_goal_ar="اليوم الثالث من الوحدة 15! (عامل! بطالة! نقد!)",
        task_sit_de="Arbeiter, Arbeitslosigkeit, Bargeld — zusammen arbeiten.",
        task_sit_ar="عامل! بطالة! نقد! — نعمل معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "der Arbeiter (مذكّر! والجمع Arbeiter!) وdie Arbeitslosigkeit (مؤنثة على -keit!) وdas Bargeld (محايد! مركّب على Geld!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: der Arbeiter arbeitet! mit Bargeld zahlen!"],
        gap_extra=[("Die ___ ist schwer.", "Arbeit"), ("Das ___ ist grün.", "Geld"), ("Ich ___ mit Karte.", "bezahle")],
        hunt_extra=[("~~die Arbeiter arbeitet.~~", "Der Arbeiter arbeitet.", "der Arbeiter (مذكّر!) لا die Arbeiter!"),
            ("~~das Arbeitslosigkeit ist hoch.~~", "Die Arbeitslosigkeit ist hoch.", "die Arbeitslosigkeit (die! مؤنثة!) لا das Arbeitslosigkeit!")],
        speak_extra=["arbeit", "geld", "bezahlen"],
        warn=[("die Arbeiter!", "~~die Arbeiter arbeitet.~~", "der Arbeiter!", "Der Arbeiter arbeitet.", "___ Arbeiter arbeitet.", "der",
               "العربية: «العامل» محايد! والألمانية: der Arbeiter (der! مذكّر!) (خريطة التداخل 10‑ي!)"),
              ("das Arbeitslosigkeit!", "~~das Arbeitslosigkeit ist hoch.~~", "die Arbeitslosigkeit!", "Die Arbeitslosigkeit ist hoch.", "___ Arbeitslosigkeit ist hoch.", "die",
               "الألمانية: die Arbeitslosigkeit (die! مؤنثة على -keit!) — لا das أبداً! (خريطة التداخل 10‑ي!)"),
              ("der Bargeld!", "~~der Bargeld ist grün.~~", "das Bargeld!", "Das Bargeld ist grün.", "___ Bargeld ist grün.", "das",
               "العربية: «النقود» جمع مذكّر! والألمانية: das Bargeld (محايد! مركّب!) (خريطة التداخل 10‑ي!)")]),
    "b1-u15-d4": dict(inter=["angst", "kind", "glueck"], words=["aengstlich", "sich-amuesieren", "sich-anstrengen"],
        slug="sich-amuesieren", title_de="sich amüsieren", title_ar="الاستمتاع",
        line1=("mueller", "Das Kind ist ängstlich: wir amüsieren uns und strengen uns an!", "يوم المشاعر"),
        lines_rest=[
            ("yusuf", "Was heißt sich amüsieren?", "استفسار"),
            ("mueller", "Sich amüsieren heißt: eine gute Zeit haben.", "تعريف"),
            ("yusuf", "Und ängstlich?", "استفسار"),
            ("lena", "Ängstlich heißt: Angst haben und nicht ruhig sein.", "تفسير"),
            ("yusuf", "Und sich anstrengen?", "استفسار"),
            ("mueller", "Sich anstrengen heißt: viel Arbeit machen.", "مبدأ"),
            ("yusuf", "Gut. Wir amüsieren uns!", "إغلاق")],
        ziel_ar="اليوم الرابع: القلق والاستمتاع والجهد!",
        canDo=["يصف الاستمتاع والجهد! (sich amüsieren! sich anstrengen!)", "يصف القلق! (ängstlich!)"],
        warmup=["angst", "kind"],
        pretest=[("«نستمتع جيدًا.»؟", "sich-amuesieren"), ("«الطفل قلق.»؟", "aengstlich")],
        task_goal_de="ängstlich, sich amüsieren, sich anstrengen: Wir machen zusammen!",
        task_goal_ar="اليوم الرابع من الوحدة 15! (قلق! استمتع! ابذل!)",
        task_sit_de="ängstlich, sich amüsieren, sich anstrengen — zusammen machen.",
        task_sit_ar="قلق! استمتاع! جهد! — نفعل معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "ängstlich (صفة!) وsich amüsieren وsich anstrengen (فعلان انعكاسيان! sich دائمًا!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: sich amüsieren! sich anstrengen!"],
        gap_extra=[("Die ___ ist klein.", "Angst"), ("Das ___ ist jung.", "Kind"), ("Das ___ ist groß.", "Glück")],
        hunt_extra=[("~~Wir amüsieren gut.~~", "Wir amüsieren uns gut.", "sich amüsieren (انعكاسي!) — sich ضرورية دائمًا!"),
            ("~~Ich anstreng mich an.~~", "Ich streng mich an.", "sich anstrengen (منفصل + انعكاسي!) — الفعل ينفصل: streng ... an!")],
        speak_extra=["angst", "kind", "glueck"],
        warn=[("ohne sich!", "~~Wir amüsieren gut.~~", "sich amüsieren!", "Wir amüsieren uns gut.", "Wir ___ uns gut.", "amüsieren",
               "«sich amüsieren» انعكاسي — sich ضرورية! (خريطة التداخل 10‑ي!)"),
              ("das Angst!", "~~das Angst ist klein.~~", "die Angst!", "Die Angst ist klein.", "___ Angst ist klein.", "die",
               "العربية: «الخوف» محايد! والألمانية: die Angst (die! مؤنثة!) (خريطة التداخل 10‑ي!)"),
              ("der Kind!", "~~der Kind ist jung.~~", "das Kind!", "Das Kind ist jung.", "___ Kind ist jung.", "das",
               "العربية: «الطفل» مذكّر! والألمانية: das Kind (محايد!) (خريطة التداخل 10‑ي!)")]),
    "b1-u15-d5": dict(inter=["wichtig", "einfach", "richtig"], words=["absolut", "allgemein", "alternativ"],
        slug="absolut", title_de="absolut", title_ar="تمامًا",
        line1=("lena", "Das ist absolut richtig: die Lösung ist allgemein und die Alternative ist einfach!", "يوم الوصف"),
        lines_rest=[
            ("yusuf", "Was heißt absolut?", "استفسار"),
            ("lena", "Absolut heißt: ganz und gar, hundert Prozent.", "تعريف"),
            ("yusuf", "Und allgemein?", "استفسار"),
            ("mueller", "Allgemein heißt: für alle und nicht für einen.", "تفسير"),
            ("yusuf", "Und alternativ?", "استفسار"),
            ("lena", "Alternativ heißt: eine andere Wahl.", "مبدأ"),
            ("yusuf", "Gut. Das ist absolut klar.", "إغلاق")],
        ziel_ar="اليوم الخامس: التمام والعموم والبديل!",
        canDo=["يصف التمام والعموم! (absolut! allgemein!)", "يصف البديل! (alternativ!)"],
        warmup=["wichtig", "einfach"],
        pretest=[("«هذا صحيح تمامًا.»؟", "absolut"), ("«هذا حل بديل.»؟", "alternativ")],
        task_goal_de="absolut, allgemein, alternativ: Wir beschreiben zusammen!",
        task_goal_ar="اليوم الخامس من الوحدة 15! (تمامًا! عام! بديل!)",
        task_sit_de="absolut, allgemein, alternativ — zusammen beschreiben.",
        task_sit_ar="تمامًا! عام! بديل! — نصف معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "absolut وallgemein وalternativ (صفات! بلا أداة! وتُنوَّن مثل كل الصفات!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: absolut richtig! allgemein bekannt!"],
        gap_extra=[("Das ist ___ wichtig.", "sehr"), ("Das ist ___ richtig.", "ganz"), ("Das ist ___ einfach.", "wirklich")],
        hunt_extra=[("~~das absolut ist richtig.~~", "Das ist absolut richtig.", "absolut (صفة/ظرف!) بلا أداة!"),
            ("~~der allgemein Satz.~~", "Der allgemeine Satz.", "allgemein (صفة!) تتغيّر قبل الاسم: ein allgemeiner Satz!")],
        speak_extra=["wichtig", "einfach", "richtig"],
        warn=[("das absolut!", "~~das absolut ist richtig.~~", "absolut!", "Das ist absolut richtig.", "Das ist ___ richtig.", "بلا أداة!",
               "«absolut» صفة/ظرف — لا أداة ولا جمع! (خريطة التداخل 10‑ي!)"),
              ("die absolut!", "~~die absolut ist richtig.~~", "absolut!", "Das ist absolut richtig.", "Das ist ___ richtig.", "بلا أداة!",
               "«absolut» لا تتغيّر أبداً مع الأداة — صفة بلا أداة! (خريطة التداخل 10‑ي!)"),
              ("der allgemein!", "~~der allgemein Satz.~~", "allgemein!", "Der allgemeine Satz.", "Der ___ Satz.", "allgemeine",
               "«allgemein» صفة — تتغيّن قبل الاسم! (خريطة التداخل 10‑ي!)")]),
    "b1-u15-d6": dict(inter=["hoch", "strasse", "kopf"], words=["abwaerts", "aufwaerts", "atmen"],
        slug="abwaerts", title_de="abwärts", title_ar="إلى الأسفل",
        line1=("mueller", "Die Straße geht abwärts: der Weg geht aufwärts und wir atmen tief!", "يوم الاتجاهات"),
        lines_rest=[
            ("yusuf", "Was heißt abwärts?", "استفسار"),
            ("mueller", "Abwärts heißt: nach unten.", "تعريف"),
            ("yusuf", "Und aufwärts?", "استفسار"),
            ("lena", "Aufwärts heißt: nach oben.", "تفسير"),
            ("yusuf", "Und atmen?", "استفسار"),
            ("mueller", "Atmen heißt: Luft durch die Nase und den Mund nehmen.", "مبدأ"),
            ("yusuf", "Gut. Wir atmen tief.", "إغلاق")],
        ziel_ar="اليوم السادس (الأخير!): النزول والصعود والتنفس!",
        canDo=["يصف الاتجاهين! (abwärts! aufwärts!)", "يصف التنفس! (atmen!)"],
        warmup=["hoch", "strasse"],
        pretest=[("«الشارع ينزل.»؟", "abwaerts"), ("«يتنفس بسرعة.»؟", "atmen")],
        task_goal_de="abwärts, aufwärts, atmen: Wir gehen zusammen!",
        task_goal_ar="اليوم السادس (الأخير!) من الوحدة 15! (نزول! صعود! تنفس!)",
        task_sit_de="abwärts, aufwärts, atmen — zusammen gehen.",
        task_sit_ar="نزول! صعود! تنفس! — نذهب معًا!",
        task_success=["كلمات اليوم الثلاث كلها في التدريب!",
            "abwärts وaufwärts (ظرفان! بلا أداة ولا جمع!) وatmen (فعل!)",
            "الكلام أولًا ثم التقييم!",
            "المفردات الثابتة: abwärts gehen! aufwärts gehen! schnell atmen!"],
        gap_extra=[("Die ___ ist lang.", "Straße"), ("Der Berg ist ___.", "hoch"), ("Mein ___ tut weh.", "Kopf")],
        hunt_extra=[("~~das abwärts geht.~~", "Die Straße geht abwärts.", "abwärts (ظرف!) بلا أداة!"),
            ("~~der aufwärts Weg.~~", "Der Weg geht aufwärts.", "aufwärts (ظرف!) — لا يسبق الاسم أبداً!")],
        speak_extra=["hoch", "strasse", "kopf"],
        warn=[("das abwärts!", "~~das abwärts geht.~~", "abwärts!", "Die Straße geht abwärts.", "Die Straße geht ___.", "بلا أداة!",
               "«abwärts» ظرف — لا أداة ولا جمع! (خريطة التداخل 10‑ي!)"),
              ("die aufwärts!", "~~die aufwärts geht.~~", "aufwärts!", "Der Weg geht aufwärts.", "Der Weg geht ___.", "بلا أداة!",
               "«aufwärts» ظرف — لا أداة ولا جمع! (خريطة التداخل 10‑ي!)"),
              ("das Straße!", "~~das Straße ist lang.~~", "die Straße!", "Die Straße ist lang.", "___ Straße ist lang.", "die",
               "العربية: «الطريق/الشارع» محايد! والألمانية: die Straße (die! مؤنثة!) (خريطة التداخل 10‑ي!)")]),
}

UNIT_NAME = "الوحدة 15 (الكلمات الرسمية B1!)"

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
        doc["level"] = "B1"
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
    print(f"words written: {n_written}")


def build_dialogues():
    for lid, v in DAYS.items():
        lines = [v["line1"]] + v["lines_rest"]
        doc = {
            "schemaVersion": "1.0.0",
            "id": f"{lid}-{v['slug']}",
            "kind": "dialogue",
            "level": "B1",
            "title": {"de": v["title_de"], "ar": v["title_ar"]},
            "usedIn": [lid],
            "lengthScale": 1.1,
            "lines": [
                {"id": f"b1u15d{lid[-1]}-l{i+1}", "speaker": sp, "text": tx, "direction": dr}
                for i, (sp, tx, dr) in enumerate(lines)
            ],
        }
        (SCRIPTS / f"{lid}-{v['slug']}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"dialogues: {len(DAYS)}")


def build_lessons():
    tpl = json.loads((ROOT / "content/lessons/b1/b1-u8-d1.json").read_text(encoding="utf-8"))
    for lid, v in DAYS.items():
        words = v["words"]
        d = json.loads(json.dumps(tpl))
        d["id"] = lid
        d["level"] = "B1"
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
            "storySentenceIds": [f"story-b1-u15-s{d['day']}"],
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
            "netzwerkChapter": f"Netzwerk neu B1 — needs-web-verify (D417: لا تخمين حتى مصدر مُتحقَّق!) — مسار B2: {UNIT_NAME} {v['title_ar']}",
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
            "id": f"story-b1-u15-s{d}", "lessonId": lid,
            "scriptId": f"{lid}-{v['slug']}", "lineId": f"b1u15d{d}-l1",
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
                phrases.append({"de": kol[0], "whyAr": f"المفردة الثابتة ليوم {lid}! (D603)"})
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
    print("B1-U15 generated. Next: npx tsx tools/dialogue-splitter.ts --all")
