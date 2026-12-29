> Historical source analysis, retained without silently updating its numbers. Some passages use stale first-pass counts or a broader citation scope. The current reproduction and discrepancies.md distinguish those scopes.

# Institutional crypto AI visibility benchmark — final analysis

## Executive finding

**Fireblocks is the strongest tested company overall.** Across its confirmed eligible surface, it was mentioned in 72 of 90 complete engine-query observations (80.0%), recommended in 70 (77.8%), ranked first in 23 (25.6%) and visibly associated with a citation in 32 (35.6%). It also had the widest cross-engine visibility: both engines mentioned it on 34 of 50 matched query IDs (68.0%).

Copper was the strongest challenger on eligible recommendation rate (26/38, 68.4%) and commercial coverage (18/24, 75.0%). Anchorage Digital had broader category reach but lower recommendation density (33/70, 47.1%). The benchmark does not create a composite score; each rate and denominator is preserved in `company_visibility_summary.csv`.

## 1. Strongest companies overall

| Company | Eligible recommendation rate | First-choice rate | Citation rate | Cross-engine visibility |
|---|---:|---:|---:|---:|
| Fireblocks | 70/90 (77.8%) | 23/90 (25.6%) | 32/90 (35.6%) | 34/50 (68.0%) |
| Copper | 26/38 (68.4%) | 1/38 (2.6%) | 10/38 (26.3%) | 14/50 (28.0%) |
| Anchorage Digital | 33/70 (47.1%) | 3/70 (4.3%) | 12/70 (17.1%) | 13/50 (26.0%) |
| Chainalysis | 11/24 (45.8%) | 8/24 (33.3%) | 5/24 (20.8%) | 6/50 (12.0%) |
| Alchemy | 9/24 (37.5%) | 4/24 (16.7%) | 6/24 (25.0%) | 5/50 (10.0%) |
| QuickNode | 9/24 (37.5%) | 1/24 (4.2%) | 6/24 (25.0%) | 5/50 (10.0%) |
| Circle | 25/70 (35.7%) | 4/70 (5.7%) | 9/70 (12.9%) | 10/50 (20.0%) |
| Ondo | 4/34 (11.8%) | 2/34 (5.9%) | 1/34 (2.9%) | 1/50 (2.0%) |

The broader surfaced field was led by Fireblocks (67 first-pass recommendations), BitGo (38), Anchorage Digital (36), Copper (28), Bridge (26), Coinbase (25), Circle (24) and BVNK (22). Eligible-query rates are intentionally not calculated for surfaced competitors whose product eligibility was not independently mapped.

## 2. Strongest company by category

Counts below are first-pass recommendation observations across both engines. A normal category has up to ten observations; Gemini failures reduce some denominators.

| Category | Strongest tested company | Recommendation observations |
|---|---|---:|
| Custody | Anchorage Digital | 10 |
| Stablecoin infrastructure | Circle | 8 |
| Tokenization and real-world assets | Fireblocks | 5 |
| Crypto payments | Fireblocks | 9 |
| Compliance, AML and blockchain intelligence | Chainalysis | 10 |
| Institutional trading and settlement | Fireblocks | 9 |
| Blockchain infrastructure and APIs | Alchemy and QuickNode | 9 each |
| Wallet infrastructure | Fireblocks | 10 |
| Security | Fireblocks | 9 |
| Commercial comparison and buyer intent | Fireblocks | 10 |

## 3. Strongest cross-engine performers

Fireblocks was the only tested company visible in both engines on a majority of matched queries: 34/50 (68.0%). Copper followed at 14/50 (28.0%), Anchorage Digital at 13/50 (26.0%), Circle at 10/50 (20.0%), Chainalysis at 6/50 (12.0%), Alchemy and QuickNode at 5/50 each (10.0%), and Ondo at 1/50 (2.0%).

This metric is deliberately strict: appearing in only one engine does not count. All 50 query IDs now have complete answers from both engines.

## 4. Largest ChatGPT/Gemini disagreements

Anchorage Digital had the most query-level recommendation disagreements (11 matched query IDs), followed by Chainalysis (8), Circle (7), Alchemy and Fireblocks (6 each), Copper and QuickNode (3 each), and Ondo (2).

The largest rate differences were:

- Circle: 42.9% eligible recommendation rate in ChatGPT versus 28.6% in Gemini, a 14.3-point ChatGPT advantage.
- Anchorage Digital: 42.9% in ChatGPT versus 51.4% in Gemini, an 8.6-point Gemini advantage.
- Alchemy and QuickNode: 41.7% in ChatGPT versus 33.3% in Gemini, an 8.3-point ChatGPT advantage.

## 5. High mentions but weak citation coverage

Fireblocks combined high visibility with the strongest tested citation rate, yet the gap was still large: 80.0% mention rate versus 35.6% citation rate. Copper showed 73.7% mentions versus 26.3% citations. Anchorage Digital showed 48.6% versus 17.1%, and Circle 35.7% versus 12.9%.

