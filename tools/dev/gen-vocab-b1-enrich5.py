#!/usr/bin/env python3
# tools/dev/gen-vocab-b1-enrich3.py — الدفعة 560 · D606: الغنيات التدريجية B1 — الدفعة الثالثة (u5+u6 · +27 كلمة!).
# u5 «الإعلام والرأي» (15×5/5 → 18×5/6 = +16) · u6 «السفر والثقافة» (16×5/5 → 18×5/6 = +11).
# آلة: specs → tools/word-entry-generator.ts + ترقيع الدروس (نفس enrich1/enrich2!). keine sich-Verben · möchte-style للمنفصل!
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORDS = [
  # ═══ u9 «الاتصال والمناقشة» (+16): d1-d5 +3 · d6 +1 ═══
  dict(id="dialog", unit=9, day=1, wordClass="noun", de="der Dialog", article="der", gender="der",
       plural="die Dialoge", pluralRuleNote="مذكّر (der!) وجمعه die Dialoge (علامة -e!).",
       ar=["الحوار"], sample=("Der Dialog ist lang.", "الحوار طويل."),
       gap=("Der ___ ist lang. (الحوار!)", "Dialog"),
       hunt=("~~der Dialog ist lang~~", "Der Dialog ist lang"),
       hunt_why="الألمانية: der Dialog (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="wieso", unit=9, day=1, wordClass="adverb", de="wieso", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف استفهام (wieso) — بلا جمع.",
       ar=["لماذا (بالتفسير!)"], sample=("Wieso ist das so?", "لماذا هذا هكذا؟"),
       gap=("___ ist das so? (لماذا!)", "Wieso"),
       hunt=("~~wieso ist das so?~~", "Wieso ist das so?"),
       hunt_why="wieso ظرف استفهام يبدأ الجملة بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="durcheinander", unit=9, day=1, wordClass="adverb", de="durcheinander", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف/صفة (durcheinander) — بلا جمع.",
       ar=["مختلط (في خلطة!)"], sample=("Alles ist durcheinander.", "كل شيء مختلط."),
       gap=("Alles ist ___. (مختلط!)", "durcheinander"),
       hunt=("~~Alles ist durcheinanderes~~", "Alles ist durcheinander"),
       hunt_why="durcheinander يبقى كما هو بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="ebenfalls", unit=9, day=2, wordClass="adverb", de="ebenfalls", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (ebenfalls) — بلا جمع.",
       ar=["أيضاً (كذلك!)"], sample=("Das ist ebenfalls wichtig.", "هذا مهم أيضاً."),
       gap=("Das ist ___ wichtig. (أيضاً!)", "ebenfalls"),
       hunt=("~~Das ist ebenfallses wichtig~~", "Das ist ebenfalls wichtig"),
       hunt_why="الظرف ebenfalls يبقى كما هو! (خريطة التداخل 10-ي!)"),
  dict(id="gleichfalls", unit=9, day=2, wordClass="adverb", de="gleichfalls", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (gleichfalls) — بلا جمع.",
       ar=["كذلك (بالمثل!)"], sample=("Das ist gleichfalls wichtig.", "هذا مهم كذلك."),
       gap=("Das ist ___ wichtig. (كذلك!)", "gleichfalls"),
       hunt=("~~Das ist gleichfallses wichtig~~", "Das ist gleichfalls wichtig"),
       hunt_why="الظرف gleichfalls يبقى كما هو! (خريطة التداخل 10-ي!)"),
  dict(id="schweigen", unit=9, day=2, wordClass="verb", de="schweigen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (schweigt, schwieg, hat geschwiegen) — بلا جمع.",
       ar=["يصمُت"], sample=("Der Mann schweigt.", "الرجل يصمُت."),
       gap=("Der Mann ___. (يصمُت!)", "schweigt"),
       hunt=("~~Der Mann schweigen~~", "Der Mann schweigt"),
       hunt_why="الفعل schweigen: er/sie schweigt (وليس schweigen!) — مع der Mann يبقى schweigt! (خريطة التداخل 10-ي!)"),
  dict(id="saal", unit=9, day=3, wordClass="noun", de="der Saal", article="der", gender="der",
       plural="die Säle", pluralRuleNote="مذكّر (der!) وجمعه die Säle (تبدّل جذري!).",
       ar=["القاعة (الصالة!)"], sample=("Der Saal ist groß.", "القاعة كبيرة."),
       gap=("Der ___ ist groß. (القاعة!)", "Saal"),
       hunt=("~~das Saal ist groß~~", "Der Saal ist groß"),
       hunt_why="الألمانية: der Saal (der!) — لا das أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="teilnehmer", unit=9, day=3, wordClass="noun", de="der Teilnehmer", article="der", gender="der",
       plural="die Teilnehmer", pluralRuleNote="مذكّر (der!) وجمعه die Teilnehmer (علامة «-» = مطابق!) — والمؤنث die Teilnehmerin.",
       ar=["المشارك"], sample=("Die Teilnehmer sind hier.", "المشاركون هنا."),
       gap=("Die ___ sind hier. (المشاركون!)", "Teilnehmer"),
       hunt=("~~der Teilnehmer sind hier~~", "Die Teilnehmer sind hier"),
       hunt_why="الألمانية: der Teilnehmer (der!) — الجمع die Teilnehmer! (خريطة التداخل 10-ي!)"),
  dict(id="vorlesen", unit=9, day=3, wordClass="verb", de="vorlesen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل منفصل (liest vor, las vor, hat vorgelesen) — بلا جمع.",
       ar=["يقرأ بصوت عالٍ"], sample=("Wir möchten den Text vorlesen.", "نريد أن نقرأ النص بصوت عالٍ."),
       gap=("Wir möchten den Text ___. (نقرأ بصوت عالٍ!)", "vorlesen"),
       hunt=("~~Wir lesen den Text vor möchten~~", "Wir möchten den Text vorlesen"),
       hunt_why="الفعل المنفصل vorlesen: مع möchte يبقى infinitive في النهاية! (خريطة التداخل 10-ي!)"),
  dict(id="ueberreden", unit=9, day=4, wordClass="verb", de="überreden", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (überredet, überredete, hat überredet) — بلا جمع.",
       ar=["يقنع (يُحاوِل!)"], sample=("Wir überreden den Mann.", "نقنع الرجل."),
       gap=("Wir ___ den Mann. (نقنع!)", "überreden"),
       hunt=("~~Wir überredest den Mann~~", "Wir überreden den Mann"),
       hunt_why="الفعل überreden: ich überrede · du überredest · er/sie überredet — مع wir يبقى überreden! (خريطة التداخل 10-ي!)"),
  dict(id="vermittlung", unit=9, day=4, wordClass="noun", de="die Vermittlung", article="die", gender="die",
       plural="die Vermittlungen", pluralRuleNote="مؤنثة (die! -ung!) وجمعها die Vermittlungen (علامة -n!).",
       ar=["الوساطة"], sample=("Die Vermittlung ist wichtig.", "الوساطة مهمة."),
       gap=("Die ___ ist wichtig. (الوساطة!)", "Vermittlung"),
       hunt=("~~der Vermittlung ist wichtig~~", "Die Vermittlung ist wichtig"),
       hunt_why="الألمانية: die Vermittlung (die! -ung!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="versprechen", unit=9, day=4, wordClass="verb", de="versprechen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (verspricht, versprach, hat versprochen) — بلا جمع.",
       ar=["يَعِد"], sample=("Ich möchte etwas versprechen.", "أريد أن أَعِد بشيء."),
       gap=("Ich möchte etwas ___. (أَعِد!)", "versprechen"),
       hunt=("~~Ich verspreche etwas möchte~~", "Ich möchte etwas versprechen"),
       hunt_why="الفعل versprechen: مع möchte يبقى infinitive في النهاية! (خريطة التداخل 10-ي!)"),
  dict(id="zweitsprache", unit=9, day=5, wordClass="noun", de="die Zweitsprache", article="die", gender="die",
       plural="die Zweitsprachen", pluralRuleNote="مؤنثة (die!) وجمعها die Zweitsprachen (علامة -n!).",
       ar=["اللغة الثانية"], sample=("Deutsch ist meine Zweitsprache.", "الألمانية لغتي الثانية."),
       gap=("Deutsch ist meine ___. (لغتي الثانية!)", "Zweitsprache"),
       hunt=("~~Deutsch ist meine Zweitsprachen~~", "Deutsch ist meine Zweitsprache"),
       hunt_why="الألمانية: die Zweitsprache (die!) — المفرد هنا (لغتي الثانية واحدة!)! (خريطة التداخل 10-ي!)"),
  dict(id="siezen", unit=9, day=5, wordClass="verb", de="siezen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (siezt, siezte, hat gesiezt) — بلا جمع.",
       ar=["يخاطب بـ«أنتم» (بالتوقير!)"], sample=("Wir siezen den Lehrer.", "نخاطب الأستاذ بالتوقير."),
       gap=("Wir ___ den Lehrer. (نخاطب بالتوقير!)", "siezen"),
       hunt=("~~Wir siezest den Lehrer~~", "Wir siezen den Lehrer"),
       hunt_why="الفعل siezen: ich sieze · du siezest · er/sie siezt — مع wir يبقى siezen! (خريطة التداخل 10-ي!)"),
  dict(id="treffpunkt", unit=9, day=5, wordClass="noun", de="der Treffpunkt", article="der", gender="der",
       plural="die Treffpunkte", pluralRuleNote="مذكّر (der!) وجمعه die Treffpunkte (علامة -e!).",
       ar=["نقطة اللقاء"], sample=("Der Treffpunkt ist am Bahnhof.", "نقطة اللقاء عند المحطة."),
       gap=("Der ___ ist am Bahnhof. (نقطة اللقاء!)", "Treffpunkt"),
       hunt=("~~der Treffpunkt ist am Bahnhof~~", "Der Treffpunkt ist am Bahnhof"),
       hunt_why="الألمانية: der Treffpunkt (der!) — الجملة تبدأ بحرف كبير! (خريطة التداخل 10-ي!)"),
  dict(id="strafe", unit=9, day=6, wordClass="noun", de="die Strafe", article="die", gender="die",
       plural="die Strafen", pluralRuleNote="مؤنثة (die!) وجمعها die Strafen (علامة -n!).",
       ar=["العقوبة (الغرامة!)"], sample=("Der Mann bekommt eine Strafe.", "الرجل يحصل على عقوبة."),
       gap=("Der Mann bekommt eine ___. (عقوبة!)", "Strafe"),
       hunt=("~~Der Mann bekommt eine strafe~~", "Der Mann bekommt eine Strafe"),
       hunt_why="الألمانية: die Strafe (die!) — الأسماء تبدأ بحرف كبير: eine Strafe! (خريطة التداخل 10-ي!)"),
  # ═══ u10 «الأرقام والعرض» (+16): d1 +2 · d2-d5 +3 · d6 +2 ═══
  dict(id="statistisch", unit=10, day=1, wordClass="adjective", de="statistisch", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (statistisch) — بلا جمع.",
       ar=["إحصائي"], sample=("Das ist statistisch wichtig.", "هذا مهم إحصائياً."),
       gap=("Das ist ___ wichtig. (إحصائياً!)", "statistisch"),
       hunt=("~~Das ist statistisches wichtig~~", "Das ist statistisch wichtig"),
       hunt_why="الصفة statistisch تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="durchschnittlich", unit=10, day=1, wordClass="adjective", de="durchschnittlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (durchschnittlich) — بلا جمع.",
       ar=["متوسط (في الوسط!)"], sample=("Der Preis ist durchschnittlich.", "السعر متوسط."),
       gap=("Der Preis ist ___. (متوسط!)", "durchschnittlich"),
       hunt=("~~Der Preis ist durchschnittliches~~", "Der Preis ist durchschnittlich"),
       hunt_why="الصفة durchschnittlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="waagerecht", unit=10, day=2, wordClass="adjective", de="waagerecht", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (waagerecht) — بلا جمع.",
       ar=["أفقي (مستوٍ!)"], sample=("Die Achse ist waagerecht.", "المحور أفقي."),
       gap=("Die Achse ist ___. (أفقي!)", "waagerecht"),
       hunt=("~~Die Achse ist waagerechtes~~", "Die Achse ist waagerecht"),
       hunt_why="الصفة waagerecht تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="senkrecht", unit=10, day=2, wordClass="adjective", de="senkrecht", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (senkrecht) — بلا جمع.",
       ar=["رأسي (عمودي!)"], sample=("Die Achse ist senkrecht.", "المحور رأسي."),
       gap=("Die Achse ist ___. (رأسي!)", "senkrecht"),
       hunt=("~~Die Achse ist senkrechtes~~", "Die Achse ist senkrecht"),
       hunt_why="الصفة senkrecht تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="spitz", unit=10, day=2, wordClass="adjective", de="spitz", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (spitz) — بلا جمع.",
       ar=["حادّ (مدبّب!)"], sample=("Der Berg ist spitz.", "الجبل مدبّب."),
       gap=("Der Berg ist ___. (مدبّب!)", "spitz"),
       hunt=("~~Der Berg ist spitzes~~", "Der Berg ist spitz"),
       hunt_why="الصفة spitz تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="unterstreichen", unit=10, day=3, wordClass="verb", de="unterstreichen", article=None, gender=None,
       plural=None, pluralRuleNote="فعل (unterstreicht, unterstrich, hat unterstrichen) — بلا جمع.",
       ar=["يُسطِّر (يُبرز!)"], sample=("Wir unterstreichen das Wort.", "نُسطِّر الكلمة."),
       gap=("Wir ___ das Wort. (نُسطِّر!)", "unterstreichen"),
       hunt=("~~Wir unterstreichst das Wort~~", "Wir unterstreichen das Wort"),
       hunt_why="الفعل unterstreichen: ich unterstreiche · du unterstreichst · er/sie unterstreicht — مع wir يبقى unterstreichen! (خريطة التداخل 10-ي!)"),
  dict(id="virtuell", unit=10, day=3, wordClass="adjective", de="virtuell", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (virtuell) — بلا جمع.",
       ar=["افتراضي (عن بعد!)"], sample=("Der Kurs ist virtuell.", "الدورة افتراضية."),
       gap=("Der Kurs ist ___. (افتراضية!)", "virtuell"),
       hunt=("~~Der Kurs ist virtuelles~~", "Der Kurs ist virtuell"),
       hunt_why="الصفة virtuell تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="sichtbar", unit=10, day=3, wordClass="adjective", de="sichtbar", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (sichtbar) — بلا جمع.",
       ar=["مرئي (ظاهر!)"], sample=("Das Wort ist sichtbar.", "الكلمة مرئية."),
       gap=("Das Wort ist ___. (مرئية!)", "sichtbar"),
       hunt=("~~Das Wort ist sichtbares~~", "Das Wort ist sichtbar"),
       hunt_why="الصفة sichtbar تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="studie", unit=10, day=4, wordClass="noun", de="die Studie", article="die", gender="die",
       plural="die Studien", pluralRuleNote="مؤنثة (die!) وجمعها die Studien (علامة -n!).",
       ar=["الدراسة (البحثية!)"], sample=("Die Studie ist fertig.", "الدراسة جاهزة."),
       gap=("Die ___ ist fertig. (الدراسة!)", "Studie"),
       hunt=("~~der Studie ist fertig~~", "Die Studie ist fertig"),
       hunt_why="الألمانية: die Studie (die!) — لا der أبداً! (خريطة التداخل 10-ي!)"),
  dict(id="voraussichtlich", unit=10, day=4, wordClass="adjective", de="voraussichtlich", article=None, gender=None,
       plural=None, pluralRuleNote="صفة/ظرف (voraussichtlich) — بلا جمع.",
       ar=["على الأرجح (مُتوقَّع!)"], sample=("Das ist voraussichtlich gut.", "هذا مُتوقَّع أن يكون جيداً."),
       gap=("Das ist ___ gut. (مُتوقَّع!)", "voraussichtlich"),
       hunt=("~~Das ist voraussichtliches gut~~", "Das ist voraussichtlich gut"),
       hunt_why="الصفة voraussichtlich تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="zufaellig", unit=10, day=4, wordClass="adjective", de="zufällig", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (zufällig) — بلا جمع.",
       ar=["عشوائي (بالصدفة!)"], sample=("Das ist zufällig.", "هذا بالصدفة."),
       gap=("Das ist ___. (بالصدفة!)", "zufällig"),
       hunt=("~~Das ist zufälliges~~", "Das ist zufällig"),
       hunt_why="الصفة zufällig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
  dict(id="saemtliche", unit=10, day=5, wordClass="adjective", de="sämtliche", article=None, gender=None,
       plural=None, pluralRuleNote="صفة جمع (sämtliche) — تُستعمل مع الجمع فقط!",
       ar=["جميع (كل الـ!)"], sample=("Sämtliche Kinder sind hier.", "جميع الأطفال هنا."),
       gap=("___ Kinder sind hier. (جميع!)", "Sämtliche"),
       hunt=("~~Sämtliches Kinder sind hier~~", "Sämtliche Kinder sind hier"),
       hunt_why="sämtliche صفة جمع — مع Kinder (جمع!) تبقى sämtliche! (خريطة التداخل 10-ي!)"),
  dict(id="zumindest", unit=10, day=5, wordClass="adverb", de="zumindest", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف (zumindest) — بلا جمع.",
       ar=["على الأقل"], sample=("Wir haben zumindest Zeit.", "لدينا على الأقل وقت."),
       gap=("Wir haben ___ Zeit. (على الأقل!)", "zumindest"),
       hunt=("~~Wir haben zumindestes Zeit~~", "Wir haben zumindest Zeit"),
       hunt_why="الظرف zumindest يبقى كما هو! (خريطة التداخل 10-ي!)"),
  dict(id="zusaetzlich", unit=10, day=5, wordClass="adverb", de="zusätzlich", article=None, gender=None,
       plural=None, pluralRuleNote="ظرف/صفة (zusätzlich) — بلا جمع.",
       ar=["إضافياً"], sample=("Wir bekommen zusätzlich Geld.", "نحصل على مال إضافياً."),
       gap=("Wir bekommen ___ Geld. (إضافياً!)", "zusätzlich"),
       hunt=("~~Wir bekommen zusätzliches Geld~~", "Wir bekommen zusätzlich Geld"),
       hunt_why="الظرف zusätzlich يبقى كما هو قبل الاسم! (خريطة التداخل 10-ي!)"),
  dict(id="weltweit", unit=10, day=6, wordClass="adjective", de="weltweit", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (weltweit) — بلا جمع.",
       ar=["على مستوى العالم"], sample=("Wir verkaufen weltweit.", "نبيع على مستوى العالم."),
       gap=("Wir verkaufen ___. (على مستوى العالم!)", "weltweit"),
       hunt=("~~Wir verkaufen weltweites~~", "Wir verkaufen weltweit"),
       hunt_why="الصفة weltweit تبقى كما هي بعد الفعل! (خريطة التداخل 10-ي!)"),
  dict(id="zukuenftig", unit=10, day=6, wordClass="adjective", de="zukünftig", article=None, gender=None,
       plural=None, pluralRuleNote="صفة (zukünftig) — بلا جمع.",
       ar=["مستقبلي (في المستقبل!)"], sample=("Das ist zukünftig wichtig.", "هذا مهم مستقبلاً."),
       gap=("Das ist ___ wichtig. (مستقبلاً!)", "zukünftig"),
       hunt=("~~Das ist zukünftiges wichtig~~", "Das ist zukünftig wichtig"),
       hunt_why="الصفة zukünftig تبقى كما هي بعد ist! (خريطة التداخل 10-ي!)"),
]
SPEAK_MODEL = {
  (9, 1): [
    "Heute haben wir drei neue Wörter: der Dialog, wieso und durcheinander.",
    "Der Dialog ist lang. Wieso ist das so? Alles ist durcheinander.",
  ],
  (9, 2): [
    "Heute haben wir drei neue Wörter: ebenfalls, gleichfalls und schweigen.",
    "Das ist ebenfalls wichtig. Das ist gleichfalls wichtig. Der Mann schweigt.",
  ],
  (9, 3): [
    "Heute haben wir drei neue Wörter: der Saal, der Teilnehmer und vorlesen.",
    "Der Saal ist groß. Die Teilnehmer sind hier. Wir möchten den Text vorlesen.",
  ],
  (9, 4): [
    "Heute haben wir drei neue Wörter: überreden, die Vermittlung und versprechen.",
    "Wir überreden den Mann. Die Vermittlung ist wichtig. Ich möchte etwas versprechen.",
  ],
  (9, 5): [
    "Heute haben wir drei neue Wörter: die Zweitsprache, siezen und der Treffpunkt.",
    "Deutsch ist meine Zweitsprache. Wir siezen den Lehrer. Der Treffpunkt ist am Bahnhof.",
  ],
  (9, 6): [
    "Heute haben wir ein neues Wort: die Strafe.",
    "Die Strafe ist neu. Der Mann bekommt eine Strafe.",
  ],
  (10, 1): [
    "Heute haben wir zwei neue Wörter: statistisch und durchschnittlich.",
    "Das ist statistisch wichtig. Der Preis ist durchschnittlich.",
  ],
  (10, 2): [
    "Heute haben wir drei neue Wörter: waagerecht, senkrecht und spitz.",
    "Die Achse ist waagerecht. Die Achse ist senkrecht. Der Berg ist spitz.",
  ],
  (10, 3): [
    "Heute haben wir drei neue Wörter: unterstreichen, virtuell und sichtbar.",
    "Wir unterstreichen das Wort. Der Kurs ist virtuell. Das Wort ist sichtbar.",
  ],
  (10, 4): [
    "Heute haben wir drei neue Wörter: die Studie, voraussichtlich und zufällig.",
    "Die Studie ist fertig. Das ist voraussichtlich gut. Das ist zufällig.",
  ],
  (10, 5): [
    "Heute haben wir drei neue Wörter: sämtliche, zumindest und zusätzlich.",
    "Sämtliche Kinder sind hier. Wir haben zumindest Zeit. Wir bekommen zusätzlich Geld.",
  ],
  (10, 6): [
    "Heute haben wir zwei neue Wörter: weltweit und zukünftig.",
    "Wir verkaufen weltweit. Das ist zukünftig wichtig.",
  ],
}
THEMA = {5: "الإعلام والرأي", 6: "السفر والثقافة",
  7: "البيئة والطبيعة", 8: "العمل والمهن", 9: "الاتصال والمناقشة", 10: "الأرقام والعرض",
}
CRITERIA_FIX = {
  "b1-u9-d1": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u9-d2": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u9-d3": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u9-d4": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u9-d5": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u9-d6": [("كلمات اليوم الخمس +", "كلمات اليوم الست +")],
  "b1-u10-d1": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u10-d2": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u10-d3": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u10-d4": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u10-d5": [("الخمس عشرة كلها", "الثمانية عشرة كلها")],
  "b1-u10-d6": [("كلمات اليوم الأربع +", "كلمات اليوم الست +")],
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
        out = ROOT / "tools/dev/.vocab-b1-enrich5-specs.json"
        out.write_text(json.dumps(make_specs(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"specs: {len(WORDS)} → {out}")
    else:
        patch_lessons()
