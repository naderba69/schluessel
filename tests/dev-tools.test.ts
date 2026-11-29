// tests/dev-tools.test.ts — أدوات الفحص داخل المستودع (N-104) + بوابة سرعة الكلام (قرار المالك على N-015 — D182)
import { describe, it, expect } from "vitest";
import { parseFile } from "../tools/lib/content-disk.js";
import { Lesson } from "../content/schemas/index.js";
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";

const ROOT = join(__dirname, "..");

describe("tools/dev — N-104: أدوات الفحص لا تضيع مع الصندوق", () => {
  it("أدوات tools/dev موجودة ومذكورة في README · .dev-cache في .gitignore", () => {
    const tools = ["fetch-official.sh", "check-lesson.ts", "speech-rate.py", "owner-review.py", "docs-sync.py", "notes.py", "gate.ts", "content-diff.ts", "hooks/pre-push", "lexicon-sync.py", "check-duden-links.py", "listening-sample.py", "bootstrap.sh", "content-index.py", "build-phrase-bank.ts"];
    for (const f of [...tools, "README.md"]) expect(existsSync(join(ROOT, "tools/dev", f)), f).toBe(true);
    const readme = readFileSync(join(ROOT, "tools/dev/README.md"), "utf8");
    for (const f of tools) expect(readme).toContain(f);
    expect(readFileSync(join(ROOT, ".gitignore"), "utf8")).toMatch(/^\.dev-cache\/$/m);
  });

  it("fetch-official.sh يقرأ البصمات من ملفات القوائم المثبَّتة لا من ثوابت مكتوبة", () => {
    const sh = readFileSync(join(ROOT, "tools/dev/fetch-official.sh"), "utf8");
    expect(sh).toContain("content/wordlists/goethe-a1-sd1.json");
    expect(sh).toContain("content/wordlists/goethe-a2.json");
    expect(sh).toContain("content/wordlists/goethe-b1.json");
    expect(sh).toContain("tools/pronunciation-reference.de.json");
    expect(sh).toContain("sha256sum");
    expect(sh).not.toMatch(/\b[0-9a-f]{40}\b/); // لا blob مكتوب يدوياً
  });

  it("check-lesson.ts يعمل على درس حقيقي ويعلن إن كانت المقارنة الرسمية متاحة", () => {
    const out = execFileSync("npx", ["tsx", "tools/dev/check-lesson.ts", "a1-u12-d5", "--json"], { cwd: ROOT, encoding: "utf8", timeout: 120_000 });
    const r = JSON.parse(out) as { summary: { lessonId: string; lines: number; names: string[]; officialAvailable: boolean }; hits: { line: string }[] };
    expect(r.summary.lessonId).toBe("a1-u12-d5");
    expect(r.summary.lines).toBeGreaterThan(100);
    expect(r.summary.names).toContain("Yusuf"); // من properNouns في ملف الترقية
    expect(typeof r.summary.officialAvailable).toBe("boolean");
    expect(r.hits.some((h) => h.line.includes("Thema"))).toBe(true);
  });
});

