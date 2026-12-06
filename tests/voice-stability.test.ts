// tests/voice-stability.test.ts — test-audio-voice-stability: استقرار الأصوات عبر الجلسات (D20)
// الاستقرار الحقيقي (بصراحة): VITS/Piper عشوائي بالبذرة — لا بايتات متطابقة.
// الاستقرار = (1) الهوية مثبّتة لا تتذبذب + (2) التوقيع الطيفي: corr ≥0.93 بين التوليدات لنفس النص
import { describe, it, expect } from "vitest";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { AudioManifest } from "../content/schemas/index.js";
import { VOICE_ID, VOICE_ID_FEMALE, PINNED_VOICES, FEMALE_ROLES, AUDIO_ENGINE, VOICE_LICENSE } from "../src/lib/audio.js";
import { fullForm } from "../src/lib/lesson-runner.js";

const CONTENT = join(process.cwd(), "content");
const manifest = AudioManifest.parse(
  JSON.parse(readFileSync(join(CONTENT, "manifests/audio-manifest.a1-u1.json"), "utf8")),
);

function sha256(file: string): string {
  return createHash("sha256").update(readFileSync(file)).digest("hex");
}

function genOne(out: string): string {
  execFileSync("python3", [join(process.cwd(), "tools/gen-audio.py"), "one", "die Wohnung.", out], {
    encoding: "utf8", timeout: 120_000,
  });
  return out;
}

function genWav(out: string): string {
  execFileSync("python3", [join(process.cwd(), "tools/gen-audio.py"), "one-wav", "die Wohnung.", out], {
    encoding: "utf8", timeout: 120_000,
  });
  return out;
}

function compare(a: string, b: string): { specCorr: number; durRatio: number; envCorr: number } {
  return JSON.parse(
    execFileSync("python3", [join(process.cwd(), "tools/pcm_compare.py"), a, b], { encoding: "utf8" }),
  );
}

/** عتبة القياس الفعلي (2026-10-09): نفس الكلمة مرتين = 0.976 | كلمات مختلفة = 0.70–0.91 */
const SPEC_CORR_MIN = 0.93;

