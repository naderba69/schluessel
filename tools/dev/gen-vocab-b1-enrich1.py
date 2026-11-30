#!/usr/bin/env python3
# tools/dev/gen-vocab-b1-enrich1.py — الدفعة 558 · D604: الغنيات التدريجية B1 — الدفعة الأولى (u1+u2 · +32 كلمة!).
# برنامج الغنيات: كلمات goethe-b1 رسمية غير مغطاة تُدرَج في دروس u1..u12 (d1-d5 → 18 · d6 → 6!) — نمط D586–D593.
# u1 «الوصول إلى العمل» (15/15/15/15/16/4 → 18/18/18/18/18/6 = +16) · u2 «البحث عن سكن» (+16) — الميزانية B1 متجاوزة عمداً (التغطية الرسمية هدف المالك 2026-11-29!)
# آلة: specs → tools/word-entry-generator.ts + ترقيع الدروس (نفس gen-vocab-b1-gap5!).
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORDS = [
  # ═══ u1 «الوصول إلى العمل» (+16): d1 +3 · d2 +3 · d3 +3 · d4 +3 · d5 +2 · d6 +2 ═══
  dict(id="bau", unit=1, day=1, wordClass="noun", de="der Bau", article="der", gender="der",
       plural="die Bauten",
       pluralRuleNote="مذكّر (der!) وجمعه die Bauten (شاذ قصير!).",
       ar=["الورشة (البناء)"],
       sample=("Der Bau ist hier.", "الورشة هنا."),
       gap=("Der ___ ist hier. (الورشة!)", "Bau"),
       hunt=("~~die Bau ist hier~~", "der Bau ist hier"),
       hunt_why="الألمانية: der Bau (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="tanken", unit=1, day=1, wordClass="verb", de="tanken", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (tankt, tankte, hat getankt) — بلا جمع.",
       ar=["يُزوّد بالوقود"],
       sample=("Wir tanken das Auto.", "نُزوّد السيارة بالوقود."),
       gap=("Wir ___ das Auto. (نُزوّد بالوقود!)", "tanken"),
       hunt=("~~Wir tankst das Auto~~", "Wir tanken das Auto"),
       hunt_why="الفعل tanken: ich tanke · du tankst · er/sie tankt — مع wir يبقى tanken! (خريطة التداخل 10-ي!)"),
  dict(id="spur", unit=1, day=1, wordClass="noun", de="die Spur", article="die", gender="die",
       plural="die Spuren",
       pluralRuleNote="مؤنثة (die!) وجمعها die Spuren (علامة -n!).",
       ar=["المسار (الخط)"],
       sample=("Die Spur ist frei.", "المسار مفتوح."),
       gap=("Die ___ ist frei. (المسار!)", "Spur"),
       hunt=("~~der Spur ist frei~~", "die Spur ist frei"),
       hunt_why="الألمانية: die Spur (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="ueberqueren", unit=1, day=2, wordClass="verb", de="überqueren", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (überquert, überquerte, hat überquert) — بلا جمع.",
       ar=["يَعبُر (الشارع!)"],
       sample=("Wir überqueren die Straße.", "نعبر الشارع."),
       gap=("Wir ___ die Straße. (نعبُر!)", "überqueren"),
       hunt=("~~Wir überquerst die Straße~~", "Wir überqueren die Straße"),
       hunt_why="الفعل überqueren: ich überquere · du überquerst · er/sie überquert — مع wir يبقى überqueren! (خريطة التداخل 10-ي!)"),
  dict(id="fussgaengerzone", unit=1, day=2, wordClass="noun", de="die Fußgängerzone", article="die", gender="die",
       plural="die Fußgängerzonen",
       pluralRuleNote="مركّبة (Fußgänger+Zone) مؤنثة (die! -e!) وجمعها die Fußgängerzonen (علامة -n!).",
       ar=["منطقة المشاة"],
       sample=("Die Fußgängerzone ist ruhig.", "منطقة المشاة هادئة."),
       gap=("Die ___ ist ruhig. (منطقة المشاة!)", "Fußgängerzone"),
       hunt=("~~der Fußgängerzone ist ruhig~~", "die Fußgängerzone ist ruhig"),
       hunt_why="الألمانية: die Fußgängerzone (die! مركّبة مؤنثة!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="bremsen", unit=1, day=2, wordClass="verb", de="bremsen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (bremst, bremste, hat gebremst) — بلا جمع.",
       ar=["يُفرمل (يوقف!)"],
       sample=("Das Auto bremst.", "السيارة تُفرمل."),
       gap=("Das Auto ___. (تُفرمل!)", "bremst"),
       hunt=("~~Das Auto bremse~~", "Das Auto bremst"),
       hunt_why="الفعل bremsen: ich bremse · du bremst · er/sie bremst — مع er/sie يصبح bremst! (خريطة التداخل 10-ي!)"),
  dict(id="terminkalender", unit=1, day=3, wordClass="noun", de="der Terminkalender", article="der", gender="der",
       plural="die Terminkalender",
       pluralRuleNote="مركّب (Termin+Kalender) مذكّر (der!) وجمعه die Terminkalender (علامة «-» = مطابق!).",
       ar=["روزنامة المواعيد"],
       sample=("Der Terminkalender ist voll.", "روزنامة المواعيد ممتلئة."),
       gap=("Der ___ ist voll. (روزنامة المواعيد!)", "Terminkalender"),
       hunt=("~~die Terminkalender ist voll~~", "der Terminkalender ist voll"),
       hunt_why="الألمانية: der Terminkalender (der! مركّب!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="kopierer", unit=1, day=3, wordClass="noun", de="der Kopierer", article="der", gender="der",
       plural="die Kopierer",
       pluralRuleNote="مذكّر (der!) وجمعه die Kopierer (علامة «-» = مطابق!) — اسم فاعل على -er.",
       ar=["آلة النسخ"],
       sample=("Der Kopierer ist kaputt.", "آلة النسخ معطّلة."),
       gap=("Der ___ ist kaputt. (آلة النسخ!)", "Kopierer"),
       hunt=("~~die Kopierer ist kaputt~~", "der Kopierer ist kaputt"),
       hunt_why="الألمانية: der Kopierer (der! -er مذكّر!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="ausrichten", unit=1, day=3, wordClass="verb", de="ausrichten", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل منفصل (richtet aus, richtete aus, hat ausgerichtet) — بلا جمع.",
       ar=["يُبلّغ (رسالة!)"],
       sample=("Ich möchte die Nachricht ausrichten.", "أُبلّغ الرسالة."),
       gap=("Ich möchte die Nachricht ___. (أُبلّغ!)", "ausrichten"),
       hunt=("~~Ich möchte die Nachricht ausrichte~~", "Ich richte die Nachricht aus"),
       hunt_why="الفعل ausrichten منفصل — مع möchte يبقى في آخر الجملة: möchte ... ausrichten! (خريطة التداخل 10-ي!)"),
  dict(id="abmachen", unit=1, day=4, wordClass="verb", de="abmachen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل منفصل (macht ab, machte ab, hat abgemacht) — بلا جمع.",
       ar=["يَتَّفق على (يُنظّم!)"],
       sample=("Wir möchten einen Termin abmachen.", "نتّفق على موعد."),
       gap=("Wir möchten einen Termin ___. (نتّفق!)", "abmachen"),
       hunt=("~~Wir möchten einen Termin abmachen ab~~", "Wir machen einen Termin ab"),
       hunt_why="الفعل abmachen منفصل — مع möchte يبقى في آخر الجملة: möchte ... abmachen! (خريطة التداخل 10-ي!)"),
  dict(id="bestrafen", unit=1, day=4, wordClass="verb", de="bestrafen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (bestraft, bestrafte, hat bestraft) — بلا جمع.",
       ar=["يُعاقِب"],
       sample=("Die Polizei bestraft den Fahrer.", "الشرطة تُعاقب السائق."),
       gap=("Die Polizei ___ den Fahrer. (تُعاقب!)", "bestraft"),
       hunt=("~~Die Polizei bestrafen den Fahrer~~", "Die Polizei bestraft den Fahrer"),
       hunt_why="الفعل bestrafen: ich bestrafe · du bestrafst · er/sie bestraft — مع sie (الشرطة!) يصبح bestraft! (خريطة التداخل 10-ي!)"),
  dict(id="beschaedigen", unit=1, day=4, wordClass="verb", de="beschädigen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (beschädigt, beschädigte, hat beschädigt) — بلا جمع.",
       ar=["يُتلف (يُضرّ!)"],
       sample=("Das Wetter beschädigt das Auto.", "العاصفة تُتلف السيارة."),
       gap=("Der Sturm ___ das Auto. (تُتلف!)", "beschädigt"),
       hunt=("~~Der Sturm beschädigen das Auto~~", "Der Sturm beschädigt das Auto"),
       hunt_why="الفعل beschädigen: ich beschädige · du beschädigst · er/sie beschädigt — مع er/sie يصبح beschädigt! (خريطة التداخل 10-ي!)"),
  dict(id="aerger", unit=1, day=5, wordClass="noun", de="der Ärger", article="der", gender="der",
       plural="-",
       pluralRuleNote="يُستعمل عادةً بلا جمع: der Ärger.",
       ar=["الغيظ (الانزعاج!)"],
       sample=("Der Ärger ist groß!", "الغيظ كبير!"),
       gap=("Der ___ ist groß! (الغيظ!)", "Ärger"),
       hunt=("~~die Ärger ist groß~~", "der Ärger ist groß"),
       hunt_why="الألمانية: der Ärger (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="ausschliesslich", unit=1, day=5, wordClass="adverb", de="ausschließlich", article=None, gender=None,
       plural=None,
       pluralRuleNote="ظرف/صفة (ausschließlich) — بلا أداة ولا جمع.",
       ar=["حصريًا (فقط!)"],
       sample=("Wir sprechen ausschließlich hier.", "هذا ينطبق هنا حصريًا."),
       gap=("Wir sprechen ___ hier. (حصريًا!)", "ausschließlich"),
       hunt=("~~Wir ausschließlich sprechen hier.~~", "Das gilt ausschließlich hier"),
       hunt_why="«ausschließlich» ظرف — يأتي قرب الفعل لا قبله! (خريطة التداخل 10-ي!) (خريطة التداخل 10-ي!)"),
  dict(id="verkehrszeichen", unit=1, day=6, wordClass="noun", de="das Verkehrszeichen", article="das", gender="das",
       plural="die Verkehrszeichen",
       pluralRuleNote="مركّب (Verkehr+Zeichen) محايد (das!) وجمعه die Verkehrszeichen (علامة «-» = مطابق!).",
       ar=["لافتة المرور"],
       sample=("Das Verkehrszeichen ist wichtig.", "لافتة المرور مهمة."),
       gap=("Das ___ ist wichtig. (لافتة المرور!)", "Verkehrszeichen"),
       hunt=("~~der Verkehrszeichen ist wichtig~~", "das Verkehrszeichen ist wichtig"),
       hunt_why="الألمانية: das Verkehrszeichen (das! مركّب محايد!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="hupen", unit=1, day=6, wordClass="verb", de="hupen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (hupt, hupte, hat gehupt) — بلا جمع.",
       ar=["يُبوق (بالسيارة!)"],
       sample=("Das Auto hupt.", "السيارة تُبوق."),
       gap=("Das Auto ___. (تُبوق!)", "hupt"),
       hunt=("~~Das Auto hupen~~", "Das Auto hupt"),
       hunt_why="الفعل hupen: ich hupe · du hupst · er/sie hupt — مع er/sie يصبح hupt! (خريطة التداخل 10-ي!)"),
  # ═══ u2 «البحث عن سكن» (+16): d1 +3 · d2 +3 · d3 +3 · d4 +3 · d5 +2 · d6 +2 ═══
  dict(id="bewohner", unit=2, day=1, wordClass="noun", de="der Bewohner", article="der", gender="der",
       plural="die Bewohner",
       pluralRuleNote="مذكّر (der!) وجمعه die Bewohner (علامة «-» = مطابق!) — والمؤنث die Bewohnerin.",
       ar=["الساكن (المقيم!)"],
       sample=("Der Bewohner wohnt hier.", "الساكن يسكن هنا."),
       gap=("Der ___ wohnt hier. (الساكن!)", "Bewohner"),
       hunt=("~~die Bewohner wohnt hier~~", "der Bewohner wohnt hier"),
       hunt_why="الألمانية: der Bewohner (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="einrichten", unit=2, day=1, wordClass="verb", de="einrichten", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل منفصل (richtet ein, richtete ein, hat eingerichtet) — بلا جمع.",
       ar=["يُجهّز (السكن!)"],
       sample=("Wir möchten die Wohnung einrichten.", "نُجهّز الشقة."),
       gap=("Wir möchten die Wohnung ___. (نُجهّز!)", "einrichten"),
       hunt=("~~Wir möchten die Wohnung einrichten ein~~", "Wir richten die Wohnung ein"),
       hunt_why="الفعل einrichten منفصل — مع möchte يبقى في آخر الجملة: möchte ... einrichten! (خريطة التداخل 10-ي!)"),
  dict(id="vermietung", unit=2, day=1, wordClass="noun", de="die Vermietung", article="die", gender="die",
       plural="die Vermietungen",
       pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Vermietungen (علامة -n!).",
       ar=["التأجير (الكراء!)"],
       sample=("Die Vermietung ist hier.", "التأجير هنا."),
       gap=("Die ___ ist hier. (التأجير!)", "Vermietung"),
       hunt=("~~der Vermietung ist hier~~", "die Vermietung ist hier"),
       hunt_why="الألمانية: die Vermietung (die! -ung مؤنثة!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="klingeln", unit=2, day=2, wordClass="verb", de="klingeln", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (klingelt, klingelte, hat geklingelt) — بلا جمع.",
       ar=["يُجرّ الجرس!"],
       sample=("Der Besucher klingelt.", "الزائر يُجرّ الجرس."),
       gap=("Der Besucher ___. (يُجرّ الجرس!)", "klingelt"),
       hunt=("~~Der Besucher klingeln~~", "Der Besucher klingelt"),
       hunt_why="الفعل klingeln: ich klingele · du klingelst · er/sie klingelt — مع er/sie يصبح klingelt! (خريطة التداخل 10-ي!)"),
  dict(id="einbruch", unit=2, day=2, wordClass="noun", de="der Einbruch", article="der", gender="der",
       plural="die Einbrüche",
       pluralRuleNote="مركّب (Ein+Bruch) مذكّر (der!) وجمعه die Einbrüche (تقلب u→ü!).",
       ar=["السطو (الاقتحام!)"],
       sample=("Der Einbruch ist schlimm!", "السطو فظيع!"),
       gap=("Der ___ ist schlimm! (السطو!)", "Einbruch"),
       hunt=("~~die Einbruch ist schlimm~~", "der Einbruch ist schlimm"),
       hunt_why="الألمانية: der Einbruch (der! مركّب!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="haustier", unit=2, day=2, wordClass="noun", de="das Haustier", article="das", gender="das",
       plural="die Haustiere",
       pluralRuleNote="مركّب (Haus+Tier) محايد (das!) وجمعه die Haustiere.",
       ar=["الحيوان الأليف"],
       sample=("Das Haustier ist klein.", "الحيوان الأليف صغير."),
       gap=("Das ___ ist klein. (الحيوان الأليف!)", "Haustier"),
       hunt=("~~der Haustier ist klein~~", "das Haustier ist klein"),
       hunt_why="الألمانية: das Haustier (das! مركّب محايد!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="heizen", unit=2, day=3, wordClass="verb", de="heizen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (heizt, heizte, hat geheizt) — بلا جمع.",
       ar=["يُدفئ (يُشعل التدفئة!)"],
       sample=("Wir heizen die Wohnung.", "نُدفئ الشقة."),
       gap=("Wir ___ die Wohnung. (نُدفئ!)", "heizen"),
       hunt=("~~Wir heizt die Wohnung~~", "Wir heizen die Wohnung"),
       hunt_why="الفعل heizen: ich heize · du heizt · er/sie heizt — مع wir يبقى heizen! (خريطة التداخل 10-ي!)"),
  dict(id="spuelen", unit=2, day=3, wordClass="verb", de="spülen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (spült, spülte, hat gespült) — بلا جمع.",
       ar=["يَغسل (الأواني!)"],
       sample=("Wir spülen das Geschirr.", "نغسل الأواني."),
       gap=("Wir ___ das Geschirr. (نغسل!)", "spülen"),
       hunt=("~~Wir spülst das Geschirr~~", "Wir spülen das Geschirr"),
       hunt_why="الفعل spülen: ich spüle · du spülst · er/sie spült — مع wir يبقى spülen! (خريطة التداخل 10-ي!)"),
  dict(id="flaeche", unit=2, day=3, wordClass="noun", de="die Fläche", article="die", gender="die",
       plural="die Flächen",
       pluralRuleNote="مؤنثة (die! -e!) وجمعها die Flächen (علامة -n!).",
       ar=["المساحة"],
       sample=("Die Fläche ist groß.", "المساحة كبيرة."),
       gap=("Die ___ ist groß. (المساحة!)", "Fläche"),
       hunt=("~~der Fläche ist groß~~", "die Fläche ist groß"),
       hunt_why="الألمانية: die Fläche (die! -e!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="feucht", unit=2, day=4, wordClass="adjective", de="feucht", article=None, gender=None,
       plural=None,
       pluralRuleNote="صفة (feucht) — تُنوَّن مثل كل الصفات.",
       ar=["رطب (بلّ!)"],
       sample=("Die Wohnung ist feucht.", "الشقة رطبة."),
       gap=("Die Wohnung ist ___. (رطبة!)", "feucht"),
       hunt=("~~die feucht Wohnung~~", "die feuchte Wohnung"),
       hunt_why="«feucht» صفة — تتغيّن قبل الاسم: die feuchte Wohnung! (خريطة التداخل 10-ي!)"),
  dict(id="dreck", unit=2, day=4, wordClass="noun", de="der Dreck", article="der", gender="der",
       plural="-",
       pluralRuleNote="يُستعمل عادةً بلا جمع: der Dreck.",
       ar=["القذارة"],
       sample=("Der Dreck ist hier!", "القذارة هنا!"),
       gap=("Der ___ ist hier! (القذارة!)", "Dreck"),
       hunt=("~~die Dreck ist hier~~", "der Dreck ist hier"),
       hunt_why="الألمانية: der Dreck (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="glatt", unit=2, day=4, wordClass="adjective", de="glatt", article=None, gender=None,
       plural=None,
       pluralRuleNote="صفة (glatt) — تُنوَّن مثل كل الصفات.",
       ar=["أملس (زلق!)"],
       sample=("Der Boden ist glatt.", "الأرضية زلقة."),
       gap=("Der Boden ist ___. (زلقة!)", "glatt"),
       hunt=("~~der glatt Boden~~", "der glatte Boden"),
       hunt_why="«glatt» صفة — تتغيّن قبل الاسم: der glatte Boden! (خريطة التداخل 10-ي!)"),
  dict(id="verpacken", unit=2, day=5, wordClass="verb", de="verpacken", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل (verpackt, verpackte, hat verpackt) — بلا جمع.",
       ar=["يُغلّف (يحزم!)"],
       sample=("Wir verpacken die Sachen.", "نُغلّف الأشياء."),
       gap=("Wir ___ die Sachen. (نُغلّف!)", "verpacken"),
       hunt=("~~Wir verpackst die Sachen~~", "Wir verpacken die Sachen"),
       hunt_why="الفعل verpacken: ich verpacke · du verpackst · er/sie verpackt — مع wir يبقى verpacken! (خريطة التداخل 10-ي!)"),
  dict(id="staubsaugen", unit=2, day=5, wordClass="verb", de="staubsaugen", article=None, gender=None,
       plural=None,
       pluralRuleNote="فعل مركّب (staubsaugt, staubsaugte, hat gestaubsaugt) — بلا جمع.",
       ar=["يُكنس بالمكنسة الكهربائية!"],
       sample=("Wir staubsaugen die Wohnung.", "نُكنس الشقة."),
       gap=("Wir ___ die Wohnung. (نُكنس!)", "staubsaugen"),
       hunt=("~~Wir staubsaugst die Wohnung~~", "Wir staubsaugen die Wohnung"),
       hunt_why="الفعل staubsaugen: ich staubsauge · du staubsaugst · er/sie staubsaugt — مع wir يبقى staubsaugen! (خريطة التداخل 10-ي!)"),
  dict(id="staub", unit=2, day=6, wordClass="noun", de="der Staub", article="der", gender="der",
       plural="-",
       pluralRuleNote="يُستعمل عادةً بلا جمع: der Staub.",
       ar=["الغبار"],
       sample=("Der Staub ist überall!", "الغبار في كل مكان!"),
       gap=("Der ___ ist überall! (الغبار!)", "Staub"),
       hunt=("~~die Staub ist überall~~", "der Staub ist überall"),
       hunt_why="الألمانية: der Staub (der!) — لا die أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="zuhause", unit=2, day=6, wordClass="noun", de="das Zuhause", article="das", gender="das",
       plural="-",
       pluralRuleNote="يُستعمل عادةً بلا جمع: das Zuhause.",
       ar=["البيت (المسكن!)"],
       sample=("Das Zuhause ist schön!", "البيت جميل!"),
       gap=("Das ___ ist schön! (البيت!)", "Zuhause"),
       hunt=("~~der Zuhause ist schön~~", "das Zuhause ist schön"),
       hunt_why="الألمانية: das Zuhause (das! محايد!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
]
SPEAK_MODEL = {
  (1, 1): "Der Bau ist hier. Wir tanken das Auto, und die Spur ist frei.",
  (1, 2): "Wir überqueren die Straße. Die Fußgängerzone ist ruhig, und das Auto bremst.",
  (1, 3): "Der Terminkalender ist voll. Der Kopierer ist kaputt, und ich richte die Nachricht aus.",
  (1, 4): "Wir möchten einen Termin abmachen. Die Polizei bestraft den Fahrer, und der Sturm beschädigt das Auto.",
  (1, 5): "Der Ärger ist groß! Wir sprechen ausschließlich hier.",
  (1, 6): "Das Verkehrszeichen ist wichtig, und das Auto hupt.",
  (2, 1): "Der Bewohner wohnt hier. Wir richten die Wohnung ein, und die Vermietung ist hier.",
  (2, 2): "Der Besucher klingelt. Der Einbruch ist schlimm, und das Haustier ist klein.",
  (2, 3): "Wir heizen die Wohnung. Wir spülen das Geschirr, und die Fläche ist groß.",
  (2, 4): "Die Wohnung ist feucht. Der Dreck ist hier, und der Boden ist glatt.",
  (2, 5): "Wir verpacken die Sachen, und wir staubsaugen die Wohnung.",
  (2, 6): "Der Staub ist überall! Das Zuhause ist schön!",
}
THEMA = {1: "الوصول إلى العمل", 2: "البحث عن سكن"}
CRITERIA_FIX = {
  "b1-u2-d1": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u2-d2": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u2-d4": [("كلمات اليوم الخمس عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
  "b1-u2-d5": [("كلمات اليوم الست عشرة كلها!", "كلمات اليوم الثمانية عشرة كلها!")],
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
        speak = SPEAK_MODEL[(unit, day)]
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
        out = ROOT / "tools/dev/.vocab-b1-enrich1-specs.json"
        out.write_text(json.dumps(make_specs(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"specs: {len(WORDS)} → {out}")
    else:
        patch_lessons()
