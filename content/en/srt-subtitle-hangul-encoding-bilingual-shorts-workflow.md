---
title: "Bilingual SRT Encoding & Shorts Timing Receipt: Fixing Garbled Hangul (UTF-8 BOM) at $0/mo"
slug: srt-subtitle-hangul-encoding-bilingual-shorts-workflow
pillar: offline-workflows
date: "2026-12-18"
updated: "2026-12-18"
summary: "Fix Korean SRT encoding, flag overlaps and cues under 400 ms, and compare 12-month editor costs against a ₩49,900 local workflow at $0/mo."
verdict: "LOCAL FOR REPEAT EDITS"
verdict_tone: save
verdict_detail: "At ₩1,400 per dollar, ₩49,900 costs less than two $19.99 CapCut monthly payments when the local workflow covers the required work."
total_monthly: "$0 – $29/mo"
total_annual: "$35.64 – $348/yr"
setup_time: "20 min"
tags: ["srt", "hangul", "bilingual-subtitles", "offline-shorts"]
tool_slug: "srt-bilingual-checker"
product_cta: "long2short-studio"
receipt:
  - label: "Long2Short Studio: baseline purchase"
    value: "₩49,900 once ≈ $35.64; $0/mo"
  - label: "OpusClip Pro: monthly billing baseline"
    value: "$29/mo × 12 = $348"
  - label: "CapCut Pro: monthly billing baseline"
    value: "$19.99/mo × 12 = $239.88"
  - label: "Vrew: supplied mid-tier budget scenario"
    value: "$24/mo × 12 = $288; not a current tier quote"
  - label: "Local SRT validation script"
    value: "$0 software subscription; no network calls"
  - label: "Timing acceptance policy"
    value: "0 unintended overlaps; 0 cues under 400 ms"
chart:
  title: "12-month software spend"
  subtitle: "Supplied pricing baseline; subscriptions billed monthly; local purchase converted at ₩1,400/USD. Vrew is a budget scenario."
  unit: "$"
  bars:
    - label: "Long2Short Studio"
      sub: "One-time baseline purchase"
      value: 35.64
      display: "$35.64 once"
      tone: best
    - label: "CapCut Pro"
      sub: "$19.99/month baseline"
      value: 239.88
      display: "$239.88/12 months"
      tone: warn
    - label: "Vrew budget"
      sub: "$24/month scenario; not current tier"
      value: 288
      display: "$288/12 months"
      tone: neutral
    - label: "OpusClip Pro"
      sub: "$29/month baseline"
      value: 348
      display: "$348/12 months"
      tone: high
faqs:
  - q: "Must every Korean SRT contain a UTF-8 BOM?"
    a: "No. The optional signature is 3 bytes: EF BB BF. Use it when the receiving importer needs that hint; CapCut's export troubleshooting instead recommends UTF-8 without BOM."
  - q: "Does a cue lasting exactly 400 ms fail the flash check?"
    a: "No. The rule flags 0 < duration < 400 ms. Exactly 400 ms passes that threshold, although bilingual reading time still needs review."
  - q: "When does ₩49,900 beat the CapCut monthly baseline?"
    a: "At ₩1,400/USD, two $19.99 payments total ₩55,972, exceeding ₩49,900. This compares software fees and assumes the local workflow covers the required features."
sources:
  - label: "Unicode: UTF encodings and BOM FAQ"
    url: "https://www.unicode.org/faq/utf_bom.html"
    checked: "2026-12-18"
  - label: "Adobe: Import caption files from third-party services"
    url: "https://helpx.adobe.com/ca/premiere/desktop/add-text-images/insert-captions/import-caption-file-from-third-party-service.html"
    checked: "2026-12-18"
  - label: "CapCut: Import subtitles"
    url: "https://www.capcut.com/help/how-to-import-subtitles"
    checked: "2026-12-18"
  - label: "CapCut: Caption export troubleshooting"
    url: "https://www.capcut.com/help/captions-fail-to-export"
    checked: "2026-12-18"
  - label: "Blackmagic Design: DaVinci Resolve 19 New Features Guide"
    url: "https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_19_New_Features_Guide.pdf"
    checked: "2026-12-18"
  - label: "OpusClip: Official pricing"
    url: "https://www.opus.pro/pricing"
    checked: "2026-12-18"
  - label: "CapCut: Official pricing and checkout qualification"
    url: "https://www.capcut.com/pricing"
    checked: "2026-12-18"
  - label: "Vrew: Official December 2026 pricing change notice"
    url: "https://docs.channel.io/vrew-us/en/articles/Upcoming-changes-to-Vrew-Plans-and-Refund-Policy-on-December-1-2026-8b575244"
    checked: "2026-12-18"