describe("استقرار الأصوات عبر الجلسات (test-audio-voice-stability)", () => {
  it("كل المسارات بالصوتين المثبَّتين حصراً (D20+D98/D100): الكلمات والإعلانات بالرئيسي — والأنثوي للحوار فقط", () => {
    const pinned: readonly string[] = PINNED_VOICES;
    const femaleRoles: readonly string[] = FEMALE_ROLES;
    for (const t of manifest.tracks) {
      expect(pinned).toContain(t.voiceParams.speaker);
      if (t.role === "word" || t.role === "announcement") expect(t.voiceParams.speaker).toBe(VOICE_ID);
      if (t.voiceParams.speaker === VOICE_ID_FEMALE) expect(femaleRoles).toContain(t.role);
    }
    const voices = Object.values(manifest.characterVoices);
    expect(voices).toHaveLength(8);
    for (const v of voices) expect(pinned).toContain(v);
  });

  it("الهوية الصوتية المعلنة متطابقة: المحرك المحلي والرخصة CC0", () => {
    expect(AUDIO_ENGINE).toBe("piper-tts-local");
    expect(VOICE_LICENSE).toContain("CC0");
    expect(manifest.generator).toBe(AUDIO_ENGINE);
    expect(manifest.voiceLicense).toBe(VOICE_LICENSE);
  });

  it("الحضور الصوتي ثابت: توليدان خامان لنفس الكلمة → نفس التوقيع الطيفي (corr ≥ 0.93)", () => {
    const a = genWav("/tmp/vs-wohnung-a.wav");
    const b = genWav("/tmp/vs-wohnung-b.wav");
    const c = compare(a, b);
    expect(c.specCorr).toBeGreaterThanOrEqual(SPEC_CORR_MIN);
    // VITS يغيّر الطول العيّني حتى ±28% (قياس فعلي) — المطلوب عدم الانزياح الجوهري
    expect(c.durRatio).toBeGreaterThan(0.6);
    expect(c.durRatio).toBeLessThan(1.7);
  }, 120_000);

  it("الحضور الصوتي ثابت عبر المسار الكامل (توليد → تطبيع → Opus) مرتين", () => {
    const a = genOne("/tmp/vs-wohnung-a.opus");
    const b = genOne("/tmp/vs-wohnung-b.opus");
    const c = compare(a, b);
    expect(c.specCorr).toBeGreaterThanOrEqual(SPEC_CORR_MIN);
    expect(c.durRatio).toBeGreaterThan(0.6);
    expect(c.durRatio).toBeLessThan(1.7);
  }, 120_000);

  it("N-043 (D230): نص مقطع الاسم = الشكل الكامل بالأداة (تُسمَع كما تُرى)", () => {
    let checked = 0;
    for (const f of readdirSync(join(CONTENT, "words"))) {
      if (!f.endsWith(".json")) continue;
      const w = JSON.parse(readFileSync(join(CONTENT, "words", f), "utf8")) as {
        id: string; de: string; article?: string; wordClass: string;
      };
      if (w.wordClass !== "noun" || !w.article) continue;
      const t = manifest.tracks.find((x) => x.id === `word-${w.id}`);
      expect(t, `لا مقطع للاسم: ${w.id}`).toBeDefined();
      expect(t!.textDe).toBe(`${fullForm(w)}.`);
      checked++;
    }
    expect(checked).toBe(2191); // D615: +71 اسماً من توسعة b2-u6 «Gesundheit und Körper» (78 كلمة: 71 اسماً + 5 صفات + فعلان بلا مقطع-اسم!) · D614: +69 اسماً من توسعة b2-u5 «Wirtschaft» (78 كلمة: 69 اسماً + 5 صفات + 4 أفعل بلا مقطع-اسم!) · D613: +68 اسماً من توسعة b2-u4 «Medien» (78 كلمة: 68 اسماً + 7 صفات + 3 أفعال بلا مقطع-اسم!) · D612: +62 اسماً من توسعة b2-u3 «Technik und Bildung» (78 كلمة: 62 اسماً + 10 صفات + 6 أفعال بلا مقطع-اسم!) · D611: +71 اسماً من توسعة b2-u2 «Umwelt und Klima» (78 كلمة: 71 اسماً + 7 صفات بلا مقطع-اسم!) · D564: +55 اسماً من توسعة b2-u1 «Gesellschaft» (78 كلمة: 55 اسماً + 23 صفة بلا مقطع-اسم!) · D602: +7 أسماء من a2-u15 (الكلمات الرسمية! chunk/صفة لا يُعدّان!) · D601: +18 اسماً من b2-u12 (تركيز الامتحان! B2 كامل!) · D600: +18 اسماً من b2-u11 (العمل والمستقبل!) · D599: +18 اسماً من b2-u10 (نقد المصادر!) · D598: +18 اسماً من b2-u9 (التعليم والتعلم — Zimmerman!) · D597: +18 اسماً من b2-u8 (النقل والعالم — القارة والكوكب والصحراء!) · D596: +18 اسماً من b2-u15 (الطريق بعد الامتحان!) · D595: +18 اسماً من b2-u14 (اليوم الحاسم!) · D594: +18 اسماً من b2-u13 (التكثيف والامتحان!) · الدبوس: +21 اسماً من إغلاق الفجوة الأخيرة (politisch صفة + konsumieren فعل لا يُعدّان!) — u7 «البيئة والمجتمع» (D593 · N-383 — Umweltverschmutzung/Kraftwerk/Müllabfuhr/Gift/Landwirtschaft/Bauer/Ernte/Sturm/Fabrik/Industrie/Benzin/Krise/Politik/politisch(صفة!)/Politiker/Gewerkschaft/Asyl/Jugend/Senioren/Einwohner/Risiko/konsumieren(فعل!)/Konsum — عشرون اسماً! u7 85/85 = اكتمال B1 كاملاً!) · +29 من إغلاق فجوات u2+u6 (D592 · N-382 — Terrasse/Hausmeister/Klingel/Briefkasten/Stecker/Grundstück/Korridor/Treppenhaus/Mauer/Abfalleimer/Garderobe/Rundfahrt/Gebirge/Burg/Küste/Ozean/Tourismus/Kostüm/Ballett/Vergnügen/Bühne/Flöte/Oper/Hügel/Landung/Metropole/Fasching/Auftritt/Sand — تسعة وعشرون اسماً! u2 80/80 · u6 85/85) · +19 من إغلاق فجوات B1 — u1+u4 (D591 · N-381 — Strafzettel/Vorfahrt/Fahrzeug/Fußgänger/Gehsteig/Einfahrt/Tankstelle/Einbahnstraße/Ausfahrt/Lexikon/Kuli/Intelligenz/Kandidat/Nachhilfe/Intensivkurs/Wissenschaftler/Mensa/Gymnastik/Orchester — تسعة عشر اسماً! u1 80/80 · u4 85/85!) · +22 من إغلاق فجوات B1 — u5+u3 (D590 · N-380 — Magazin/Reklame/Serie/Studio/Kanal/Annonce/Kabel/Lautsprecher/Video/Monitor/Fotografie/Kassette/Festplatte/Schmerzmittel/Krankenpfleger/Brust/Schwangerschaft/Wärme/Atem/Vitamin/Zahnbürste/Zahncreme — اثنان وعشرون اسماً! u5 80/80 · u3 85/85!) · +13 من إغلاق فجوات B1 الأربع (D589 · N-379 — Fachmann/Personal/Sekretär/Ordner/Vertreter/Entlassung/Vertretung/Rente/Gegner/Prozess/Faktor/Gedicht/Literatur — ثلاثة عشر اسماً! u8+u9+u10+u11 أكملت أهداف الدستور!) · +20 من b1-u12 الدفعة الثالثة — اكتمال الوحدة! (D588 · N-378 — Bürger/Bevölkerung/Migration/Migrant/Arbeitsstelle/Anwalt/Verwaltung/Kantine/Kommunikation/Konferenz/Reaktion/Referat/Wetterbericht/Reportage/Recherche/Infektion/Temperatur/Langeweile/Überraschung/Zufall — عشرون اسماً! verändern فعل لا يُعدّ!) · +16 من b1-u12 الدفعة الثانية (D587 · N-377 — Gedanke/Erziehung/Kursleiter/Lerner/Gewohnheit/Eile/Rede/Dialekt/Botschaft/Form/Fortsetzung/Einführung/Experte/Erhöhung/Broschüre/Eröffnung — ستة عشر اسماً!) · +3 من b1-u12 إغناء (D586! Aufforderung/Abbildung/Augenblick — ثلاثة أسماء!) · +17 من b2-u7 (D585! النفس والصحة — achtsam صفة لا تُعدّ!) · +3 من b2-u6-d6 في D557 — Aktivität/Erschöpfung/Gesundheitswesen! (ثلاثة أسماء! الختام الكبير لـB2!) · +3 من b2-u6-d5 في D556 — Belastung/Genesung/Nahrungsmittel! (ثلاثة أسماء! توازن الصحّة!) · +3 من b2-u6-d4 في D555 — Hygiene/Ansteckung/Immunsystem! (ثلاثة أسماء! الوقاية والحماية!) · الألفية الثانية من الكلمات! · +3 من b2-u6-d3 في D554 — Operation/Heilung/Symptom! (ثلاثة أسماء! مسار العلاج!) · +3 من b2-u6-d2 في D553 — Ernährung/Entspannung/Pflege! (ثلاثة أسماء! عادات الصحّة!) · +3 من b2-u6-d1 في D552 — Behandlung/Vorsorge/Diagnose! (ثلاثة أسماء! الوحدة 6: الصحّة والعافية!) · +3 من b2-u5-d6 في D550 — Armut/Reichtum/Spende! (ثلاثة أسماء! قيم الاقتصاد!) · +2 من b2-u5-d5 في D549 — Hersteller/Rückgabe (اسمان! gebraucht صفة لا تُعدّ!) · +3 من b2-u5-d4 في D548 — Arbeitgeber/Anstellung/Ruhestand! (ثلاثة أسماء! مسار العمل!) · +2 من b2-u5-d3 في D547 — Finanzen/Zinsen (اسمان جمع فقط! finanzieren فعل لا يعدّ!) · +1 من b2-u5-d2 في D546 — Lieferung (اسم واحد! produzieren فعل + sparsam صفة = لا يعدّان!) · +3 من b2-u5-d1 في D545 — Wirtschaft/Verbraucher/Verschwendung! (ثلاثة أسماء! الوحدة 5: الاقتصاد!) · +1 من b2-u4-d6 في D543 — Aufklärung (اسم واحد! sachlich/gerecht صفتان لا تُعدّان!) · +1 من b2-u4-d5 في D542 — Datenschutz (اسم واحد! kommentieren/befragen فعلان لا يعدّان!) · +0 من b2-u4-d4 في D541 — argumentieren/folgern/belegen (ثلاثة أفعال! لا تُعدّ!) · +1 من b2-u4-d3 في D540 — Zensur (اسم واحد! hinterfragen فعل + misstrauisch صفة = لا يعدّان!) · +2 من b2-u4-d2 في D539 — Ereignis/Medium (اسمان! übertragen فعل لا يعدّ!) · +3 من b2-u4-d1 في D538 — Redaktion/Sender/Werbung! (ثلاثة أسماء! الوحدة 4: الإعلام!) · +3 من b2-u3-d6 في D536 — Wissenschaft/Gedächtnis/Gehirn! (ثلاثة أسماء! الوحدة 3 تكتمل!) · +2 من b2-u3-d5 في D535 — Kenntnis/Fachwissen! (اسمان! و wandeln فعل بلا مقطع-اسم!) · +2 من b2-u3-d4 في D534 — Automatisierung/Technologie! (اسمان! و programmieren فعل بلا مقطع-اسم!) · +3 من b2-u3-d3 في D533 — Roboter/Algorithmus/Vernetzung! (ثلاثة أسماء!) · +3 من b2-u3-d2 في D532 — Experiment/Innovation/Erkenntnis! (ثلاثة أسماء!) · +3 من b2-u3-d1 في D531 — Bildung/Technik/Digitalisierung! (ثلاثة أسماء! الوحدة 3 تبدأ!) · +2 من b2-u2-d6 في D529 — Gleichgewicht/Emission! (اسمان! و bewusst صفة بلا مقطع-اسم!) · +2 من b2-u2-d5 في D528 — Hitze/Erderwärmung! (اسمان! و bewahren فعل بلا مقطع-اسم!) · +3 من b2-u2-d4 في D527 — Flut/Trinkwasser/Entdeckung! (ثلاثة أسماء!) · +1 من b2-u2-d3 في D526 — Klimawandel! (اسم واحد! و recyceln/schonen فعلان بلا مقطع-اسم!) · +1 من b2-u2-d2 في D525 — Ressource! (اسم واحد! و erneuerbar صفة/verbrennen فعل بلا مقطع-اسم!) · +2 من b2-u2-d1 في D524 — Nachhaltigkeit/Auswirkung! (اسمان! و verschmutzen فعل بلا مقطع-اسم!) · +2 من b2-u1-d6 في D522 — Nachbarschaft/Anteilnahme! (اسمان! و vergeben فعل بلا مقطع-اسم!) · +2 من b2-u1-d5 في D521 — Gerechtigkeit/Würde! (اسمان! و spenden فعل بلا مقطع-اسم!) · +2 من b2-u1-d4 في D520 — Ermutigung/Ablehnung! (اسمان! و warnen فعل بلا مقطع-اسم!) · +2 من b2-u1-d3 في D519 — Integration/Gleichheit! (اسمان! و beistehen فعل بلا مقطع-اسم!) · +2 من b2-u1-d2 في D518 — Einsatz/Höflichkeit! (اسمان! و vermitteln فعل بلا مقطع-اسم!) · +3 من b2-u1-d1 في D517 — Vorbild/Toleranz/Begegnung! (ثلاثة أسماء! مسار B2 يبدأ!) // +2 من b1-u14-d6 في D515: +2 من b1-u14-d6 في D515 — Mut/Puffer! (اسمان!) // +3 من b1-u14-d5 في D514: +3 من b1-u14-d5 في D514 — Akzent/Intonation/Selbstvertrauen! (ثلاثة أسماء!) // +3 من b1-u14-d4 في D513: +3 من b1-u14-d4 في D513 — Handschrift/Schreibweise/Satzzeichen! (ثلاثة أسماء!) // +3 من b1-u14-d3 في D512: +3 من b1-u14-d3 في D512 — Prüfungsteil/Einzelheit/Block! (ثلاثة أسماء!) // +3 من b1-u14-d2 في D511: +3 من b1-u14-d2 في D511 — Hilfsmittel/Zugang/Sitzplatz! (ثلاثة أسماء!) // +2 من b1-u14-d1 في D510: +2 من b1-u14-d1 في D510 — Urkunde/Punktzahl! (و abschneiden فعل منفصل بلا مقطع-اسم!) · +1 من b1-u13-d6 في D508 — Übergang! (و verfestigen فعل ver- بلا مقطع-اسم!) · +3 من b1-u13-d5 في D507 — Muster/Vorlage/Format! (ثلاثة أسماء!) · +1 من b1-u13-d4 في D506 — Formulierung! (و verfassen/einhalten فعلان بلا مقطع-اسم!) · +1 من b1-u13-d3 في D505 — Zeitdruck! (و flüssig صفة/beschleunigen فعل بلا مقطع-اسم!) · +2 من b1-u13-d2 في D504 — Zusammenhang/Bedingung! (ولogisch صفة بلا مقطع-اسم!) · +1 من b1-u13-d1 في D503 — Merkmal! (وerkennen فعل er- وأwendig ظرف بلا مقطع-اسم!) · +2 من b1-u12-d6 في D501 — Rückblick/Ausblick! (مركبان من Blick!) · +1 من b1-u12-d5 في D500 — Anerkennung! (ونachweisen/benoten فعلان بلا مقطع-اسم!) ·  +1 من b1-u12-d3 في D498 — Aussprache! (fließend/spontan صفتان بلا مقطع-اسم!) ·  +2 من b1-u12-d2 في D497 — Zeitplan/Disziplin! (وEinteilen فعل منفصل بلا مقطع-اسم!) ·  +3 من b1-u12-d1 في D496 — Wortschatz/Zertifikat/Konzentration! (الوحدة 12 تبدأ!) ·  +2 من b1-u11-d6 في D494 — Zusammenhalt/Erfüllung! (وverwirklichen فعل بلا مقطع-اسم!) ·  +3 من b1-u11-d5 في D493 — Sichtweise/Schwerpunkt/Wertschätzung! (والأفعال الثلاثة + verständlich/ausführlich/beispielsweise/gespannt/geduldig/aufmerksam/hilfreich/selbstverständlich/präzise بلا مقطع-اسم!) ·  +7 من b1-u11-d4 في D492 — Entwurf/Überblick/Darstellung/Kreativität/Handwerk/Ehrenamt/Vielfalt! (والأفعال الثلاثة + wöchentlich/monatlich/selten/ziemlich/nachhaltig بلا مقطع-اسم!) ·  +6 من b1-u11-d3 في D491 — Hauptteil/Karteikarte/Leidenschaft/Motivation/Mitmensch/Aufmerksamkeit! (والأفعال الثلاثة + sozial/nebenbei/hauptsächlich/insbesondere/bereits/häufig بلا مقطع-اسم!) ·  +9 من b1-u11-d2 في D490 — Roman/Märchen/Kapitel/Handlung/Spannung/Atmosphäre/Erfindung/Genuss/Begeisterung! (والأفعال الثلاثة + neugierig/unterhaltsam/berührend بلا مقطع-اسم!) ·  +9 من b1-u11-d1 في D489 — Strategie/Hauptaussage/Schlüsselbegriff/Kontext/Vermutung/Fragestellung/Absatz/Gesellschaft/Gemeinschaft! (والأفعال الأربعة + gezielt/ehrenamtlich بلا مقطع-اسم!) · +3 من b1-u10-d6 في D487 — Bilanz/Fazit/Genauigkeit! · +8 من b1-u10-d5 في D486 — Drittel/Zehntel/Handvoll/Dutzend/Bruch/Mehrzahl/Million/Rate! (والظروف السبعة بلا مقطع-اسم!) · +10 من b1-u10-d4 في D485 — Auswertung/Erhebung/Stichprobe/Prognose/Wachstum/Niveau/Verteilung/Spanne/Stand/Anzahl! (والأفعال الأربعة + repräsentativ بلا مقطع-اسم!) · +11 من b1-u10-d3 في D484 — Vortrag/Gliederung/Stichwort/Folie/Erläuterung/Betonung/Argument/Argumentation/Zuhörer/Zuhörerschaft/Überleitung! (والأفعال الأربعة بلا مقطع-اسم!) · +11 من b1-u10-d2 في D483 — Diagramm/Grafik/Tabelle/Achse/Balken/Skala/Spitze/Tiefpunkt/Zeitraum/Verlauf/Schwankung! (والأفعال الثلاثة + rückläufig بلا مقطع-اسم!) · +12 من b1-u10-d1 في D482 — Prozent/Anteil/Statistik/Durchschnitt/Anstieg/Rückgang/Tendenz/Hälfte/Zunahme/Abnahme/Kurve/Komma! (والأفعال الثلاثة + stabil بلا مقطع-اسم!) · +2 من b1-u9-d6 في D480 — Versöhnung/Frieden! (والفعل sich versöhnen بلا مقطع-اسم!) · +10 من b1-u9-d5 في D479 — Moderation/Runde/Redebeitrag/Beteiligung/Abstimmung/Mehrheit/Minderheit/Beschluss/Rolle/These! (والأفعال الخمسة بلا مقطع-اسم!) · +11 من b1-u9-d4 في D478 — Entschädigung/Erstattung/Kulanz/Gutschein/Reklamation/Unannehmlichkeit/Ausnahme/Regelung/Angelegenheit/Anliegen/Zufriedenheit! (والأفعال الأربعة بلا مقطع-اسم!) · +11 من b1-u9-d3 في D477 — Vordergrund/Hintergrund/Mittelpunkt/Rand/Szene/Protokoll/Uhrzeit/Absprache/Gebäude/Geste/Übersicht! (والأفعال الأربعة بلا مقطع-اسم!) · +4 من b1-u9-d2 في D476 — Unterbrechung/Einwand/Unterhaltung/Zusammenfassung! (والسبعة أدوات + الأفعال الأربعة بلا مقطع-اسم!) · +8 من b1-u9-d1 في D475 — Rückfrage/Klärung/Missverständnis/Hinweis/Konflikt/Vereinbarung/Einigung/Behauptung! (والستة أفعال + konkret بلا مقطع-اسم!) · +1 من b1-u8-d6 في D473 — Zusage! (و besetzen فعل بلا مقطع-اسم!) · +8 من b1-u8-d5 في D472 — Auftrag/Anleitung/Betreuung/Leitung/Meister/Azubi/Lehrling/Verhältnis! (والسبعة أفعال + geschickt بلا مقطع-اسم!) · +8 من b1-u8-d4 في D471 — Geburtsdatum/Daten/Angaben/Wohnort/Grundschule/Einleitung/Abschnitt/Verweis! (و5 أفعال + persönlich/unterschrieben بلا مقطع-اسم!) · +8 من b1-u8-d3 في D470 — Arbeitnehmer/Arbeitszeit/Überstunden/Kollegin/Chefin/Präsentation/Mobilität/Weiterbildung! (والستة أفعال + organisiert بلا مقطع-اسم!) · +7 من b1-u8-d2 في D469 — Nachfrage/Teilnahme/Fortbildung/Briefumschlag/Inhalt/Beschreibung/Praktikant! (والأفعال الثمانية + mündlich بلا مقطع-اسم!) · +9 من b1-u8-d1 في D468 — Tätigkeit/Qualifikation/Bewerber/Vollzeit/Teilzeit/Lohn/Lehre/Kopie/Lehrstelle! (والصفات والأفعال الستة بلا مقطع-اسم!) · +1 من b1-u7-d6 في D467 — Sorge! (وzerstören فعل بلا مقطع-اسم!) · +7 من b1-u7-d5 في D466 — Verbot/Recht/Vergangenheit/Modell/Gewinn/Schuld/Gewissen! (الأفعال sowohl/weder/entweder/nutzen/vorhaben + reif-صفة بلا مقطع-اسم!) · +1 من b1-u6-d6 في D460 — Rückkehr! · +9 من b1-u6-d5 في D459 — Kauf/Käufer/Schein/Bargeld/Souvenir/Anzahlung/Geldautomat/Entfernung/Abenteuer! · +11 من b1-u6-d4 في D458 — Notruf/Feuerwehr/Notausgang/Rettung/Unglück/Dieb/Alarm/Brieftasche/Besserung/Batterie/Aushilfe! · +9 من b1-u6-d3 في D457 — Beschwerde/Verlust/Ersatz/Fundbüro/Schaden/Ware/Alternative/Forderung/Dokument! · +7 من b1-u6-d2 في D456 — Freude/Respekt/Kellnerin/Menü/Nachspeise/Übernachtung/Kompromiss! · كل الأسماء ذات الأداة (+10 من b1-u6-d1 في D455 — Abschied/Erlebnis/Tradition/Heimweh/Passagier/Tal/Gasthaus/Denkmal/Galerie/Katalog! · +2 من b1-u5-d6 في D453 — Medien/Publikum! · +5 من b1-u5-d5 في D452 — Humor/Laune/Stimmung/Vorwurf/Wunder! · +3 من b1-u5-d4 في D451 — Vorschrift/Rücksicht/Verhalten! · +4 من b1-u5-d3 في D450! · +8 من b1-u5-d2 في D449! · +12 من b1-u5-d1 في D448! · +2 من b1-u4-d6 في D446 — Betrieb/Herausforderung! · +7 من b1-u4-d5 في D445! · +7 من b1-u4-d4 في D444! · +8 من b1-u4-d3 في D443! · +13 من b1-u4-d2 في D442! · +14 من b1-u4-d1 في D441! · +2 من b1-u3-d6 في D439 — Herz/Knochen! · +12 من b1-u3-d5 في D438! · +12 من b1-u3-d4 في D437! · +5 من b1-u3-d3 في D436 — Erholung/Diät/Schritt/Luft/Folge! · +6 من b1-u3-d2 في D435! · +10 من b1-u3-d1 في D434! · +2 من b1-u2-d6 في D432 — Beginn/Aufenthalt! · +2 من b1-u2-d5 في D431 — Schulden/Einkauf! · +5 من b1-u2-d4 في D430 · +3 من b1-u2-d3 في D429 · +10 من b1-u2-d2 في D428 · +11 من b1-u2-d1 في D427 · +2 من b1-u1-d6 في D425 — Abschluss/Planung! · +3 من b1-u1-d5 في D424 — Tatsache/Standpunkt/Streit! · +7 من b1-u1-d4 في D423 — Garantie/Mangel/Betrag/Zahlung/Anspruch/Eindruck/Enttäuschung! · +4 من b1-u1-d3 في D421 — Besprechung/Regel/Zusammenarbeit/Begründung! · +9 من b1-u1-d2 في D420 — U-Bahn/Radfahrer/Rückfahrt/Gefahr/Kontrolle/Fahrbahn/Gegend/Umgebung/Billett! · +8 من b1-u1-d1 في D419 — Umleitung/Streik/Störung/Ursache/Geduld/Verständnis/Strecke/Mühe! · 602 − 15 العارية N-137 · +0 من a2-u13-d6 في D408 (قطع-2-بلا-مقطع-اسم!) · +2 من a2-u13-d5 في D407 (Luxemburger/Deutsche! + luxemburgisch-صفة-بلا-مقطع!) · +2 من a2-u13-d4 في D406 (Gramm/Kilogramm-das!) · +0 من a2-u13-d3 في D405 (ظروف-3-بلا-مقطع-اسم!) · +0 من a2-u13-d2 في D404 (ترتيبيات-4-بلا-مقطع-اسم!) · +0 من a2-u13-d1 في D403 (قطع-4-بلا-مقطع-اسم!) · +3 من a2-u12-d6 في D401 (Pferd/Vogel/See — وarm-صفة بلا مقطع-اسم!) · +1 عارية D377 (Luxemburg → 16!) · +3 من a2-u11-d2 في D390 (Künstlerin/Schauspielerin/Handwerkerin!) · +4 من a2-u11-d3 في D391 (Model/Babysitter/Fach/Zukunft — وLieblings-صفة بلا مقطع-اسم!) · +3 من a2-u11-d4 في D392 (Juli/August/September!) · +3 من a2-u11-d5 في D393 (Oktober/November/Dezember!) · +2 من a2-u11-d6 في D394 (Arbeitstag/Werktag!) · +4 من a2-u12-d1 في D396 (Antwortbogen/Prüfer/Wörterbuch/Abitur — وauf-Deutsch-قطعة بلا مقطع-اسم!) · +3 من a2-u12-d2 في D397 (Biologie/Chemie/Physik — والفعلان basteln/bauen بلا مقطع-اسم!) · +5 من a2-u12-d3 في D398 (Mathematik/Latein/Geografie/Religion/Sozialkunde — كلها-أسماء!) · +4 من a2-u12-d4 في D399 (Cousin/Cousine/Enkel/Enkelin — والضمير-mancher-والحرف-her بلا مقطع-اسم!) · +0 من a2-u12-d5 في D400 (بلا-أسماء: grau/lila/rosa/offen-صفات + anders-حال!) · +3 من a2-u11-d1 في D389 (Koch/Musiker/Techniker!) · +1 من a2-u10-d6 في D387 (WC — وerlaubt-صفة بلا مقطع-اسم!) · +0 من a2-u10-d5 في D386 (بلا-أسماء: ca./d.-h.-حرفان + getrennt/geschieden-صفتان + tagsüber-ظرف!) · +1 من a2-u10-d4 في D385 (PC — والصفة/الظروف بلا مقطع-اسم!) · +1 من a2-u10-d3 في D384 (Sekretariat — والظروف-الخمسة بلا مقطع-اسم!) · +4 من a2-u10-d2 في D383 (Kaufmann + Bäcker + Mechaniker + Direktor — والحرفان wegen/außerhalb بلا مقطع-اسم!) · +3 من a2-u10-d1 في D382 (Polizist/Angestellte/Auszubildende) · +1 من a2-u9-d6 في D380 (Europäer) · +1 من a2-u9-d4 في D378 (Schirm) · +1 من a2-u9-d3 في D377 (Klassenfahrt — وLuxemburg عارية!) · +4 من a2-u9-d2 في D376 (Österreicher + Schweizer + Franke + Rappen) · +3 من a2-u9-d1 في D375 (ICE + Motorroller + Schiff) · +2 من a2-u8-d6 في D373 (Blog + E-Book) · +3 من a2-u8-d5 في D372 (Krankenkasse + Stipendium + Rentner) · +5 من a2-u8-d4 في D371 (Kunst + Journalist + Autor + Workshop + Comic) · +2 من a2-u8-d3 في D370 (Übersetzung + Datei) · +9 من a2-u5-d5 في D350 · +13 من a2-u5-d4 في D349 · +6 من a2-u5-d3 في D348 · +11 من a2-u5-d2 في D347 · +8 من a2-u4-d1 في D338 · +6 من a2-u4-d2 في D339 · +7 من a2-u4-d3 في D340 · +3 من a2-u4-d4 في D342 · +7 من a2-u4-d5 في D343 · +9 من a2-u5-d1 في D346 · +2 من a2-u1-d2 في D312 · +3 من a2-u1-d3 في D313 · +5 من a2-u1-d4 في D314 · +3 من a2-u1-d5 في D315 · +2 من a2-u1-d6 في D316 · +7 من a2-u2-d1 في D318 · +4 من a2-u2-d2 في D319 · +5 من a2-u2-d3 في D320 · +3 من a2-u2-d4 في D321 · +3 من a2-u2-d5 في D322 · +2 من a2-u3-d1 في D327 · +3 من a2-u3-d2 في D328 · +7 من a2-u3-d3 في D330 · +2 من a2-u3-d4 في D333 · +2 من a2-u3-d5 في D334 · +6 من a2-u6-d1 في D353 · +4 من a2-u6-d2 في D354 · +4 من a2-u6-d4 في D356 · +2 من a2-u6-d5 في D357 (Tier + Zeitschrift) · +2 من a2-u6-d6 في D358 (Ding + Sache) · +6 من a2-u7-d2 في D362 (Artikel + Bluse + Jeans + Poster + T-Shirt + Webseite) · +5 من a2-u7-d4 في D364 (Kredit + Taschengeld + Fundsachen + Fotoapparat + Erdgeschoss) · +4 من a2-u8-d1 في D368 (Blatt + Person + Situation + Interesse) · +6 من a2-u8-d2 في D369 (Tablet + Laptop + Mobiltelefon + Apparat + Homepage + Link))
  });

  it("الملف الملتزم من نفس الصوت: التوقيع الطيفي ≥ 0.93 مع إعادة التوليد + سلسلة البصمة موثّقة", () => {
    const committed = join(CONTENT, "words/audio/de-DE/word-wohnung.opus");
    const regen = genOne("/tmp/vs-wohnung-c.opus");
    const c = compare(committed, regen);
    expect(c.specCorr).toBeGreaterThanOrEqual(SPEC_CORR_MIN);
    // سلسلة الالتزام: المانيفست يثبّت بصمة الملف الفعلي (لا وثيقة بلا تشغيل)
    const track = manifest.tracks.find((t) => t.id === "word-wohnung")!;
    expect(track.hash).toBe(`sha256:${sha256(committed)}`);
  }, 120_000);
});
