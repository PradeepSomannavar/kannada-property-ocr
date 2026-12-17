# S0014–S0023 · Property register continuations

Ten fictional two-entry pages use the same five-column Belagavi continuation layout as S0013-v2. The original scan served as a visual reference. These are synthetic renderings, with variations in spacing, stroke weight, slant and ink. Some hands look similar. The printed form and handwritten footer repeat and some printed glyphs vary.

| Page | First entry | Second entry |
| --- | --- | --- |
| S0014 | Purchase | Mortgage |
| S0015 | Gift | Sale |
| S0016 | Mortgage | Discharge |
| S0017 | Partition | Gift |
| S0018 | Purchase | Inheritance |
| S0019 | Release of share | Sale |
| S0020 | Purchase | Lease |
| S0021 | Inheritance | Gift |
| S0022 | Mortgage | Discharge |
| S0023 | Purchase | Partial sale |

## Review scope

Each JSONL row describes one handwritten line in original pixel coordinates. Read by group, field and line_number. The first and second entries contain 268 lines in total, including 90 transaction narrative lines. Dates in the left column have separate day, month and year lines. The 70 repeated footer rows have repeated_footer set to true. Exclude these from benchmark scores. The stamp, ticks, cancellation strokes and printed labels are outside the transcription scope.

The assistant visually compared the lines to the prompts and inspected crops. Candidate readings may still be wrong. There are 309 drafts and 29 unresolved rows. The latter include crowded names, vowel marks, overlaps and punctuation. A rectangular line box may include part of a neighboring line. Review candidate_text against the image before looking at prompt_text. No row is human verified. All targets are blank and all splits pending. Keep this template family with S0013 when splitting. The style IDs denote shared S0013 reference regions, not transaction classifications or individual human writers.

From the repository root run `python review.py 2026-12-17-b04 Review-004.html` for a local editor. Select unresolved to see the flagged readings.