describe("D182/D214 — سرعة الكلام ناعمة (report-only): العتبة 200 تُبلَّغ ولا توقف — وكل معلَّم مذكور في DECISIONS.md", () => {
  it("speech-rate.py --json: المقيس كل المسارات ذات النص · المعلَّم يُطبَع ويُذكَر في القرارات (D214: ناعم بأمر المالك D185 — لا ضبط ولا إعادة)", () => {
    const out = execFileSync("python3", ["tools/dev/speech-rate.py", "--json"], { cwd: ROOT, encoding: "utf8" });
    const r = JSON.parse(out) as { threshold: number; minWords: number; measured: number; flagged: { id: string; wpm: number }[]; byRole: Record<string, { tracks: number; meanWpm: number; max: number }> };
    expect(r.threshold).toBe(200);
    expect(r.minWords).toBe(3);
    expect(r.measured).toBeGreaterThan(2000);
    expect(r.byRole.dialogue!.tracks).toBeGreaterThan(1000);
    console.log("flagged:", JSON.stringify(r.flagged.map((f) => `${f.id} ${f.wpm}`)));
    const log = readFileSync(join(ROOT, "DECISIONS.md"), "utf8");
    for (const f of r.flagged) expect(log, f.id).toContain(f.id);
  });

  it("الأسطر المُبطَأة بـlengthScale خاص بالسطر مسجَّلة في المانيفست بالقيمة نفسها — ولا سطر أسرع من سكربته", () => {
    const manifest = JSON.parse(readFileSync(join(ROOT, "content/manifests/audio-manifest.a1-u1.json"), "utf8")) as { tracks: { id: string; voiceParams: { lengthScale?: number } }[] };
    const byId = new Map(manifest.tracks.map((t) => [t.id, t]));
    let perLine = 0;
    for (const f of readdirSync(join(ROOT, "content/audio-scripts"))) {
      if (!f.endsWith(".json")) continue;
      const s = JSON.parse(readFileSync(join(ROOT, "content/audio-scripts", f), "utf8")) as { lengthScale: number; lines: { id: string; lengthScale?: number }[] };
      for (const l of s.lines) {
        if (l.lengthScale === undefined) continue;
        perLine++;
        expect(l.lengthScale, l.id).toBeGreaterThanOrEqual(s.lengthScale);
        expect(byId.get(l.id)?.voiceParams.lengthScale, l.id).toBe(l.lengthScale);
      }
    }
    expect(perLine).toBe(20); // 19 سطراً قاسها speech-rate فوق 200 في D182 + ki-6 (إملاء ≤132 بعد إعادة صياغته — D183)
  });
});

