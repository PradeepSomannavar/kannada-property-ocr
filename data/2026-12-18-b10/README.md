# Batch 010

Ten fictional OCR samples with thirteen handwritten lines per document and separately typeset labels. Layouts adapt the structure of case papers. No original case pages are included.

| ID | Layout | Unresolved lines |
| --- | --- | --- |
| S0060 | auction allotment | 02, 07 |
| S0061 | deposit memorandum | 12 |
| S0062 | limited power of attorney | 07, 09 |
| S0063 | partnership schedule | 07 |
| S0064 | boundary settlement | 06, 12 |
| S0065 | flat handover | 06 |
| S0066 | conversion order | 09, 13 |
| S0067 | acquisition compensation | 01 |
| S0068 | agricultural tenancy | 05 |
| S0069 | assessment revision | 01, 07 |

Line references use the last two digits of the annotation ID. The 130 entries were compared visually against their rendered regions. There are 115 draft readings and 15 unresolved readings. All remain pending independent review. Use only verified text for training and evaluation.

The annotations.jsonl file uses full-page PNG coordinates in pixels [x, y, width, height]. Printed strings are in printed.json.

## Vocabulary coverage

At initial review, vocabulary.tsv links 234 distinct candidate word forms to their line IDs. Of these, 205 are on draft lines and 29 are on unresolved lines. No exact repeats occurred within the batch or against the 545 distinct forms in the previous 1,047 annotations at commit 4ae9c17.

The comparison uses Unicode NFC, taking contiguous runs from U+0C80 through U+0CE5 in the first nonempty text, candidate_text or prompt_text field. Names, compounds and inflected forms count separately. Printed labels, numbers and punctuation are excluded. Recheck after corrections. This intentionally varied batch does not represent natural word frequencies.
