#!/usr/bin/env python3
"""tools/dev/listening-sample.py — عينة الحكم السمعي قبل الإطلاق (N-011 · N-122 · D234).

يشتق 29 مقطعاً حتمياً من مصادرها (لا اختيار يدوي):
  أ. التسعة عشر مدخلاً «تحت التحقق السمعي» في معجم النطق (كاشف devoicing + Bäckerei + فئة الطول الخمسة + الإطباق النهائي — Q24).
  ب. الثلاثة المصحّحة يقيناً (circa · Abteilung · holt — الفونيم/النبر/الطول كان خطأً فيُنطق خطأً).
  ج. المعلَّمان فوق عتبة السرعة (fc-11 — N-122 · word-in-der-nacht — N-263 — D408).
  د. أسرع 5 أسطر حوار بعده (السرعة والطبيعية).
المقطع الممثّل للكلمة: word-* أولاً ثم num-* ثم الأول أبجدياً. يكتب docs/reports/listening-sample.md.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEXICON = ROOT / "tools/pronunciation-lexicon.json"
OUT = ROOT / "docs/reports/listening-sample.md"

_spec = importlib.util.spec_from_file_location("speech_rate", ROOT / "tools/dev/speech-rate.py")
assert _spec and _spec.loader
_speech = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_speech)

TRIO = ("circa", "Abteilung", "holt")
TRIO_Q = {
    "circa": "هل أولها ts (تْس) كما في zirka لا k؟",
    "Abteilung": "هل النبر على المقطع الثاني (-tei-) لا الأول؟",
    "holt": "هل o طويلة (hohlt) لا قصيرة (Holz)؟",
}
LENGTH_Q = {  # D239 (N-039/N-012): فئة الطول — السؤال عن طول الحركة لا همس الصامت
    "Portugal": "هل الـu قصيرة (Portugal) لا ممدودة؟",
    "Arabisch": "هل الـa المنبورة طويلة (Araabisch)؟",
    "damals": "هل الـa الأولى طويلة (daamals)؟",
    "Datum": "هل الـa طويلة والـu قصيرة (Daatum)؟",
    "Spanien": "هل الـa طويلة (Schpaanien)؟",
}


def rep_track(tracks: list[str]) -> str:
    for pref in ("word-", "num-"):
        c = sorted(t for t in tracks if t.startswith(pref))
        if c:
            return c[0]
    return sorted(tracks)[0]


def main() -> int:
    lex = json.loads(LEXICON.read_text(encoding="utf-8"))["entries"]
    rows = {r["id"]: r for r in _speech.measure()}
    sample: list[dict] = []

    ear = sorted((e for e in lex if e.get("earReview")), key=lambda e: e["word"])
    assert len(ear) == 20, f"earReview = {len(ear)} لا 20 — حدّث الاختبار المثبّت أولاً"  # D319: +Erlaubnis // D318: +Projekt // D316: +Zeugnis
    for e in ear:
        t = rep_track(e["regeneratedTracks"])
        r = rows[t]
        if e["word"] == "Bäckerei":
            q = "هل الحركة قبل r قصيرة (bäckeREI) لا طويلة؟"
        elif e["word"] in LENGTH_Q:
            q = LENGTH_Q[e["word"]]
        else:
            q = f"هل الصامت المصحّح مهموس في السمع؟ (المرجع {e.get('referenceIpa', '')})"
        sample.append({"id": t, "word": e["word"], "why": "تحت التحقق السمعي (Q24)", "q": q,
                       "text": r["textDe"], "wpm": r["wpm"], "lesson": (r["lessonRefs"] or ["—"])[0]})

    trio = {e["word"]: e for e in lex if e["word"] in TRIO}
    assert set(trio) == set(TRIO), "الثلاثي المصحّح ناقص من المعجم"
    for w in TRIO:
        t = rep_track(trio[w]["regeneratedTracks"])
        r = rows[t]
        sample.append({"id": t, "word": w, "why": "تصحيح يقيني (فونيم/نبر/طول)", "q": TRIO_Q[w],
                       "text": r["textDe"], "wpm": r["wpm"], "lesson": (r["lessonRefs"] or ["—"])[0]})

    flagged = [r for r in rows.values() if r["wpm"] > 200.0 and r["words"] >= 3]
    # D559/N-364: +b1m1-h3-d1-l2 · +b1m1-h3-d2-l1 · D562/N-367: +b2m1-h3-d5-l1 · D566: +21 سطر حوار جديد (سرعة نطق ناعمة D214: تُبلَّغ ولا تُعاد)
    assert {f["id"] for f in flagged} == {"fc-11", "word-in-der-nacht", "b1m1-h3-d1-l2", "b1m1-h3-d2-l1", "b2m1-h3-d5-l1", "b1u14d6-l1", "b2u6d5-l2", "b1u11d1-l6", "b1u12d3-l7", "a2u4d6-l1", "b1u3d2-l6", "b1u10d3-l5", "b1u2d4-l5", "a2u4d6-l2", "b1u2d2-l1", "b1u1d1-l4", "a2u8d1-l2", "b1u3d4-l3", "b1u4d2-l6", "b1u14d1-l6", "b1u4d5-l1", "a2u1d6-l4", "b1u12d2-l2", "b1u5d4-l4", "a2u6d5-l8", "b2u1d6-l6", "b2u7d2-l2", "b2u8d2-l5", "b2u8d5-l1", "b2u8d5-l7", "b2u12d5-l1", "a2u15d5-l5"}, "المعلَّم تغيّر — راجع N-122/N-263/N-364/N-367/D566/D585/D597"
    NREF = {"fc-11": ("N-122", "هل يُفهم من أول استماع؟ إن بدا سريعاً يُعاد بصياغة أطول لا بضبط السرعة."),
            "word-in-der-nacht": ("N-263", "هل يُفهم من أول استماع؟ القطعة تُقال سريعة طبيعياً — «أعد» تعني قرار مالك."),
            "b1m1-h3-d1-l2": ("N-364", "هل يُفهم من أول استماع؟ «Das tut mir leid.» تُقال سريعة طبيعياً — لا ضبط ولا إعادة (D214)."),
            "b1m1-h3-d2-l1": ("N-364", "هل يُفهم من أول استماع؟ جملة توماس الطويلة سريعة — إن لزم يُعاد بصياغة أطول لا بضبط السرعة."),
            "b2m1-h3-d5-l1": ("N-367", "هل يُفهم من أول استماع؟ جملة بطيئة المعنى سريعة النطق (237) — إن لزم يُعاد بصياغة أطول لا بضبط السرعة.")}
    for _n in ["b1u14d6-l1", "b2u6d5-l2", "b1u11d1-l6", "b1u12d3-l7", "a2u4d6-l1", "b1u3d2-l6",
               "b1u10d3-l5", "b1u2d4-l5", "a2u4d6-l2", "b1u2d2-l1", "b1u1d1-l4", "a2u8d1-l2",
               "b1u3d4-l3", "b1u4d2-l6", "b1u14d1-l6", "b1u4d5-l1", "a2u1d6-l4", "b1u12d2-l2",
               "b1u5d4-l4", "a2u6d5-l8", "b2u1d6-l6", "b2u7d2-l2",
               "b2u8d2-l5", "b2u8d5-l1", "b2u8d5-l7", "b2u12d5-l1", "a2u15d5-l5"]:
        NREF.setdefault(_n, ("D602" if _n.startswith("a2u15") else ("D601" if _n.startswith("b2u12") else ("D597" if _n.startswith("b2u8") else "D566")), "هل يُفهم من أول استماع؟ سطر حوار سريع (ناعم D214) — إن لزم يُعاد بصياغة أطول لا بضبط السرعة."))
    for f in sorted(flagged, key=lambda r: r["id"]):
        nref, q = NREF[f["id"]]
        sample.append({"id": f["id"], "word": "—", "why": f"فوق العتبة: {f['wpm']} كلمة/دقيقة ({nref})",
                       "q": q, "text": f["textDe"], "wpm": f["wpm"],
                       "lesson": (f["lessonRefs"] or ["—"])[0]})

    taken = {s["id"] for s in sample}
    fast = sorted((r for r in rows.values() if r["role"] == "dialogue" and r["id"] not in taken),
                  key=lambda r: -r["wpm"])[:5]
    for r in fast:
        sample.append({"id": r["id"], "word": "—", "why": f"من أسرع الحوارات: {r['wpm']} كلمة/دقيقة",
                       "q": "هل السرعة طبيعية والنطق واضح؟", "text": r["textDe"], "wpm": r["wpm"],
                       "lesson": (r["lessonRefs"] or ["—"])[0]})

    assert len(sample) == 60, f"العينة = {len(sample)} لا 60"  # D602: +a2u15d5-l5 (ناعم D214!) // D601: +b2u12d5-l1 (ناعم D214!) // D597: +b2u8d2-l5/b2u8d5-l1/b2u8d5-l7 (ناعم D214!) // D585: +b2u7d2-l2 (ناعم D214!) // D566: +21 سطر حوار // D562: +b2m1-h3-d5-l1 (N-367) // D559: +b1m1-h3-d1-l2 · +b1m1-h3-d2-l1 (N-364) // D408: +word-in-der-nacht // D319: +Erlaubnis // D318: +Projekt // D316: +Zeugnis
    for i, s in enumerate(sample, 1):
        print(f"{i:>2}. {s['id']:<18} «{s['text']}» — {s['why']}")

    lines = ["# عينة الحكم السمعي قبل الإطلاق (30 مقطعاً)",
             "",
             "أُعدّت آلياً بتاريخ 2026-10-25 من: معجم النطق (العشرون «تحت التحقق السمعي» + الثلاثة المصحّحة) + مقياس السرعة (المعلَّمان fc-11 وword-in-der-nacht + أسرع 5 حوارات).",
             "حكمك هنا يُغلق N-011 (جودة النطق) وN-122 (سرعة fc-11) وN-263 (سرعة word-in-der-nacht). لا شيء يُعاد توليده قبل حكمك.",
             "",
             "## كيف تستمع",
             "",
             "- سطر الحوار: افتح درسه في التطبيق واضغط زر الصوت عند السطر (عمود الدرس يدلّك عليه).",
             "- مقطع الكلمة (word-*): من بطاقة الكلمة في درسها.",
             "- أو اطلب مني توليد الملفات الثلاثين دفعة واحدة بصوتها المسجّل نفسه.",
             "",
             "| # | المقطع | النص | لماذا هذا المقطع | ماذا تحكم | الحكم |",
             "|---|---|---|---|---|---|"]
    for i, s in enumerate(sample, 1):
        lines.append(f"| {i} | `{s['id']}` ({s['lesson']}) | «{s['text']}» | {s['why']} | {s['q']} | ☐ سليم · ☐ أعد |")
    lines += ["",
              "## بعد الحكم",
              "",
              "- «سليم» على التسعة عشر ⇒ تُرفع علامة «تحت التحقق السمعي» وتُغلق N-011.",
              "- «سليم» على fc-11 ⇒ تُغلق N-122. «أعد» ⇒ يُعاد بصياغة أطول (قرار D185: لا ضبط سرعة).",
              "- «سليم» على word-in-der-nacht ⇒ تُغلق N-263. «أعد» ⇒ قرار مالك (النص ثابت — القطعة نفسها).",
              "- أي «أعد» ⇒ يُصحَّح المعجم/المقطع وتُعاد المسارات ثم تُعرض عليك ثانية.",
              ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nكُتبت: {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
