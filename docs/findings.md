# Reproduced research findings

These are historical descriptive results from the 8 October 2026 primary sample. The script recalculates aggregates from preserved classification records and confirmed product mappings. It does not independently relabel all saved response prose, replay either interface or verify every cited claim.

## Primary sample

50 questions across ten categories, 100 completed primary answers (50 per engine), with 18 completed repeats and 34 failures preserved separately. Of 535 primary source records, 228 Gemini records exposed exact destination URLs from 32 answers, spanning 83 base pages. ChatGPT contributed 307 source-label/marker rows with no recoverable exact URLs.

## Eligibility-adjusted comparison

| Company | Recommended / eligible answers | First-choice answers |
| --- | ---: | ---: |
| Fireblocks | 70/90 (77.8%) | 23 |
| Copper | 26/38 (68.4%) | 1 |
| Anchorage Digital | 33/70 (47.1%) | 3 |
| Chainalysis | 11/24 (45.8%) | 8 |
| Alchemy | 9/24 (37.5%) | 4 |
| QuickNode | 9/24 (37.5%) | 1 |
| Circle | 25/70 (35.7%) | 4 |
| Ondo | 4/34 (11.8%) | 2 |

Different denominators reflect confirmed product relevance, not a common head-to-head questionnaire. All 408 comparable original summary cells agree at their stated rounding precision.

## Sensitivity and question intent

Removing Q005, Q029 and Q045 from both engines changes Fireblocks from 70/90 eligible recommendation answers (77.8%) to 64/84 (76.2%), with first-choice answers changing from 23 to 17. Commercial all-answer comparison is 45/56 (80.4%) versus discovery 25/44 (56.8%); unbranded commercial is 39/50 (78.0%). These do not establish a causal effect of query intent.

Matched unbranded custody (Q001-Q004) gives Anchorage Digital 8/8, Fireblocks 7/8, BitGo 7/8 and Copper 6/8 recommendation answers. Anchorage is first in three of those answers and Fireblocks in none.

## Category leaders

| Category | Company | Recommendation answers |
| --- | --- | ---: |
| Blockchain infrastructure and APIs | Alchemy | 9/10 |
| Blockchain infrastructure and APIs | QuickNode | 9/10 |
| Commercial comparison and buyer intent | Fireblocks | 10/10 |
| Compliance, AML and blockchain intelligence | Chainalysis | 10/10 |
| Compliance, AML and blockchain intelligence | Elliptic | 10/10 |
| Crypto payments | BVNK | 10/10 |
| Custody | Anchorage Digital | 10/10 |
| Institutional trading and settlement | Fireblocks | 9/10 |
| Security | Fireblocks | 9/10 |
| Stablecoin infrastructure | Bridge | 9/10 |
| Tokenization and real-world assets | Securitize | 7/10 |
| Wallet infrastructure | Fireblocks | 10/10 |

## Engine first choices

Fireblocks is first in 16 ChatGPT and seven Gemini answers. Ledger Enterprise is first in one ChatGPT and seven Gemini answers. Bridge is first in six answers per engine. First choice is identifiable in 49/50 ChatGPT answers and 48/50 Gemini answers; missing first choices are not fabricated.

## Visible exact-URL citation evidence

| Domain | Citation occurrences | Distinct base pages |
| --- | ---: | ---: |
| openfort.io | 18 | 3 |
| agioratings.io | 11 | 1 |
| alchemy.com | 11 | 5 |
| cobo.com | 9 | 3 |
| eco.com | 9 | 2 |
| fireblocks.com | 2 | 1 |

26 exact-URL records have an owned-provider association, spanning ten base pages. The other 202 are not all verified independent third-party citations. Fireblocks has two own-domain citation records pointing to one page. One Openfort alternatives page accounts for 14 entries within one answer; that is not 14 independent sites.

| Occurrence page type | Citation occurrences |
| --- | ---: |
| Learning center or educational article | 91/228 |
| Other | 53/228 |
| Comparison page | 32/228 |
| Regulatory or compliance page | 17/228 |
| Product page | 12/228 |
| Pricing page | 10/228 |
| Documentation | 5/228 |
| Research report | 5/228 |
| Homepage | 3/228 |

Occurrence-level educational and comparison counts are 91 and 32. Disjoint first-occurrence page classification yields 34 educational and six comparison pages. Seventeen pages have competing occurrence labels, so within-label distinct URL counts overlap and differ. See discrepancies.md.

## Repeat stability

Among eight focal companies, ChatGPT has 80 matched company-query pairs (ten queries), with four recommendation changes, two first-choice changes and eight citation-association changes. Gemini has 64 pairs (eight queries), with three, four and four changes respectively. These selected small repeats do not establish full-benchmark stability.

## Audit evidence boundary

The first and latest Fireblocks recovered category sums reproduce 129 and 121 respectively. Those arithmetic sums do not independently validate the claimed 129/140 or 121/57 complete page/link corpora. Available page/link samples and later observation dates are clearly identified. No missing rows were reconstructed.

Original research: https://web3talez.com/research/which-institutional-crypto-companies

All numerical source fields and calculation rules are in data_dictionary.md and methodology.md. Run scripts/reproduce_findings.py for the complete table views.