These gaps mean that many recommendations were not accompanied by a visibly company-associated source. They do not prove that the recommendation was unsupported internally, only that support was not visible and attributable under the benchmark rule.

## 6. High product surface area but low AI surface area

Fireblocks had eight confirmed product categories and recommendations in all eight. Circle and Anchorage Digital each had six confirmed categories and broad recommendation presence.

Ondo is the clearest surface-area gap: three confirmed categories—tokenization, trading/settlement and blockchain/API infrastructure—but recommendations appeared in only one primary category, with an 11.8% eligible recommendation rate overall. This is an opportunity for further investigation, not evidence that missing content caused the result.

## 7. Strongest commercial-query performers

Fireblocks led eligible commercial queries with 45 recommendations in 52 complete observations (86.5%). Copper followed at 18/24 (75.0%), Anchorage Digital at 20/40 (50.0%), Circle at 18/42 (42.9%), Chainalysis at 5/14 (35.7%), Alchemy and QuickNode at 5/16 each (31.3%), and Ondo at 3/20 (15.0%).

The 105 company-engine-query gaps are listed in `commercial_query_gaps.csv`, with competitors shown and a non-causal content opportunity hypothesis.

## 8. Most common citation domains and page types

Across all 630 captured source records, the most frequent visible domains were fireblocks.com (42), openfort.io (27), alchemy.com (16), eco.com (15), cobo.com (13), bitgo.com (12), crossmint.com (11), goodfirms.co (11), agioratings.io (11) and copper.co (9).

For the 256 citations where Gemini exposed an exact URL, the leading domains were openfort.io (27), agioratings.io (11), alchemy.com (11), cobo.com (11), crossmint.com (10), goodfirms.co (10), eco.com (9), chain.link (7), g2.com (7) and onchainden.com (7).

Exact-URL page types were led by learning/educational pages (104; 40.6%), other (61; 23.8%), comparison pages (34; 13.3%), regulatory/compliance pages (17; 6.6%), pricing pages (14; 5.5%) and product pages (12; 4.7%). ChatGPT source rows are kept separately where the destination URL was not exposed; this is why `Other` is more common in the full set.

## 9. Ten notable anomalies

1. Fireblocks led overall despite not always ranking first; its advantage came from appearing across almost every eligible category.
2. Copper achieved a 68.4% eligible recommendation rate but only a 2.6% first-choice rate.
3. Chainalysis had only two confirmed eligible categories, yet an unusually high 33.3% first-choice rate because it dominated compliance queries.
4. Circle led stablecoin recommendations but performed more strongly in ChatGPT than Gemini overall.
5. Anchorage Digital led custody recommendations and was the only major tested company with a clear Gemini advantage.
6. Alchemy and QuickNode tied exactly on blockchain/API recommendations, but Alchemy was first choice more often.
7. Ondo had confirmed tokenization breadth but only four eligible recommendations across both engines.
8. Fireblocks.com was the most frequent domain in the full captured source set, while openfort.io led the exact-URL Gemini set.
9. Citation association changed more often than recommendation status in the repeated ChatGPT subset (10.0% versus 5.0%).
10. Six initially missing Gemini primary responses were recoverable later without changing the frozen queries, while two repeated Gemini observations remained unavailable.

## 10. Hypotheses for the next research phase

1. Test whether broad, clearly segmented product architecture explains Fireblocks' category coverage.
2. Compare Copper's strong shortlist presence with its weak first-choice rate to identify missing proof points or positioning.
3. Examine why Gemini favors Anchorage Digital more than ChatGPT, especially in settlement and adjacent institutional queries.
4. Audit Circle's owned comparison, pricing and compliance-support content against the commercial gaps where Gemini omitted it.
5. Compare Ondo's product pages with the educational and comparison page types most often cited by Gemini.
6. Separate brand authority from source availability by rerunning with browsing explicitly fixed on or off, where the product permits.
7. Manually inspect a stratified sample of exact citation pages to score claim-level direct support.
8. Map product eligibility for the most surfaced competitors—BitGo, Coinbase, Bridge, BVNK and Zero Hash—to permit fair eligible-rate comparisons.
9. Repeat the full benchmark on a later date to distinguish persistent visibility from daily model variance.
10. Test localized and jurisdiction-specific buyer queries separately rather than mixing them into this frozen benchmark.

## Bottom line

Fireblocks has the clearest combination of breadth, recommendation frequency, first-choice presence, citation visibility and cross-engine consistency. Copper is a strong shortlist competitor, Anchorage Digital is strongest in custody and relatively stronger in Gemini, Chainalysis owns the compliance niche, and Alchemy/QuickNode lead blockchain infrastructure. Ondo shows the largest gap between confirmed product surface and observed AI recommendation surface.