---

## Fix the decoding decision before touching the timeline

Garbled Hangul usually requires an encoding investigation. A missing UTF-8 byte order mark can contribute when an importer guesses the wrong encoding, but **non-BOM UTF-8 is valid UTF-8**. There is no verified basis for claiming that Premiere, CapCut, and DaVinci Resolve universally require a BOM.

The practical repair is to preserve the original file, decode its bytes correctly, validate its cue structure, and export the encoding variant accepted by the destination. The validation script below requires no subscription and makes no network calls. The optional local editing purchase adds an upfront software cost.

Treat the frontmatter’s **20-minute setup** as a planning allowance for preparing the script and checking an import, not a measured completion time.

The pricing inputs and calculations are included directly in the [12-month benchmark table](#the-12-month-receipt) below.

## Why English survives while Korean breaks

SRT carries numbered text cues and timestamps without a dependable, universally enforced encoding declaration. Its `.srt` extension does not identify the character encoding.

ASCII letters, digits, and timestamp punctuation have the same byte representations in UTF-8 and many legacy encodings. Korean text does not. Consequently, an importer can recognize every timestamp while decoding the dialogue incorrectly.

UTF-8’s optional BOM is the byte sequence `EF BB BF`. It acts as an encoding signature; it does not change UTF-8’s byte order. Some recipients recognize that signature, while others do not expect it. [Unicode’s BOM FAQ](https://www.unicode.org/faq/utf_bom.html) documents both behaviors.

Separate these failure modes:

| Symptom | Diagnostic direction | Corrective action |
|---|---|---|
| Hangul becomes unrelated characters | Wrong decoder or previously saved mojibake | Recover the original bytes and decode using the known source encoding |
| Hangul appears as empty boxes | Font coverage or rendering problem | Select a font containing Korean glyphs and inspect the render |
| Import fails before displaying text | Cue syntax, encoding, or importer problem | Validate structure and test a minimal file |
| Text is correct but captions drift | Timing origin or edit mismatch | Check source-relative versus sequence-relative timestamps |

Adding a BOM cannot reconstruct text already replaced with question marks. Avoid decoding with replacement or ignored errors: those options can silently discard evidence needed for recovery.

## Premiere, CapCut, and Resolve need destination checks

**Premiere:** Adobe documents importing SRT as media and dragging it into a sequence to create a caption track. That documentation does not establish a universal BOM requirement. If correct UTF-8 imports incorrectly, test a BOM copy as a compatibility step and record the application version and operating system. [Adobe’s import instructions](https://helpx.adobe.com/ca/premiere/desktop/add-text-images/insert-captions/import-caption-file-from-third-party-service.html)

**CapCut:** Its import documentation specifies UTF-8. Its separate caption export troubleshooting explicitly recommends **UTF-8 without BOM** for encoding issues. Therefore, “always add a BOM” is an unreliable CapCut rule. Preserve both variants when moving between applications. [CapCut import guidance](https://www.capcut.com/help/how-to-import-subtitles), [export troubleshooting](https://www.capcut.com/help/captions-fail-to-export)

**DaVinci Resolve:** Blackmagic’s documentation supports SRT transcription interchange and stresses matching the file’s timecodes to the target clip. The cited guide does not establish a Korean BOM requirement. Check decoding and timecode alignment separately. [Blackmagic’s official guide](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_19_New_Features_Guide.pdf)

An encoding fix should leave timestamps unchanged. A timing repair should follow a documented editorial decision.

## Put both languages inside the same cue

For a portable bilingual master, place Korean and English on separate lines within each cue:

```srt
1
00:00:01,000 --> 00:00:02,600
설정을 저장하세요.
Save your settings.

2
00:00:02,600 --> 00:00:04,200
자막을 다시 가져오세요.
Import the subtitles again.
```

Each cue lasts **1,600 ms**. Their boundaries touch, producing **0 ms of overlap**.

This arrangement keeps both languages synchronized without duplicate overlapping cues in the same file. Retain separate language masters when a delivery platform needs independently selectable tracks.

SRT primarily transports text and timing. Check typography, wrapping, placement, and animation in the destination project and exported video; do not assume that the sidecar file preserves the editor’s appearance.

## Define overlap and flash checks exactly

Convert each timestamp to integer milliseconds:

```text
t_ms = ((hours × 60 + minutes) × 60 + seconds) × 1000 + milliseconds

duration_i = end_i - start_i

overlap(i, j) =
    max(0, min(end_i, end_j) - max(start_i, start_j))

invalid_duration = duration_i <= 0
flash_warning    = 0 < duration_i < 400
```

Use half-open intervals, `[start, end)`, for validation. A cue ending exactly when another begins does not overlap under this policy.

For example, `[1000, 2500)` and `[2400, 3000)` overlap by **100 ms**:

```text
min(2500, 3000) - max(1000, 2400) = 2500 - 2400 = 100
```

Check all still-active earlier cues. Comparing only neighboring entries can miss a long cue that overlaps several shorter cues.

The **400 ms threshold is an editorial warning policy**, not a universal accessibility standard. A cue lasting **399 ms** fails it; a cue lasting **400 ms** passes it. Passing does not establish readability. Bilingual text adds reading load, so inspect the combined text and actual rendered line breaks.

Do not automatically extend every short cue. An extension can create an overlap or carry dialogue across a cut. Merge, shorten, or retime against the audio and picture.

## Run a strict local validator and encoding exporter

Save this as `srt_qa.py`. It uses Python’s standard library, accepts ordinary UTF-8 with or without a BOM, and supports explicitly declared CP949 input. It refuses malformed cues, timing warnings, and overwriting the source.

```python
import argparse
import re
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("input", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--encoding", choices=["utf-8-sig", "cp949"],
                    default="utf-8-sig")
parser.add_argument("--bom", action="store_true")
args = parser.parse_args()

if args.input.resolve() == args.output.resolve():
    raise SystemExit("Choose an output path different from the source.")

# Strict decoding: never discard or replace undecodable bytes.
text = args.input.read_bytes().decode(args.encoding)
text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
if not text:
    raise SystemExit("Empty SRT.")
if "\ufffd" in text or "\ufeff" in text:
    raise SystemExit("Replacement character or embedded BOM: inspect source.")

stamp = r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}"
timing = re.compile(rf"({stamp}) --> ({stamp})")

def ms(value):
    h, m, s, milli = map(int, re.split(r"[:,]", value))
    return ((h * 60 + m) * 60 + s) * 1000 + milli

cues = []
issues = []
for expected, block in enumerate(re.split(r"\n[ \t]*\n", text), 1):
    lines = block.splitlines()
    if len(lines) < 3 or lines[0] != str(expected):
        raise SystemExit(f"Malformed or nonsequential cue {expected}.")
    match = timing.fullmatch(lines[1])
    if not match or not any(line.strip() for line in lines[2:]):
        raise SystemExit(f"Invalid timestamp or empty cue {expected}.")
    start, end = map(ms, match.groups())
    duration = end - start
    if duration <= 0:
        issues.append(f"Cue {expected}: nonpositive duration {duration} ms")
    elif duration < 400:
        issues.append(f"Cue {expected}: flash {duration} ms")
    cues.append((start, end, expected, lines[2:]))

if any(b[0] < a[0] for a, b in zip(cues, cues[1:])):
    issues.append("Source cues are not ordered by start time.")

active = []
for start, end, number, _ in sorted(cues):
    active = [cue for cue in active if cue[1] > start]
    if end > start:
        for old_start, old_end, old_number, _ in active:
            overlap = min(old_end, end) - max(old_start, start)
            if overlap > 0:
                issues.append(
                    f"Cues {old_number}/{number}: overlap {overlap} ms"
                )
        active.append((start, end, number, _))

if issues:
    print("\n".join(issues))
    raise SystemExit(1)

output_encoding = "utf-8-sig" if args.bom else "utf-8"
with args.output.open("x", encoding=output_encoding, newline="\n") as handle:
    handle.write(text + "\n")
print(f"PASS: {len(cues)} cues; wrote {output_encoding}")
```

Run the appropriate command:

```bash
# UTF-8 output without BOM
python3 srt_qa.py bilingual.srt bilingual.utf8.srt

# UTF-8 output with BOM for a destination requiring the signature
python3 srt_qa.py bilingual.srt bilingual.bom.srt --bom

# Only when the source encoding is known to be CP949
python3 srt_qa.py legacy.srt converted.bom.srt --encoding cp949 --bom
```

A successful decode does not prove semantic correctness: previously corrupted text may still be valid Unicode. Compare the output with the approved transcript. This validator also intentionally accepts a strict SRT subset rather than importer-specific timestamp extensions.

## The 12-month receipt

The complete pricing benchmark is included in the table below. The table and chart use the supplied StackReceipt pricing baseline consistently. They model **software spend**, excluding hardware, electricity, labor, additional services, and account-specific taxes or offers.

These figures are not all fresh checkout quotes. OpusClip’s official page supports its listed monthly price and annual alternative. CapCut says final pricing depends on the signed-in account. Vrew’s official December pricing notice differs from the supplied baseline, so its row is explicitly a **budget scenario**, not a currently purchasable Standard tier. The local purchase amount comes from the supplied baseline and was not independently reverified at checkout. [OpusClip pricing](https://www.opus.pro/pricing), [CapCut pricing](https://www.capcut.com/pricing), [Vrew pricing notice](https://docs.channel.io/vrew-us/en/articles/Upcoming-changes-to-Vrew-Plans-and-Refund-Policy-on-December-1-2026-8b575244)

| Option | Baseline payment model | Recurring monthly fee | First 12-month spend | Decision constraint |
|---|---|---:|---:|---|
| Long2Short Studio | ₩49,900 once | $0 | ≈ $35.64 | Confirm required editing features and license terms |
| CapCut Pro | Monthly subscription | $19.99 | $239.88 | Confirm account price and feature allowances |
| Vrew budget scenario | Modeled monthly budget | $24 | $288 | Replace with the selected current credit tier before purchasing |
| OpusClip Pro | Monthly subscription | $29 | $348 | Baseline allowance: 300 source-minute credits/month |

Annual billing changes the comparison. The supplied baseline lists OpusClip Pro at **$174/year** and CapCut Pro at **$179.99/year**, paid upfront. These alternatives are excluded from the chart, which compares monthly subscriptions over the same horizon. OpusClip’s official page confirms its annual amount and **3,600 credits over 12 months**. [OpusClip annual pricing](https://www.opus.pro/pricing)

Use the annual invoice amount directly. CapCut’s rounded **$15/month** annual equivalent would multiply to **$180**, not the baseline invoice of **$179.99**.

The local conversion and monthly-payment threshold are:

```text
Local USD equivalent = ₩49,900 ÷ ₩1,400/USD
                     ≈ $35.64

CapCut monthly payments needed to exceed the local purchase:
ceil(49,900 ÷ (19.99 × 1,400)) = 2

Two payments = $39.98 = ₩55,972
```

This threshold applies when local editing covers the work. Automatic clip selection, transcription, translation, and cloud collaboration can have separate value. Zero recurring software fees do not imply feature parity or zero operating cost.

## Deliver the receipt with the subtitle master

Before publishing, inspect Hangul in the text editor, imported captions, and exported video. Check the beginning, a middle section, the ending, and every flagged timing boundary. Confirm that bilingual lines remain readable on the intended display.

Keep the original bytes, approved transcript, validated SRT, chosen BOM variant, and destination application version together. That record makes the next import reproducible.

For the broader purchasing comparison, see the [offline Shorts editing receipt](/posts/opusclip-capcut-vrew-vs-offline-shorts-receipt/). For the local-data approach, see [offline browser workflows](/posts/offline-browser-workflows-csv-srt-sku-privacy/).

If the local feature set fits, review [Long2Short Studio](/go/buy-long2short/) against the **₩49,900 baseline**. Validate encoding and timing before spending money: neither defect inherently requires another subscription.
