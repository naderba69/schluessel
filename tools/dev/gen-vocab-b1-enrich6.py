#!/usr/bin/env python3
# tools/dev/gen-vocab-b1-enrich3.py — الدفعة 560 · D606: الغنيات التدريجية B1 — الدفعة الثالثة (u5+u6 · +27 كلمة!).
# u5 «الإعلام والرأي» (15×5/5 → 18×5/6 = +16) · u6 «السفر والثقافة» (16×5/5 → 18×5/6 = +11).
# آلة: specs → tools/word-entry-generator.ts + ترقيع الدروس (نفس enrich1/enrich2!). keine sich-Verben · möchte-style للمنفصل!
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORDS = [
  # ═══ u11 «الأدب والتعبير» (+16): d1-d5 +3 · d6 +1 ═══
  dict(id="einfall", unit=11, day=1, wordClass="noun", de="der Einfall", article="der", gender="der",
       plural="die Einfälle", pluralRuleNote="مذكّر (der!) وجمعه die Einfälle (umlaut + علامة -e!).",
       ar=["الفكرة (الإلهام!)"], sample=("Der Einfall ist gut.", "الفكرة جيدة."),
       gap=("Der ___ ist gut. (الفكرة!)", "Einfall"),
       hunt=("~~der Einfall ist gut~~", "Der Einfall ist gut"),
       hunt_why="الألمانية: der Einfall (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="geheimnis", unit=11, day=1, wordClass="noun", de="das Geheimnis", article="das", gender="das",
       plural="die Geheimnisse", pluralRuleNote="محايد (das!) وجمعه die Geheimnisse (علامة -e!).",
       ar=["السر"], sample=("Das Geheimnis ist groß.", "السر كبير."),
       gap=("Das ___ ist groß. (السر!)", "Geheimnis"),
       hunt=("~~der Geheimnis ist groß~~", "Das Geheimnis ist groß"),
       hunt_why="الألمانية: das Geheimnis (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="detail", unit=11, day=1, wordClass="noun", de="das Detail", article="das", gender="das",
       plural="die Details", pluralRuleNote="محايد (das!) وجمعه die Details (علامة -s!).",
       ar=["التفصيلة"], sample=("Das Detail ist wichtig.", "التفصيلة مهمة."),
       gap=("Das ___ ist wichtig. (التفصيلة!)", "Detail"),
       hunt=("~~der Detail ist wichtig~~", "Das Detail ist wichtig"),
       hunt_why="الألمانية: das Detail (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="schriftsteller", unit=11, day=2, wordClass="noun", de="der Schriftsteller", article="der", gender="der",
       plural="die Schriftsteller", pluralRuleNote="مذكّر (der!) وجمعه die Schriftsteller (علامة «-» = مطابق!) — والمؤنث die Schriftstellerin.",
       ar=["الكاتب (المؤلف!)"], sample=("Der Schriftsteller schreibt ein Buch.", "الكاتب يكتب كتاباً."),
       gap=("Der ___ schreibt ein Buch. (الكاتب!)", "Schriftsteller"),
       hunt=("~~der Schriftsteller schreibt ein Buch~~", "Der Schriftsteller schreibt ein Buch"),
       hunt_why="الألمانية: der Schriftsteller (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="verlag", unit=11, day=2, wordClass="noun", de="der Verlag", article="der", gender="der",
       plural="die Verlage", pluralRuleNote="مذكّر (der!) وجمعه die Verlage (علامة -e!).",
       ar=["دار النشر"], sample=("Der Verlag ist wichtig.", "دار النشر مهمة."),
       gap=("Der ___ ist wichtig. (دار النشر!)", "Verlag"),
       hunt=("~~der Verlag ist wichtig~~", "Der Verlag ist wichtig"),
       hunt_why="الألمانية: der Verlag (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="buchhandlung", unit=11, day=2, wordClass="noun", de="die Buchhandlung", article="die", gender="die",
       plural="die Buchhandlungen", pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Buchhandlungen (علامة -n!).",
       ar=["مكتبة (لبيع الكتب!)"], sample=("Die Buchhandlung ist hier.", "المكتبة هنا."),
       gap=("Die ___ ist hier. (المكتبة!)", "Buchhandlung"),
       hunt=("~~der Buchhandlung ist hier~~", "Die Buchhandlung ist hier"),
       hunt_why="الألمانية: die Buchhandlung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="held", unit=11, day=3, wordClass="noun", de="der Held", article="der", gender="der",
       plural="die Helden", pluralRuleNote="مذكّر (der!) وجمعه die Helden (علامة -en! — n-Deklination!) — والمؤنث die Heldin.",
       ar=["البطل"], sample=("Der Held ist mutig.", "البطل شجاع."),
       gap=("Der ___ ist mutig. (البطل!)", "Held"),
       hunt=("~~der Held ist mutig~~", "Der Held ist mutig"),
       hunt_why="الألمانية: der Held (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="heldin", unit=11, day=3, wordClass="noun", de="die Heldin", article="die", gender="die",
       plural="die Heldinnen", pluralRuleNote="مؤنثة (die!) وجمعها die Heldinnen (علامة -nen!).",
       ar=["البطلة"], sample=("Die Heldin ist mutig.", "البطلة شجاعة."),
       gap=("Die ___ ist mutig. (البطلة!)", "Heldin"),
       hunt=("~~der Heldin ist mutig~~", "Die Heldin ist mutig"),
       hunt_why="الألمانية: die Heldin (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="mutig", unit=11, day=3, wordClass="adjective", de="mutig", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (mutig) — بلا جمع.",
       ar=["شجاع"], sample=("Das Kind ist mutig.", "الطفل شجاع."),
       gap=("Das Kind ist ___. (شجاع!)", "mutig"),
       hunt=("~~Das Kind ist mutiges~~", "Das Kind ist mutig"),
       hunt_why="الصفة mutig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="figur", unit=11, day=4, wordClass="noun", de="die Figur", article="die", gender="die",
       plural="die Figuren", pluralRuleNote="مؤنثة (die!) وجمعها die Figuren (علامة -n!).",
       ar=["الشخصية (الشكل!)"], sample=("Die Figur ist neu.", "الشخصية جديدة."),
       gap=("Die ___ ist neu. (الشخصية!)", "Figur"),
       hunt=("~~der Figur ist neu~~", "Die Figur ist neu"),
       hunt_why="الألمانية: die Figur (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="farbig", unit=11, day=4, wordClass="adjective", de="farbig", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (farbig) — بلا جمع.",
       ar=["ملوّن"], sample=("Die Zeichnung ist farbig.", "الرسم ملوّن."),
       gap=("Die Zeichnung ist ___. (ملوّن!)", "farbig"),
       hunt=("~~Die Zeichnung ist farbiges~~", "Die Zeichnung ist farbig"),
       hunt_why="الصفة farbig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="zeichnung", unit=11, day=4, wordClass="noun", de="die Zeichnung", article="die", gender="die",
       plural="die Zeichnungen", pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Zeichnungen (علامة -n!).",
       ar=["الرسم (الصورة!)"], sample=("Die Zeichnung ist hier.", "الرسم هنا."),
       gap=("Die ___ ist hier. (الرسم!)", "Zeichnung"),
       hunt=("~~der Zeichnung ist hier~~", "Die Zeichnung ist hier"),
       hunt_why="الألمانية: die Zeichnung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="ueblich", unit=11, day=5, wordClass="adjective", de="üblich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (üblich) — بلا جمع.",
       ar=["متعارَف (معتاد!)"], sample=("Das ist üblich.", "هذا متعارَف عليه."),
       gap=("Das ist ___. (متعارَف!)", "üblich"),
       hunt=("~~Das ist übliches~~", "Das ist üblich"),
       hunt_why="الصفة üblich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="symbol", unit=11, day=5, wordClass="noun", de="das Symbol", article="das", gender="das",
       plural="die Symbole", pluralRuleNote="محايد (das!) وجمعه die Symbole (علامة -e!).",
       ar=["الرمز"], sample=("Das Symbol ist wichtig.", "الرمز مهم."),
       gap=("Das ___ ist wichtig. (الرمز!)", "Symbol"),
       hunt=("~~der Symbol ist wichtig~~", "Das Symbol ist wichtig"),
       hunt_why="الألمانية: das Symbol (das!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="umgekehrt", unit=11, day=5, wordClass="adjective", de="umgekehrt", article=None, gender=None,
       plural=None, pluralRuleNote="صفة/ظرف (umgekehrt) — بلا جمع.",
       ar=["بالعكس (معكوس!)"], sample=("Das ist umgekehrt.", "هذا بالعكس."),
       gap=("Das ist ___. (بالعكس!)", "umgekehrt"),
       hunt=("~~Das ist umgekehrtes~~", "Das ist umgekehrt"),
       hunt_why="الصفة umgekehrt تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="froehlich", unit=11, day=6, wordClass="adjective", de="fröhlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (fröhlich) — بلا جمع.",
       ar=["مرح (سعيد!)"], sample=("Das Kind ist fröhlich.", "الطفل مرح."),
       gap=("Das Kind ist ___. (مرح!)", "fröhlich"),
       hunt=("~~Das Kind ist fröhliches~~", "Das Kind ist fröhlich"),
       hunt_why="الصفة fröhlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  # ═══ u12 «اللغة والامتحانات» (+22): d1-d3 +4 · d4-d5 +5 · d6 بلا تغيير (12!) ═══
  dict(id="anschaffen", unit=12, day=1, wordClass="verb", de="anschaffen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل منفصل (schafft an, schaffte an, hat angeschafft) — بلا جمع.",
       ar=["يقتني (يشتري!)"], sample=("Wir möchten ein Buch anschaffen.", "نريد أن نقتني كتاباً."),
       gap=("Wir möchten ein Buch ___. (نقتني!)", "anschaffen"),
       hunt=("~~Wir schaffen ein Buch an möchten~~", "Wir möchten ein Buch anschaffen"),
       hunt_why="الفعل المنفصل anschaffen: مع möchte يبقى infinitive في النهاية! (خريطة التداخل 10-ي!)"),
  dict(id="gebrauchen", unit=12, day=1, wordClass="verb", de="gebrauchen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (gebraucht, gebrauchte, hat gebraucht) — بلا جمع.",
       ar=["يستعمل"], sample=("Wir gebrauchen das Buch.", "نستعمل الكتاب."),
       gap=("Wir ___ das Buch. (نستعمل!)", "gebrauchen"),
       hunt=("~~Wir gebrauchst das Buch~~", "Wir gebrauchen das Buch"),
       hunt_why="الفعل gebrauchen: ich gebrauche · du gebrauchst · er/sie gebraucht — مع wir يبقى gebrauchen! (خريطة التداخل 10-ي!)"),
  dict(id="anwenden", unit=12, day=1, wordClass="verb", de="anwenden", article=None, gender=None,
       plural=None, pluralRuleNote="فعل منفصل (wendet an, wandte an, hat angewandt) — بلا جمع.",
       ar=["يطبّق (يستعمل!)"], sample=("Wir möchten das Wort anwenden.", "نريد أن نطبّق الكلمة."),
       gap=("Wir möchten das Wort ___. (نطبّق!)", "anwenden"),
       hunt=("~~Wir wenden das Wort an möchten~~", "Wir möchten das Wort anwenden"),
       hunt_why="الفعل المنفصل anwenden: مع möchte يبقى infinitive في النهاية! (خريطة التداخل 10-ي!)"),
  dict(id="aufnahme", unit=12, day=1, wordClass="noun", de="die Aufnahme", article="die", gender="die",
       plural="die Aufnahmen", pluralRuleNote="مؤنثة (die!) وجمعها die Aufnahmen (علامة -n!).",
       ar=["التسجيل (الصورة!)"], sample=("Die Aufnahme ist gut.", "التسجيل جيد."),
       gap=("Die ___ ist gut. (التسجيل!)", "Aufnahme"),
       hunt=("~~der Aufnahme ist gut~~", "Die Aufnahme ist gut"),
       hunt_why="الألمانية: die Aufnahme (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="normalerweise", unit=12, day=2, wordClass="adverb", de="normalerweise", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (normalerweise) — بلا جمع.",
       ar=["عادةً (في العادة!)"], sample=("Ich komme normalerweise früh.", "أأتي عادةً مبكراً."),
       gap=("Ich komme ___ früh. (عادةً!)", "normalerweise"),
       hunt=("~~Ich normalerweise komme früh~~", "Ich komme normalerweise früh"),
       hunt_why="الظرف normalerweise بعد الفعل في الجملة الاسمية! (خريطة التداخل 10-ي!)"),
  dict(id="nochmals", unit=12, day=2, wordClass="adverb", de="nochmals", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (nochmals) — بلا جمع.",
       ar=["مرة أخرى"], sample=("Wir machen das nochmals.", "نفعل ذلك مرة أخرى."),
       gap=("Wir machen das ___. (مرة أخرى!)", "nochmals"),
       hunt=("~~Wir machen nochmals das~~", "Wir machen das nochmals"),
       hunt_why="الظرف nochmals في آخر الجملة! (خريطة التداخل 10-ي!)"),
  dict(id="jederzeit", unit=12, day=2, wordClass="adverb", de="jederzeit", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (jederzeit) — بلا جمع.",
       ar=["في أي وقت"], sample=("Wir sind jederzeit hier.", "نحن هنا في أي وقت."),
       gap=("Wir sind ___ hier. (في أي وقت!)", "jederzeit"),
       hunt=("~~Wir jederzeit sind hier~~", "Wir sind jederzeit hier"),
       hunt_why="الظرف jederzeit بعد الفعل! (خريطة التداخل 10-ي!)"),
  dict(id="jeweils", unit=12, day=2, wordClass="adverb", de="jeweils", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (jeweils) — بلا جمع.",
       ar=["في كل مرة (لكل!)"], sample=("Jeweils ein Kind kommt.", "في كل مرة يأتي طفل."),
       gap=("___ ein Kind kommt. (في كل مرة!)", "Jeweils"),
       hunt=("~~jeweils ein Kind kommt~~", "Jeweils ein Kind kommt"),
       hunt_why="الظرف jeweils يبدأ الجملة بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="schreien", unit=12, day=3, wordClass="verb", de="schreien", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (schreit, schrie, hat geschrien) — بلا جمع.",
       ar=["يصرخ"], sample=("Das Kind schreit.", "الطفل يصرخ."),
       gap=("Das Kind ___. (يصرخ!)", "schreit"),
       hunt=("~~Das Kind schreien~~", "Das Kind schreit"),
       hunt_why="الفعل schreien: er/sie schreit (وليس schreien!) — مع das Kind يبقى schreit! (خريطة التداخل 10-ي!)"),
  dict(id="stumm", unit=12, day=3, wordClass="adjective", de="stumm", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (stumm) — بلا جمع.",
       ar=["أبكم (صامت!)"], sample=("Der Mann ist stumm.", "الرجل صامت."),
       gap=("Der Mann ist ___. (صامت!)", "stumm"),
       hunt=("~~Der Mann ist stummes~~", "Der Mann ist stumm"),
       hunt_why="الصفة stumm تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="klingen", unit=12, day=3, wordClass="verb", de="klingen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (klingt, klang, hat geklungen) — بلا جمع.",
       ar=["يبدو (صوتاً!)"], sample=("Das klingt gut.", "هذا يبدو جيداً."),
       gap=("Das ___ gut. (يبدو!)", "klingt"),
       hunt=("~~Das klingen gut~~", "Das klingt gut"),
       hunt_why="الفعل klingen: er/sie klingt (وليس klingen!) — مع das يبقى klingt! (خريطة التداخل 10-ي!)"),
  dict(id="taub", unit=12, day=3, wordClass="adjective", de="taub", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (taub) — بلا جمع.",
       ar=["أصمّ"], sample=("Der Mann ist taub.", "الرجل أصمّ."),
       gap=("Der Mann ist ___. (أصمّ!)", "taub"),
       hunt=("~~Der Mann ist taubes~~", "Der Mann ist taub"),
       hunt_why="الصفة taub تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="stilistisch", unit=12, day=4, wordClass="adjective", de="stilistisch", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (stilistisch) — بلا جمع.",
       ar=["أسلوبي (من ناحية الأسلوب!)"], sample=("Der Text ist stilistisch gut.", "النص جيد أسلوبياً."),
       gap=("Der Text ist ___ gut. (أسلوبياً!)", "stilistisch"),
       hunt=("~~Der Text ist stilistisches gut~~", "Der Text ist stilistisch gut"),
       hunt_why="الصفة stilistisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="ordnen", unit=12, day=4, wordClass="verb", de="ordnen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (ordnet, ordnete, hat geordnet) — بلا جمع.",
       ar=["يرتّب"], sample=("Wir ordnen das Papier.", "نرتّب الورق."),
       gap=("Wir ___ das Papier. (نرتّب!)", "ordnen"),
       hunt=("~~Wir ordnest das Papier~~", "Wir ordnen das Papier"),
       hunt_why="الفعل ordnen: ich ordne · du ordnest · er/sie ordnet — مع wir يبقى ordnen! (خريطة التداخل 10-ي!)"),
  dict(id="einheitlich", unit=12, day=4, wordClass="adjective", de="einheitlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (einheitlich) — بلا جمع.",
       ar=["موحّد (متناسق!)"], sample=("Der Text ist einheitlich.", "النص موحّد."),
       gap=("Der Text ist ___. (موحّد!)", "einheitlich"),
       hunt=("~~Der Text ist einheitliches~~", "Der Text ist einheitlich"),
       hunt_why="الصفة einheitlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="gruendlich", unit=12, day=4, wordClass="adjective", de="gründlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (gründlich) — بلا جمع.",
       ar=["متأنٍّ (دقيق!)"], sample=("Die Arbeit ist gründlich.", "العمل متأنٍّ."),
       gap=("Die Arbeit ist ___. (متأنٍّ!)", "gründlich"),
       hunt=("~~Die Arbeit ist gründliches~~", "Die Arbeit ist gründlich"),
       hunt_why="الصفة gründlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="komplett", unit=12, day=4, wordClass="adjective", de="komplett", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (komplett) — بلا جمع.",
       ar=["كامل (مكتمل!)"], sample=("Der Text ist komplett.", "النص مكتمل."),
       gap=("Der Text ist ___. (مكتمل!)", "komplett"),
       hunt=("~~Der Text ist komplettes~~", "Der Text ist komplett"),
       hunt_why="الصفة komplett تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="doktorin", unit=12, day=5, wordClass="noun", de="die Doktorin", article="die", gender="die",
       plural="die Doktorinnen", pluralRuleNote="مؤنثة (die!) وجمعها die Doktorinnen (علامة -nen!).",
       ar=["الدكتورة"], sample=("Die Doktorin ist hier.", "الدكتورة هنا."),
       gap=("Die ___ ist hier. (الدكتورة!)", "Doktorin"),
       hunt=("~~der Doktorin ist hier~~", "Die Doktorin ist hier"),
       hunt_why="الألمانية: die Doktorin (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="perfekt", unit=12, day=5, wordClass="adjective", de="perfekt", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (perfekt) — بلا جمع.",
       ar=["مثالي (كمال!)"], sample=("Das ist perfekt.", "هذا مثالي."),
       gap=("Das ist ___. (مثالي!)", "perfekt"),
       hunt=("~~Das ist perfektes~~", "Das ist perfekt"),
       hunt_why="الصفة perfekt تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="geehrt", unit=12, day=5, wordClass="adjective", de="geehrt", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (geehrt) — بلا جمع.",
       ar=["محترَم (مُكرَّم!)"], sample=("Der Lehrer ist geehrt.", "الأستاذ محترَم."),
       gap=("Der Lehrer ist ___. (محترَم!)", "geehrt"),
       hunt=("~~Der Lehrer ist geehrtes~~", "Der Lehrer ist geehrt"),
       hunt_why="الصفة geehrt تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="voellig", unit=12, day=5, wordClass="adjective", de="völlig", article=None, gender=None,
       plural=None, pluralRuleNote="صفة/ظرف (völlig) — بلا جمع.",
       ar=["تماماً (كلياً!)"], sample=("Das ist völlig richtig.", "هذا صحيح تماماً."),
       gap=("Das ist ___ richtig. (تماماً!)", "völlig"),
       hunt=("~~Das ist völliges richtig~~", "Das ist völlig richtig"),
       hunt_why="الصفة völlig تبقى كما هي قبل الصفة! (خريطة التداخل 10-ي!)"),
  dict(id="ideal", unit=12, day=5, wordClass="adjective", de="ideal", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (ideal) — بلا جمع.",
       ar=["مثالي (مثالي!)"], sample=("Das ist ideal.", "هذا مثالي."),
       gap=("Das ist ___. (مثالي!)", "ideal"),
       hunt=("~~Das ist ideales~~", "Das ist ideal"),
       hunt_why="الصفة ideal تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
]
SPEAK_MODEL = {
  (11, 1): [
    "Heute haben wir drei neue Wörter: der Einfall, das Geheimnis und das Detail.",
    "Der Einfall ist gut. Das Geheimnis ist groß. Das Detail ist wichtig.",
  ],
  (11, 2): [
    "Heute haben wir drei neue Wörter: der Schriftsteller, der Verlag und die Buchhandlung.",
    "Der Schriftsteller schreibt ein Buch. Der Verlag ist wichtig. Die Buchhandlung ist hier.",
  ],
  (11, 3): [
    "Heute haben wir drei neue Wörter: der Held, die Heldin und mutig.",
    "Der Held ist mutig. Die Heldin ist mutig. Das Kind ist mutig.",
  ],
  (11, 4): [
    "Heute haben wir drei neue Wörter: die Figur, farbig und die Zeichnung.",
    "Die Figur ist neu. Die Zeichnung ist farbig. Die Zeichnung ist hier.",
  ],
  (11, 5): [
    "Heute haben wir drei neue Wörter: üblich, das Symbol und umgekehrt.",
    "Das ist üblich. Das Symbol ist wichtig. Das ist umgekehrt.",
  ],
  (11, 6): [
    "Heute haben wir ein neues Wort: fröhlich.",
    "Das Wort ist fröhlich. Das Kind ist fröhlich.",
  ],
  (12, 1): [
    "Heute haben wir vier neue Wörter: anschaffen, gebrauchen, anwenden und die Aufnahme.",
    "Wir möchten ein Buch anschaffen. Wir gebrauchen das Buch. Wir möchten das Wort anwenden. Die Aufnahme ist gut.",
  ],
  (12, 2): [
    "Heute haben wir vier neue Wörter: normalerweise, nochmals, jederzeit und jeweils.",
    "Ich komme normalerweise früh. Wir machen das nochmals. Wir sind jederzeit hier. Jeweils ein Kind kommt.",
  ],
  (12, 3): [
    "Heute haben wir vier neue Wörter: schreien, stumm, klingen und taub.",
    "Das Kind schreit. Der Mann ist stumm. Das klingt gut. Der Mann ist taub.",
  ],
  (12, 4): [
    "Heute haben wir fünf neue Wörter: stilistisch, ordnen, einheitlich, gründlich und komplett.",
    "Der Text ist stilistisch gut. Wir ordnen das Papier. Der Text ist einheitlich. Die Arbeit ist gründlich. Der Text ist komplett.",
  ],
  (12, 5): [
    "Heute haben wir fünf neue Wörter: die Doktorin, perfekt, geehrt, völlig und ideal.",
    "Die Doktorin ist hier. Das ist perfekt. Der Lehrer ist geehrt. Das ist völlig richtig. Das ist ideal.",
  ],
  (12, 6): [
    "Heute haben wir keine neuen Wörter. Heute machen wir eine große Wiederholung!",
    "Alle Wörter der Unit sind heute zusammen. Das ist die letzte Stufe!",
  ],
}
THEMA = {5: "الإعلام والرأي", 6: "السفر والثقافة",
  7: "البيئة والطبيعة", 8: "العمل والمهن", 9: "الاتصال والمناقشة", 10: "الأرقام والعرض", 11: "الأدب والتعبير", 12: "اللغة والامتحانات",
}
CRITERIA_FIX = {
  "b1-u11-d1": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u11-d2": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u11-d3": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u11-d4": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u11-d5": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u11-d6": [("كلمات اليوم الخمس كلها", "كلمات اليوم الست كلها")],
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
        speak = " ".join(SPEAK_MODEL[(unit, day)])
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
        out = ROOT / "tools/dev/.vocab-b1-enrich6-specs.json"
        out.write_text(json.dumps(make_specs(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"specs: {len(WORDS)} → {out}")
    else:
        patch_lessons()
