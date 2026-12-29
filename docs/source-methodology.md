> Historical source document. Privacy redaction is documented in provenance.json. Some source prose mixes primary and repeat citation scopes; see discrepancies.md before reusing numerical statements.

# Institutional crypto AI visibility benchmark — methodology

## Scope and test date

The benchmark tested 50 frozen queries in ChatGPT and Gemini on 8 October 2026. The main collection ran from 09:33:22 to 10:46:15 UTC, and six initially unavailable Gemini observations were successfully completed in a recovery pass beginning at 14:41:50 UTC. It used a single authenticated Chrome profile with the VPN off. The private account identity and local profile label are omitted in this public copy. The previous pilot was not used.

ChatGPT ran in standard Chat mode with response mode **Medium**. The interface did not expose a model/version label, so the dataset records `not shown` rather than guessing. Gemini ran in standard chat with the visible model label **Flash**. Temporary chat was off in both engines. Visible search/citation status was recorded per observation.

## Query construction and freeze

The fixed set contains 50 queries: five in each of ten categories. It includes informational, recommendation, comparison, alternatives, pricing and buyer-intent language. Most queries are category- or problem-based.

Stable IDs Q001–Q050 were assigned and [queries.csv](queries.csv) was saved before collection began. The order, wording, categories and intent labels were not changed after the first submission. No exploratory queries were added to the primary dataset.

## Testing procedure

1. Each query started in a clean new chat.
2. The exact same wording was submitted to both engines.
3. The response was allowed to finish before capture.
4. The full visible response, timestamps, conversation URL, model/mode and citation UI were preserved.
5. A failed Gemini observation was preserved as a failure, then the exact query was retried without rewriting it.
6. Primary metrics use the first complete observation for each engine-query pair. Failed attempts remain in `raw_responses.csv` but are excluded from rate denominators.

Both engines now have a complete primary observation for all 50 queries. ChatGPT completed all 50 in the main pass. Gemini initially completed 44; Q008, Q010, Q011, Q018, Q025 and Q042 were then rerun with the same wording and settings and completed successfully. Earlier failed attempts remain in `raw_responses.csv` as failures and are not used as primary metric observations.

## Repeat testing

After complete first-pass collection, a balanced ten-query subset was repeated: Q001, Q006, Q015, Q019, Q023, Q029, Q034, Q040, Q043 and Q047. This covers all ten categories and recommendation, alternatives, comparison, pricing, buyer-intent and informational intents.

ChatGPT returned a second complete answer for all ten. Gemini returned a second complete answer for eight; repeated observations for Q034 and Q047 remained unavailable. Across the eight tested companies, recommendation status changed in 5.0% of ChatGPT company-query pairs and 4.7% of Gemini pairs. First choice changed in 2.5% and 6.3%, respectively. Visible citation association changed in 10.0% and 6.3%, respectively.

## Definitions

- **Mention:** the company appears anywhere in the response.
- **Recommendation:** the response presents it as a provider, option, candidate, comparison choice or suitable answer.
- **First choice:** the first identifiable recommended company.
- **Citation:** a visible source card, source marker or linked source is present.
- **Owned citation:** the visible source domain belongs to that company.
- **Third-party citation:** the source is external to the company.
- **Direct support:** the visible source can be associated with the company claim. An unclear or generic source is not counted as direct support.

Mentions were found with a fixed company/alias dictionary. Recommendation classification uses the frozen intent label plus explicit provider/option/recommendation language around the company. Rank is the order of first appearance among identifiable candidates, not an inferred quality score. Every tested company has an explicit zero row for every complete observation; additional companies appear when naturally surfaced.

## Citation association and classification

A source is associated with a company only when its visible label, title, URL slug or owned domain identifies that company. Generic sources are preserved but are not assigned to a company. This avoids counting every item in a sources panel as support for every recommendation.

Gemini exposed 256 exact citation URLs in the main pass. The six recovery responses exposed visible source labels but not their destination URLs, so their status is recorded as `web source labels visible; exact URLs not exposed` rather than inventing links. ChatGPT exposed source titles, markers and favicon domains, but did not reliably expose destination URLs in the captured interface. Those rows retain a blank URL with `destination_not_exposed_in_captured_UI`; they are never replaced with guessed links. Direct support is therefore marked `not_verifiable_exact_url` where the title/marker identifies a company but the page could not be inspected, and generic sources are `not_associated`.

Page type is classified from the URL and visible source title using reproducible rules: homepage, product, learning/educational, documentation, comparison, pricing, case study, research, glossary, regulatory/compliance, partner, third-party media/research or other. `Other` is common for ChatGPT because the exact URL path was unavailable.

## Eligibility rule

Eligible queries are based on confirmed product-category presence, using official company sources recorded in `company_category_matrix.csv`. A company is eligible when it clearly sells a product relevant to the query category. A use case mentioned only as something the company monitors, partners with or supports is not automatically a product presence.

Commercial queries are mapped to their actual need: Q047 and Q048 to custody, Q049 to stablecoin infrastructure, and Q046/Q050 to any confirmed institutional infrastructure product. Eligibility is mapped only for the eight tested companies. Naturally surfaced competitors retain all-query metrics, but eligible-query rates are blank rather than invented.

## Scoring formulas

Primary rates are observation-weighted over the first complete response per engine-query pair:

- Mention rate = eligible observations with a mention / eligible complete observations.
- Recommendation rate = eligible observations with a recommendation / eligible complete observations.
- First-choice rate = eligible observations where the company ranks first / eligible complete observations.
- Citation rate = eligible observations with a visibly company-associated citation / eligible complete observations.
- Owned-citation rate = eligible observations with a company-domain citation / eligible complete observations.
- Cross-engine visibility = matched query IDs where both engines mention the company / query IDs with complete responses from both engines.
- Category coverage = eligible tested categories with at least one recommendation.
- Commercial coverage = recommendations / eligible complete commercial observations.
- Recommendation consistency = repeated company-query pairs whose recommendation status is unchanged / matched complete repeated pairs.
- Rank consistency = repeated recommended pairs staying in the same rank band (1, 2–3, 4+) / repeated pairs where the company is recommended in both.

No composite score was created.

## Quality control

The CSVs use UTF-8 with a BOM for spreadsheet compatibility and preserve complete multiline responses with standard CSV quoting. Validation checks confirm 50 frozen query IDs, 152 raw observation rows, 1,544 company-level rows, 630 citation rows, 72 company-category rows and 105 commercial-gap rows. Query IDs in all result files are members of Q001–Q050.

## Constraints and limitations

- AI answers are stochastic; the repeat set measures only a balanced subset.
- Gemini required a later recovery pass for six queries. The original failures remain preserved, while the successful reruns supply the complete primary coverage.
- Exact source URLs were not exposed for the six Gemini recovery responses; visible source labels remain in the unshortened raw text.
- ChatGPT did not show a model/version label, and its exact citation destinations were not consistently exposed.
- Recommendation and rank extraction is a documented deterministic classification, not a human preference judgment.
- Product presence was checked from current official pages, but product packaging can change.
- The benchmark measures these accounts, settings, prompts and dates. It does not prove that content publication causes later visibility changes.
