# Methodology

## Collection and units

The frozen question list contains 50 questions, five per category across ten institutional crypto categories. It was submitted through the ChatGPT and Gemini consumer interfaces on 8 October 2026, using a single authenticated account/profile context, VPN off, temporary chat off and a new conversation per query. ChatGPT used Chat mode with Medium response mode; its exact model/version was not shown. Gemini displayed Flash. Do not substitute a guessed backend model ID.

There are 152 raw attempts: 118 completed and 34 failed or incomplete. Sort completed attempts by their recorded end timestamp and select the first for each `(query_id, engine)`. This yields 100 primary answers, 50 per engine. Gemini Q008, Q010, Q011, Q018, Q025 and Q042 required successful recovery attempts later that day. Failed attempts remain in the raw data and are never treated as zero recommendations. The earliest additional complete observation per engine/query supplies the separate repeat set: ten ChatGPT and eight Gemini answers.

## Recommendations and eligible questions

The source classified mentions with a fixed company/alias dictionary, and recommendations using the frozen query intent plus provider/option language. First choice means the first identifiable recommended candidate in the saved answer, not a provider-quality judgment. The original extraction implementation and complete alias dictionary were not supplied, so reproduction recalculates aggregates from the supplied labels; it does not independently relabel all raw prose. Eight focal companies have explicit rows for every complete answer. Naturally surfaced companies need not have explicit zero rows.

Product eligibility comes from `company_category_matrix.csv`: only `product_presence=confirmed` qualifies. The matrix has nine product categories; the tenth query category is a commercial comparison group. Within that group Q047/Q048 map to custody, Q049 to stablecoin infrastructure, and Q046/Q050 to any confirmed institutional product. All primary engine/query pairs are complete. Eligibility-adjusted rates divide an eligible count by that company's eligible answer count; they are not a common-denominator competition. Commercial intent means buyer_intent, pricing, comparison or alternatives (28 prompts / 56 answers). Discovery means informational or general recommendation (22 prompts / 44 answers). All-answer intent comparisons and eligibility-adjusted commercial comparisons are different measures.

The three Fireblocks-branded prompts are Q005, Q029 and Q045. Sensitivity analysis removes both engine answers for each. Matched unbranded custody uses Q001-Q004 in both engines (eight answers). Category leader comparisons include all naturally surfaced companies and use ten primary answers per category, rather than restricting the field to the eight eligibility-assessed companies.

## Citations and page types

All-attempt citation records number 630. Joining to the selected primary attempt keys yields 535 primary source records: 307 ChatGPT label/marker records with no exact destination and 228 Gemini exact-URL records from 32 answers. The latter contain 83 distinct base URLs after removing fragments with `urllib.parse.urldefrag`. Do not guess the URLs absent from ChatGPT or the other Gemini captures.

Ownership and support are source annotations, not completed claim verification. The source's 26 `ownership=owned` primary exact-URL records span ten distinct base pages. The other 202 are a mixture of other providers' pages, unknown associations and third-party sources. They cannot all be labeled independent third-party endorsements. A citation occurrence is not an independent page or an answer-level recommendation.

Occurrence-level page-type labels are retained as supplied. Seventeen base URLs carry more than one page-type label across their occurrences. To reproduce the published disjoint unique-page counts, keep each URL's first occurrence in source order and use its page-type label: 34 educational pages and six comparison pages. Counting distinct URLs separately within every occurrence label instead yields 35 and seven, with overlapping membership. Both views are provided, with clearly different fields. First-occurrence classification is a reproducibility convention, not a newly verified content label.

## Supporting website reviews and source versions

The manuscript describes targeted official/third-party page review, not a comprehensive crawl. Separate recovered Fireblocks reports dated 21 October 2026 claim 129 pages/140 links (first version) and 121 pages/57 links (latest version). Available first-version samples contain 12 page rows and 12 link rows; latest page sample contains six rows and no full link table. Category totals and report claims are preserved separately. The raw llms.txt and sitemap-index snapshots are common to both recoveries, but they do not reconstruct the missing complete audit tables. Website evidence collected later cannot prove what either engine retrieved on 8 October.

See source-methodology.md for the original privacy-redacted methodology, source-final-analysis.md for the historical source narrative, discrepancies.md for scope differences, and provenance.json for source hashes and public transformations. No AI queries or market/provider observations were rerun to fill historical gaps.