describe("D187 — البوابة الواحدة وفرق المحتوى والخطّاف الحقيقي", () => {
  it("package.json: gate · content:diff · hooks:install — ولا husky ميّت", () => {
    const pkg = JSON.parse(readFileSync(join(ROOT, "package.json"), "utf8")) as { scripts: Record<string, string>; devDependencies: Record<string, string> };
    expect(pkg.scripts.gate).toBe("tsx tools/dev/gate.ts");
    expect(pkg.scripts["content:diff"]).toBe("tsx tools/dev/content-diff.ts");
    expect(pkg.scripts["hooks:install"]).toContain("core.hooksPath tools/dev/hooks");
    expect(existsSync(join(ROOT, ".husky"))).toBe(false);
    expect(pkg.devDependencies.husky).toBeUndefined();
  });

  it("خطّاف pre-push قابل للتنفيذ · يمنع main · يشغّل البوابة", () => {
    const p = join(ROOT, "tools/dev/hooks/pre-push");
    expect(existsSync(p)).toBe(true);
    expect(statSync(p).mode & 0o111).not.toBe(0);
    const sh = readFileSync(p, "utf8");
    expect(sh).toContain("refs/heads/main");
    expect(sh).toContain("tools/dev/gate.ts");
  });

  it("D197: خطأ مخطط في ملف محتوى يُقرأ — اسم الملف + المسار + الرسالة (لا تتبّع Zod خام)", () => {
    const lesson = JSON.parse(readFileSync(join(ROOT, "content/lessons/a1/a1-u6-d6.json"), "utf8")) as { canDoDaily: string[] };
    lesson.canDoDaily.push("ثالث");
    expect(() => parseFile(Lesson, "/x/content/lessons/a1/a1-u6-d6.json", lesson)).toThrow(/content\/lessons\/a1\/a1-u6-d6\.json \(1 خلل\):\n {2}• canDoDaily: /u);
    expect(parseFile(Lesson, "/x/content/lessons/a1/a1-u6-d6.json", JSON.parse(readFileSync(join(ROOT, "content/lessons/a1/a1-u6-d6.json"), "utf8"))).id).toBe("a1-u6-d6");
  });
  it("D197: lexicon-sync.py --check متزامن (N-099 آلية) · package.json فيه bootstrap", () => {
    const out = execFileSync("python3", ["tools/dev/lexicon-sync.py", "--check"], { cwd: ROOT, encoding: "utf8", timeout: 60_000 });
    expect(out).toMatch(/lexicon-sync: متزامن — ناقص 0 · زائد 0/u);
    const pkg = JSON.parse(readFileSync(join(ROOT, "package.json"), "utf8")) as { scripts: Record<string, string> };
    expect(pkg.scripts.bootstrap).toBe("bash tools/dev/bootstrap.sh");
  }, 60_000); // D216: مهلة صريحة كسائر اختبارات العمليات — الخادم البطيء كان يوقّت الـ5s الافتراضية (CI فشل 784/785)
  it("D242 (N-050): content-index.py --check + build-phrase-bank.ts --check متزامنان — الفهرس والبنك من المحتوى الحي", () => {
    const idx = execFileSync("python3", ["tools/dev/content-index.py", "--check"], { cwd: ROOT, encoding: "utf8", timeout: 60_000 });
    expect(idx).toMatch(/محدَّث/);
    const bank = execFileSync("npx", ["tsx", "tools/dev/build-phrase-bank.ts", "--check"], { cwd: ROOT, encoding: "utf8", timeout: 120_000 });
    expect(bank).toMatch(/محدَّث/);
  }, 180_000);
  it("gate.ts --quick --json: كل خطوة لها معرّف وملخّص ورقم · التقرير بثلاثة أسطر", () => {
    // D235: DUDEN_LINKS=skip — vitest يختبر التوصيل لا الشبكة (الفحص الحقيقي خطوة البوابة وحدها) · والفشل يرفق مخرج البوابة المتداخلة
    let out: string;
    try {
      out = execFileSync("npx", ["tsx", "tools/dev/gate.ts", "--quick", "--json", "--did", "اختبار"], { cwd: ROOT, encoding: "utf8", timeout: 300_000, env: { ...process.env, DUDEN_LINKS: "skip" } });
    } catch (e) {
      const err = e as { stdout?: unknown; stderr?: unknown; message?: string };
      throw new Error(`البوابة المتداخلة سقطت — مخرجها:\n${String(err.stdout ?? "")}\n--- stderr ---\n${String(err.stderr ?? err.message ?? e)}`);
    }
    const r = JSON.parse(out) as { ok: boolean; quick: boolean; results: { id: string; ok: boolean; soft: boolean; summary: string }[]; report: string };
    expect(r.quick).toBe(true);
    expect(r.results.map((x) => x.id)).toEqual(["tsc", "validate", "docs", "notes", "audit", "lexicon", "links", "speech", "rotation"]); // lexicon من D197 · links من D234 · rotation من D575
    expect(r.results.filter((x) => !x.ok && !x.soft)).toEqual([]); // D214: الناعم (speech) يُبلَّغ ولا يوقف — كمنطق البوابة نفسها
    expect(r.report.split("\n")).toHaveLength(3);
    expect(r.report).toContain("1. **ما نُفّذ:** اختبار");
    expect(r.report).toContain("3. **ما ينكسر:**");
  }, 300_000);

  it("D234 (N-028): check-duden-links.py --collect-only يجمع الروابط الفريدة بلا شبكة — كلها بنمط rechtschreibung", () => {
    const out = execFileSync("python3", ["tools/dev/check-duden-links.py", "--collect-only"], { cwd: ROOT, encoding: "utf8", timeout: 60_000 });
    const lines = out.trim().split("\n");
    expect(lines[0]).toMatch(/duden-links: (\d+) رابطاً فريداً/u);
    const urls = lines.slice(1);
    expect(urls.length).toBe(1669); // D602: +15 (a2-u15! الكلمات الرسمية!) // D601: +18 (b2-u12! تركيز الامتحان!) // D600: +18 (b2-u11! العمل والمستقبل!) // D599: +18 (b2-u10! نقد المصادر!) // D598: +18 (b2-u9! التعليم والتعلم!) // D597: +18 (b2-u8! النقل والعالم!) // D596: +18 (b2-u15! الطريق بعد الامتحان!) // D595: +18 (b2-u14! اليوم الحاسم!) // D594: +18 (b2-u13! التكثيف والامتحان!) // D585: +18 (b2-u7! النفس والصحة!) // D557: +3 (b2-u1-d1! Vorbild/Toleranz/Begegnung — مسار B2 يبدأ!) // D515: +2 (b1-u14-d6! Mut/Puffer) // D514: +3 (b1-u14-d5! Akzent/Intonation/Selbstvertrauen) // D513: +3 (b1-u14-d4! Handschrift/Schreibweise/Satzzeichen) // D512: +3 (b1-u14-d3! Prüfungsteil/Einzelheit/Block) // D511: +3 (b1-u14-d2! Hilfsmittel/Zugang/Sitzplatz) // D510: +15 (b1-u11-d1!) // D487: +3 (b1-u10-d6!) // D486: +15 (b1-u10-d5!) // D485: +15 (b1-u10-d4!) // D484: +15 (b1-u10-d3!) // D483: +15 (b1-u10-d2!) // D482: +14 (b1-u10-d1! 16 كلمة) // D480: +3 (b1-u9-d6!) // D479: +15 (b1-u9-d5!) // D478: +15 (b1-u9-d4!) // D477: +15 (b1-u9-d3!) // D476: +15 (b1-u9-d2!) // D475: +15 (b1-u9-d1!) // D473: +2 (b1-u8-d6!) // D472: +15 (b1-u8-d5!) // D471: +15 (b1-u8-d4!) // D470: +15 (b1-u8-d3!) // D469: +15 (b1-u8-d2!) // D468: +15 (b1-u8-d1!) // D467: +2 (b1-u7-d6!) // D466: +13 (b1-u7-d5!) // D460: +2 (b1-u6-d6!) // D459: +13 (b1-u6-d5!) // D458: +13 (b1-u6-d4!) // D457: +13 (b1-u6-d3!) // D456: +13 (b1-u6-d2!) // D455: +13 (b1-u6-d1!) // D453: +2 (b1-u5-d6!) // D452: +13 (b1-u5-d5!) // D451: +13 (b1-u5-d4!) // D450: +13 (b1-u5-d3!) // D449: +13 (b1-u5-d2!) // D448: +13 (b1-u5-d1!) // D446: +2 (b1-u4-d6!) // D445: +13 (b1-u4-d5!) // D444: +13 (b1-u4-d4!) // D443: +15 (b1-u4-d3!) // D442: +13 (b1-u4-d2!) // D441: +19 (b1-u4-d1!) // D439: +2 (b1-u3-d6!) // D438: +15 (b1-u3-d5!) // D437: +15 (b1-u3-d4!) // D436: +16 (b1-u3-d3!) // D435: +15 (b1-u3-d2!) // D434: +13 (b1-u3-d1!) // D432: +2 (b1-u2-d6!) // D431: +15 (b1-u2-d5!) // D430: +13 (b1-u2-d4!) // D429: +13 (b1-u2-d3!) // D428: +13 (b1-u2-d2!) // D427: +13 (b1-u2-d1!) // D425: +2 (Abschluss/Planung!) // D424: +15 (روابط b1-u1-d5 الخمسة عشر!) // D423: +14 (روابط b1-u1-d4 الأربعة عشر!) // D419: +13 (روابط b1-u1-d1 الثلاثة عشر!) // D408: +2 عارية (Nacht · Mitternacht — متحقق حياً قبل الدفع!) // D407: +3 (luxemburgisch-عارية! + Luxemburger_Einwohner/Deutsche_Frau-عبر-البحث-سابقة-See! — متحقق حياً قبل الدفع!) // D406: +2 عارية (Gramm · Kilogramm — متحقق حياً قبل الدفع!) // D405: +3 عارية (zweimal · dreimal · viermal — متحقق حياً قبل الدفع!) // D404: +4 عارية (erste · zweite · dritte · vierte — متحقق حياً قبل الدفع!) // D403: +0 (القطع-4-بلا-Duden — سابقة-auf-Deutsch/Antwortbogen!) // D401: +4 (Pferd · Vogel · arm · See_Meer-مشتقة-بحث! (العارية-404!) — متحقق حياً قبل الدفع!) // D400: +5 عارية (grau · lila · rosa · anders · offen — متحقق حياً قبل الدفع!) // D399: +6 (Cousin · Cousine · Enkel_Nachfahre-مشتقة-بحث! (العارية-404-كاحل!) · Enkelin · her · manch — متحقق حياً قبل الدفع!) // D398: +5 عارية (Mathematik · Latein · Geografie · Religion · Sozialkunde — متحقق حياً قبل الدفع!) // D397: +5 عارية (Biologie · Chemie · Physik · basteln · bauen — متحقق حياً قبل الدفع!) // D396: +3 (Pruefer-ب-ue! · Woerterbuch-ب-oe! · Abitur — متحقق حياً قبل الدفع! — وAntwortbogen-بلا-Duden-ولا-wiktionary (الرسمي-يثبتها!)!) // D394: +2 عارية (Arbeitstag · Werktag — متحقق حياً قبل الدفع!) // D393: +3 عارية (Oktober · November · Dezember — متحقق حياً قبل الدفع!) // D392: +3 (Juli_Monat/August_Monat-مشتقة-بحث! (العارية-404!) · September-عارية! (der · die-September!) — متحقق حياً قبل الدفع!) // D391: +3 (Model_Mannequin-مشتقة-بحث! (المعنى-عارضة!) · Babysitter · Fach — متحقق حياً قبل الدفع!) // D390: +3 عارية (Kuenstlerin-ب-ue! · Schauspielerin · Handwerkerin — متحقق حياً قبل الدفع!) // D389: +3 (Koch_Kuechenchef-مشتقة-بحث! (العارية-404!) · Musiker · Techniker — متحقق حياً قبل الدفع!) // D387: +2 عارية (erlaubt · WC — متحقق حياً قبل الدفع!) // D386: +5 عارية (getrennt · geschieden · tagsueber · ca_ · d__h_ — متحقق حياً قبل الدفع!) // D385: +4 مشتقة (geehrt-قاعدة! · z__B_! · usw_! · PC_Computer! — متحقق حياً قبل الدفع، العاري-usw/PC-404!) // D384: +6 فريدة عارية (Sekretariat · montags · dienstags · mittwochs · donnerstags · freitags — متحقق حياً قبل الدفع!) // D383: +6 فريدة (wegen_infolge_bezueglich · auszerhalb_Praeposition · Kaufmann · Baecker · Mechaniker · Direktor — متحقق حياً قبل الدفع، العاري-wegen يُحوِّل للمشتق! + العاري-ausserhalb-404 فالبحث!) // D382: +3 فريدة (Polizist · Angestellter · Auszubildender — متحقق حياً قبل الدفع، عارية!) // D380: +2 فريدة (Europaeer · europaeisch — متحقق حياً قبل الدفع، عارية-بae!) // D379: +3 فريدة (viertel · samstags · sonntags — متحقق حياً قبل الدفع، عارية! — وviertel مشتركة للعبارتين!) // D378: +4 فريدة (Schirm · jemand · niemand · nirgends — متحقق حياً قبل الدفع، عارية!) // D377: +4 فريدة (Luxemburg_Staat · Klassenfahrt · recht_haben · auszer_Praeposition — متحقق حياً قبل الدفع، العاري-Luxemburg روزا!/ausser-404! — وkein مكررة من a1-u5-d6!) // D376: +6 (Oesterreicher · Schweizer_Einwohner · oesterreichisch · schweizerisch · Franken_Waehrungseinheit · Rappen — متحقق حياً قبل الدفع، العاري-Schweizer/Franke مرفوضان!) // D375: +6 (abschlieszen · Motorroller · Schiff · ICE · Morgen_Tageszeit · Fall_Sache — متحقق حياً قبل الدفع) // D373: +2 (Blog · E_Book — متحقق حياً قبل الدفع) // D372: +4 (sterben · Krankenkasse · Stipendium · Rentner — متحقق حياً قبل الدفع) // D371: +5 (Kunst · Journalist · Autor · Workshop · Comic — متحقق حياً قبل الدفع) // D370: +5 (aussprechen · übersetzen · Übersetzung · herunterladen · Datei — متحقق حياً قبل الدفع) // D369: +6 (Tablet · Laptop · Mobiltelefon · Apparat · Homepage · Link — متحقق حياً قبل الدفع) // D368: +6 (Blatt · austragen · Person · Situation · Interesse · teilen — متحقق حياً قبل الدفع) // D366: +2 (surfen · eigen — متحقق حياً قبل الدفع) // D365: +4 (austauschen · herstellen · einzeln · einige — متحقق حياً قبل الدفع) // D364: +5 (Kredit_Anleihe · Taschengeld · Fundsache · Fotoapparat · Erdgeschoss — متحقق حياً قبل الدفع، العاري-Kredit 404!) // D363: +5 (klug · intelligent · dumm · tief · privat — متحقق حياً قبل الدفع) // D362: +6 (Artikel · Bluse · Jeans_Hose · Poster · T_Shirt · Webseite — متحقق حياً قبل الدفع) // D361: +6 (blond · kuehl · bewoelkt · neblig · windig · reich — متحقق حياً قبل الدفع) // D358: +2 (Sache · Ding_Gegenstand — متحقق حياً قبل الدفع) // D357: +4 (Tier · renovieren · Zeitschrift · nebenan — متحقق حياً قبل الدفع) // D356: +5 (Produkt · aktuell · Ermaeszigung · Geldboerse · Reinigung — متحقق حياً قبل الدفع) // D355: +5 (mindestens · weich · meistens · lassen · schrecklich — متحقق حياً قبل الدفع) // D354: +6 (Cafeteria · Service_Dienstleistung · Lust · preiswert · Qualitaet · selbst_selber — متحقق حياً قبل الدفع) // D353: +6 (Gericht_Essen · Hamburger_Speise · Bohne · Rind · Schwein · Mineralwasser — متحقق حياً قبل الدفع) // D351: +2 (paar_einige_wenige · wenigstens — متحقق حياً قبل الدفع) // D350: +3 (Basketball · Sportplatz · Titel — متحقق حياً قبل الدفع) // D349: +3 (SMS_Kurzmitteilung · Topf · Stundenplan — متحقق حياً قبل الدفع) // D348: +3 (Saenger · Paar · Mannschaft — متحقق حياً قبل الدفع) // D347: +3 (Weihnachten · Umzug · Karneval — متحقق حياً قبل الدفع) // D346: +2 (Ball_Spielgeraet · Raetsel — متحقق حياً قبل الدفع) // D344: +2 (drinnen · drueben — عارٍ حيّ، متحقق قبل الدفع) // D343: +2 (Quiz · Tafel — عارٍ حيّ، متحقق قبل الدفع) // D342: +2 (Fan · Hauptstadt — عارٍ حيّ، متحقق قبل الدفع) // D340: +2 (Verkehrsmittel · Schloss — عارٍ حيّ، متحقق قبل الدفع) // D338: +2 (Flohmarkt · Bibliothek — عارٍ حيّ، متحقق قبل الدفع) // D335: +2 (modern_neu_modisch · einig — العاري 404 فالمشتق، متحقق حياً) // D334: +2 (Unterschied · Gegenteil — عارٍ حيّ، متحقق قبل الدفع) // D333: +2 (Mittel_Arznei · Menge — متحقق حياً قبل الدفع، بلا N مفتوحة) // D332: Orange ← Orange_Frucht (متحقق حياً: مؤنث · die Orangen — أمسكه CI) // D330: +3 (Sprechstunde · Krankenschwester · Orange — مشتق نمطياً، تحقق حيّ مؤجل N-190) // D329: Creme العاري 404 ← Creme_Salbe_Sueszspeise (متحقق حياً: مؤنث · die Cremes — أمسكه CI + قاعدة ß→sz في N-186) // D328: +3 (Creme · Parfuem · Kosmetik — تحققا حياً Parfuem/Kosmetik فأُغلقت N-185) // D327: +2 (Koerper · Magen — مشتق نمطياً، تحقق حيّ مؤجل N-183) // D324: +2 (berichten · beraten — مشتق نمطياً، تحقق حيّ مؤجل N-178) // D323: Zettel العاري 404 ← Zettel_Blatt_Papier_Notiz (متحقق حياً: مذكر · die Zettel — أمسكه CI) // D322: +3 (Krankheit · Fuehrerschein · Zettel — مشتق نمطياً، تحقق حيّ مؤجل N-175) // D321: +3 (versuchen · Passwort · Mailbox — مشتق نمطياً، تحقق حيّ مؤجل N-172 — Termin سقطت: مكررة من a1-u3-d4) // D320: +3 (Vertrag · Anzug · Interview — مشتق نمطياً، تحقق حيّ مؤجل N-171) // D319: +3 (Erlaubnis · Wettbewerb · Luege — مشتق نمطياً، تحقق حيّ مؤجل N-169) // D318: +3 (Bewerbung · Gehalt_Lohn · Buero — متحقق حياً) // D316: +2 (Stift_Schreibgeraet · Zeugnis — متحقق حياً) // D315: +3 (verreisen · singen · Witz — متحقق حياً) // D314: +3 (Ferien · streiten · Angst — متحقق حياً) // D313: +3 (Unterkunft · reiten · Zelt_Konstruktion) // D312: +3 (werden_Vollverb · weggehen · Erfahrung) // D238: 270 بعد حذف الميت — مثبت بدقة: أي رابط جديد يُحدّثه عمداً
    expect(new Set(urls).size).toBe(urls.length); // فريدة
    for (const u of urls) expect(u).toMatch(/^https:\/\/www\.duden\.de\/rechtschreibung\/(?:[A-Za-zÄÖÜäöüß_-]|%[0-9A-F]{2})+$/u);
  }, 60_000);

  it("D234 (N-011/N-122/N-263): listening-sample.py تشتق 30 مقطعاً حتمياً وتكتب وثيقة العينة", () => {
    const out = execFileSync("python3", ["tools/dev/listening-sample.py"], { cwd: ROOT, encoding: "utf8", timeout: 60_000 });
    expect(out.split("\n").filter((l) => /^\s*\d+\. \S+ /u.test(l))).toHaveLength(60); // D602: +a2u15d5-l5 (العينة 60!) // D601: +b2u12d5-l1 // D597: +b2u8d2-l5/b2u8d5-l1/b2u8d5-l7 // D585: +b2u7d2-l2 (العينة 55 — ناعم D214!) // D566: +21 سطر حوار (العينة 54) // D562: +b2m1-h3-d5-l1 (العينة 33 · N-367) // D559: +b1m1-h3-d1-l2 · +b1m1-h3-d2-l1 (العينة 32 · N-364) // D408: +word-in-der-nacht (العينة 30) // D319: +Erlaubnis (العينة 29) // D318: +Projekt (العينة 28)
    expect(out).toContain("fc-11");
    expect(out).toContain("word-in-der-nacht"); // D408: المعلَّم الثاني
    expect(out).toContain("word-circa");
    expect(out).toContain("word-datum"); // D239: فئة الطول في العينة
    expect(out).toContain("word-job"); // D241: الإطباق النهائي في العينة
    const doc = readFileSync(join(ROOT, "docs/reports/listening-sample.md"), "utf8");
    expect(doc).toContain("fc-11");
    expect(doc).toContain("word-in-der-nacht"); // D408
    expect(doc.match(/☐ سليم/g)).toHaveLength(60); // D602: (العينة 60!) // D597: // D585: +b2u7d2-l2 (55) // D566: +21 سطر حوار (54) // D562: +b2m1-h3-d5-l1 (N-367) // D559: +b1m1-h3-d1-l2 · +b1m1-h3-d2-l1 (N-364) // D408: +word-in-der-nacht // D319: +Erlaubnis // D318: +Projekt
  }, 60_000);

  it("content-diff.ts --json بين التزامين: ملخّص + تقارير بنصوص قبل/بعد", () => {
    // D417: دفعات التوسّع (1412 ملف كلمة!) تتجاوز حد الإخراج الافتراضي 1MB — 64MB هامش آمن
    const out = execFileSync("npx", ["tsx", "tools/dev/content-diff.ts", "HEAD~1", "HEAD", "--json"], { cwd: ROOT, encoding: "utf8", timeout: 120_000, maxBuffer: 64 * 1024 * 1024 });
    const r = JSON.parse(out) as { summary: { from: string; to: string; files: number; texts: number }; reports: { file: string; texts: { path: string }[] }[] };
    expect(r.summary.from).toBe("HEAD~1");
    expect(r.reports.length).toBe(r.summary.files);
    for (const f of r.reports) expect(f.file.startsWith("content/"), f.file).toBe(true);
  }, 120_000);
});
