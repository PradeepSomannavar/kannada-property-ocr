# Batch 011

Each fictional OCR sample contains thirteen synthetic handwriting regions. All 130 were visually reviewed against the rendered pages. There are 116 draft readings and 14 unresolved lines. Keep all entries pending until independently transcribed and verified. These forms have no official status.

| ID | Case | Unresolved line suffixes |
| --- | --- | --- |
| S0070 | exchange deed | 04, 12 |
| S0071 | redemption account | 05, 12 |
| S0072 | will schedule | 02, 06 |
| S0073 | civic reservation | 02 |
| S0074 | suit disposal | 08 |
| S0075 | family repair fund | 03, 10 |
| S0076 | fire damage claim | 05 |
| S0077 | irrigation easement | 04 |
| S0078 | resurvey variance | 04 |
| S0079 | society nomination | 08 |

Each annotation in annotations.jsonl references a full-page PNG with pixel coordinates [x, y, width, height]. Typeset labels appear separately in printed.json.

## Vocabulary

The 219 entries in vocabulary.tsv include 193 forms on draft lines and 26 on unresolved lines. Each appears once across the candidate transcriptions and none matched the 779 distinct forms in the previous 1,177 annotations at 2f6d912. The comparison uses the first available text, candidate_text or prompt_text normalized to NFC and extracts runs from U+0C80 through U+0CE5. Names, compounds and inflections count separately. Numbers, printed labels and punctuation are excluded.

This batch prioritizes vocabulary diversity. Its frequencies do not represent real property records. Recompute coverage after human review.
