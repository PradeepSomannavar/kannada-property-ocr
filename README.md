# Kannada property handwriting OCR

Dataset format v1 • recognition only • UTF-8 JSONL

One complete document may have many pages. Keep one PNG or JPG per page and one JSON object per handwritten region. Use the original pixel coordinates after fixing page orientation. Store each image once. Derive the model input from the rectangle at training and evaluation time. Do not draw boxes on the input. This is a dataset format, not a Bodhan training API.

## Daily batches

    data/2026-12-16/annotations.jsonl
    data/2026-12-16/images/S001-p01.png

The date is the collection date. Image paths start at data/. The following illustrates one pending row. Adapt the coordinates to the image.

    {"id":"S001-p01-r01","document_id":"S001","source_text_id":"story-001","style_id":"writer-017","image":"2026-12-16/images/S001-p01.png","bbox_xywh":[100,300,450,130],"source":"synthetic","kind":"transaction","split":"pending","status":"draft","reviewer":null,"prompt_text":"ನಗರ ಸರ್ವೆ ನಂ. 325/2","text":""}

* Use stable unique region IDs. All pages of one document share document_id. Reuse source_text_id for copies of the same source document. Use style_id for a pseudonymous writer or shared handwriting reference family. Group unknown historical writers by likely common source and check for duplicates manually.
* source is synthetic, human_copy or historical. kind can be transaction, holder_name, date, survey_number, amount or another consistent region category. bbox_xywh means left, top, width, height in pixels. Keep all Kannada marks. Check automatic boxes against the image.
* prompt_text is optional generation input. text is the transcription of what is actually visible. Keep numerals, punctuation, spelling and line breaks. Never silently fix a name. If an image renders a different word, transcribe the visible word or regenerate the image. Mark illegible regions unresolved and keep them pending.
* For test samples get two independent readings and resolve disagreements before assigning verified and recording a reviewer ID. The validator checks metadata only. It cannot judge handwriting. Only include approved, de-identified data. Keep sensitive originals outside Git. Do not place generated examples based on historical references into a split different from their originals.
* Commit batches after validation. Keep predictions outside data/. Track counts by distinct documents, writers and regions. Use Git LFS before scaling up binary storage.

## Evaluation

    python -m pip install -r requirements.txt
    python -m unittest
    python evaluate.py
    python evaluate.py --predictions runs/base.jsonl
    python evaluate.py --predictions runs/tuned.jsonl

Run from repository root. The default split is test. Use --split val during development. Provide exactly one prediction per region, including an empty string for failed recognition.

    {"id":"S001-p01-r01","prediction":"ನಗರ ಸರ್ವೆ ನಂ. 325/2"}

Freeze the test document IDs, images and labels at a tagged Git commit before the baseline run. Avoid overlap in source texts, writers, related images and documents. The validator catches repeated IDs, exact decoded image duplicates across splits and invalid boxes. Check near duplicates separately. Use identical image regions, preprocessing, prompts and decoding for both models. Record model revision, code commit and dependency versions. Use val for checkpoint selection. Score the sealed test again only after selecting the checkpoint.

Metrics use NFC Unicode normalization and collapse whitespace. CER uses Unicode code points, grapheme error uses extended grapheme clusters and WER uses whitespace tokens. Error rates are summed edit distances divided by total reference units and can exceed 100%. Exact match is the percent of regions matching after normalization. Numeric exact match compares ordered number strings in regions containing reference digits. Inspect holder_name and survey_number exact match separately. Report synthetic and historical scores separately. A synthetic score alone cannot measure real historical performance.

Model reference: https://huggingface.co/bodhan-ai/indic-ocr

## Batch 001 · 2026-12-16

Two fictional synthetic pages, a purchase and a partition. No original property scans. 2 pages, 6 paragraphs, 24 lines, 20 selected word regions. The 52 views represent only two documents. Do not combine nested views into one benchmark score. Use paragraph regions for the primary recognition score, with separate diagnostic scores for other levels.

Each row stores parent_id, candidate_text (unverified), review_notes and prompt_text. The text target stays blank until verification. Five rows in S0002 are unresolved, including parent regions, due to date, survey and area digits. The remaining rows are drafts. No independent human review has taken place. Do not use pending rows to train or evaluate.

    python evaluate.py
    python export_regions.py local/regions-001
    python review.py 2026-12-16 local-review.html

The exporter creates lossless PNG views and regions.jsonl in a new directory. The offline review page exports draft edits only. Reconcile related regions before promotion. Never treat a prompt as proof of the visible transcription.

## Batch 002 · 2026-12-16

[Ten fictional property forms](data/2026-12-16-b02) with simulated handwriting. The 122 views include 10 pages, 10 paragraphs, 62 lines and 40 selected words. All are pending independent transcription review. Generate an offline editor with `python review.py 2026-12-16-b02 Review-002.html`.

## Batch 003 · 2026-12-17

[S0013](data/2026-12-17) includes three handwriting variants of one two-entry register continuation with 102 pending line annotations. Run `python review.py 2026-12-17 Review-003.html` to inspect the images and readings together.

## Batch 004 · 2026-12-17

[Ten property register continuations](data/2026-12-17-b04) contain 20 fictional transactions and 338 pending line annotations. The 70 repeated footer lines are marked separately. Review the 29 unresolved readings before assigning any targets.

## Batch 005 · 2026-12-17

[Ten layout variants](data/2026-12-17-b05) include typeset Kannada and a separate printed.json alongside 126 pending handwriting annotations.

## Batch 006 · 2026-12-17

[Three compact handwriting samples](data/2026-12-17-b06) cover family details, site possession and property tax. They include 55 pending line annotations.

## Batch 007 · 2026-12-18

[Survey sketch, khata transfer application and family tree](data/2026-12-18-b07) include 43 pending handwriting regions and separate typeset Kannada labels.

## Batch 008 · 2026-12-18

[Ten property layouts](data/2026-12-18-b08) add 80 pending handwriting regions with typeset Kannada recorded separately. Five readings require particular attention.

## Batch 009 · 2026-12-18

[Ten synthetic transaction documents](data/2026-12-18-b09) include 129 pending handwriting regions. Eleven readings need particular attention.

## Batch 010 · 2026-12-18

[Ten vocabulary-focused property forms](data/2026-12-18-b10) contain 130 pending handwriting lines. The [word index](data/2026-12-18-b10/vocabulary.tsv) links 234 distinct Kannada word forms to line IDs.

## Batch 011 · 2026-12-18

[Ten synthetic case layouts](data/2026-12-18-b11) add 130 pending handwriting lines. The [vocabulary index](data/2026-12-18-b11/vocabulary.tsv) links 219 new Kannada candidate word forms to their source lines.
