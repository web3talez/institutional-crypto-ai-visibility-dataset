# Data dictionary

CSV source values are strings, including literal True/False, blank cells and JSON-encoded settings descriptions. Derived JSON views retain Boolean/numeric types; CSVs use their ordinary textual representations. Missing values remain blank, not invented zeros. Fractions and percentages are identified below. Every file has a matching JSON array. Row order is preserved.

## Keys and safe joins

- Queries: `query_id`. Raw attempt: `(query_id, engine, run_number)`. Company label: attempt key plus `company`. Citation: attempt key plus `citation_index`. Original summaries: `(company, engine)`. Product matrix: `(company, category)`. Commercial gaps: `(company, query_id, engine)`.
- Join company/citation records to the selected primary attempt keys before aggregation. Aggregate the company and citation child tables independently before joining; a many-to-many citation × company merge inflates counts.
- Recovered samples have source row-order grain unless a URL/link pair is explicitly unique. First/latest recovery versions stay separate. The manuscript link inventory has `link_id`. Derived metric grains follow their explicit company/engine, scope, category/company, domain, page-type or base-URL fields.
- The original summary `category_coverage` may include the commercial query group. Use the specifically named derived product-breadth fields when that is the question.

## data/processed/branded_prompt_sensitivity.csv

2 rows; 6 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `scope` | Explicit selection (all_eligible, unbranded_eligible, commercial, discovery or commercial_unbranded). | 0 |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `eligible_answers` | Eligible primary answers in the sensitivity selection. | 0 |
| `recommendations` | Source-classified recommendation answers in this explicitly named scope. | 0 |
| `first_choices` | First-choice answers in the explicitly named scope. | 0 |
| `recommendation_rate` | recommendation_numerator / eligible_observations, or the explicit denominator named in a scoped derived table; fraction. | 0 |

## data/processed/category_recommendations.csv

222 rows; 5 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `recommendation_answers` | Number of primary answers recommending the company within the named category. | 0 |
| `answer_denominator` | Explicit number of primary answers in this comparison; not a count of label rows. | 0 |
| `is_category_leader` | True when this company ties for maximum recommendation answers in the category. | 0 |

## data/processed/fireblocks_intent_comparison.csv

3 rows; 6 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `scope` | Explicit selection (all_eligible, unbranded_eligible, commercial, discovery or commercial_unbranded). | 0 |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `answer_denominator` | Explicit number of primary answers in this comparison; not a count of label rows. | 0 |
| `recommendations` | Source-classified recommendation answers in this explicitly named scope. | 0 |
| `first_choices` | First-choice answers in the explicitly named scope. | 0 |
| `recommendation_rate` | recommendation_numerator / eligible_observations, or the explicit denominator named in a scoped derived table; fraction. | 0 |

## data/processed/first_choices_by_engine.csv

41 rows; 4 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `first_choice_answers` | Primary answers assigning this company first choice in the named engine. | 0 |
| `all_answer_denominator` | All primary answers in the named engine (50). | 0 |

## data/processed/gemini_citation_domains.csv

68 rows; 4 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `domain` | Recorded source domain; not necessarily the recommended company owner. | 0 |
| `citation_occurrences` | Recorded citation rows, including repeated links/highlights. | 0 |
| `distinct_base_urls` | Distinct exact URLs after removing fragments within the stated scope. | 0 |
| `distinct_answers` | Distinct engine/query/attempt answer keys contributing to the result. | 0 |

## data/processed/gemini_citation_page_types.csv

9 rows; 5 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `page_type` | Source title/URL-based occurrence classification; conflicting classifications are preserved. | 0 |
| `citation_occurrences` | Recorded citation rows, including repeated links/highlights. | 0 |
| `citation_denominator` | Total exact-URL primary Gemini citation occurrences (228). | 0 |
| `distinct_base_urls_with_this_occurrence_label` | Distinct URLs within one occurrence label; membership can overlap other labels. | 0 |
| `share` | Occurrence fraction within the declared citation denominator. | 0 |

## data/processed/gemini_exact_citations.csv

228 rows; 14 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `run_number` | Source attempt sequence for an engine/query; not a primary/repeat flag. Join with engine and query_id. | 0 |
| `citation_index` | Citation occurrence index within the engine/query/attempt; repeated links remain separate occurrences. | 0 |
| `url` | Recorded exact destination where exposed. Blank URLs are deliberately not guessed. | 0 |
| `url_status` | Whether an exact destination was exposed in the captured interface. | 0 |
| `domain` | Recorded source domain; not necessarily the recommended company owner. | 0 |
| `source_label` | Visible source/title/domain label when captured; may be missing for exact links. | 228 |
| `associated_company` | Source-associated company; blank is unknown/unassociated rather than a zero-valued company. | 202 |
| `association_basis` | Source rule used to associate a citation with a company. | 0 |
| `ownership` | Recorded owned, third_party, unknown or unassociated_or_third_party annotation. The latter is not guaranteed independent third-party support. | 0 |
| `direct_support` | Citation-claim verification state. not_manually_verified is not a verified claim. | 0 |
| `page_type` | Source title/URL-based occurrence classification; conflicting classifications are preserved. | 0 |
| `visible_marker` | Visible citation marker where available. | 228 |

## data/processed/gemini_unique_page_types.csv

9 rows; 3 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `page_type` | Source title/URL-based occurrence classification; conflicting classifications are preserved. | 0 |
| `unique_pages_first_occurrence_label` | Disjoint unique-page count using first-occurrence classification. | 0 |
| `unique_page_denominator` | Distinct exact primary base URLs (83). | 0 |

## data/processed/gemini_unique_pages.csv

83 rows; 6 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `base_url` | Exact URL with its fragment removed; no missing destination is reconstructed. | 0 |
| `first_occurrence_page_type` | Page type on the first source-order occurrence for this base URL; reproducibility convention only. | 0 |
| `all_occurrence_page_types` | JSON-encoded sorted list of every recorded type for this URL. | 0 |
| `citation_occurrences` | Recorded citation rows, including repeated links/highlights. | 0 |
| `distinct_answers` | Distinct engine/query/attempt answer keys contributing to the result. | 0 |
| `classification_conflict` | True when the same base URL has multiple occurrence-level page-type labels. | 0 |

## data/processed/primary_citations.csv

535 rows; 14 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `run_number` | Source attempt sequence for an engine/query; not a primary/repeat flag. Join with engine and query_id. | 0 |
| `citation_index` | Citation occurrence index within the engine/query/attempt; repeated links remain separate occurrences. | 0 |
| `url` | Recorded exact destination where exposed. Blank URLs are deliberately not guessed. | 307 |
| `url_status` | Whether an exact destination was exposed in the captured interface. | 0 |
| `domain` | Recorded source domain; not necessarily the recommended company owner. | 116 |
| `source_label` | Visible source/title/domain label when captured; may be missing for exact links. | 228 |
| `associated_company` | Source-associated company; blank is unknown/unassociated rather than a zero-valued company. | 280 |
| `association_basis` | Source rule used to associate a citation with a company. | 0 |
| `ownership` | Recorded owned, third_party, unknown or unassociated_or_third_party annotation. The latter is not guaranteed independent third-party support. | 0 |
| `direct_support` | Citation-claim verification state. not_manually_verified is not a verified claim. | 0 |
| `page_type` | Source title/URL-based occurrence classification; conflicting classifications are preserved. | 0 |
| `visible_marker` | Visible citation marker where available. | 228 |

## data/processed/primary_recommendations.csv

1,307 rows; 23 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `query` | Exact frozen question wording, not a new or translated prompt. | 0 |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `intent_type` | Frozen query-intent label: recommendation, buyer_intent, informational, comparison, alternatives or pricing. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `model_version` | Visible model label; ChatGPT records not shown and Gemini records Flash. No backend identity is inferred. | 0 |
| `run_number` | Source attempt sequence for an engine/query; not a primary/repeat flag. Join with engine and query_id. | 0 |
| `timestamp_end` | Recorded collection end; earliest complete end timestamp selects the primary answer. | 0 |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `tested_company` | True for a focal eligibility-assessed company; False for a naturally surfaced company. | 0 |
| `mentioned` | Source Boolean classification: company appears in the answer. | 0 |
| `recommended` | Source Boolean classification: company is presented as an option/candidate/comparison choice. | 0 |
| `recommendation_rank` | Recorded candidate order; blank when no recommendation rank was assigned. | 619 |
| `rank_band` | Recorded candidate band (1, 2-3 or 4+) where assigned; not exchange quality. | 619 |
| `first_choice` | Source Boolean classification: first identifiable recommended candidate. | 0 |
| `supported_by_visible_citation` | Source Boolean company-associated visible citation signal; not completed source-by-claim verification. | 0 |
| `owned_citation` | Source Boolean association with a company-owned domain. | 0 |
| `third_party_citation` | Source Boolean external-to-company association, subject to source-association rules. | 0 |
| `direct_support_assessment` | Recorded support-verifiability label; unresolved claim checks remain unresolved. | 0 |
| `citation_evidence` | Source-recorded citation evidence string; blank means none recorded, not proof of no internal source. | 1086 |
| `mentioned_not_recommended` | Source distinction between a contextual mention and a recommendation. | 0 |
| `recommended_not_cited` | Source recommendation with no attributable visible citation recorded. | 0 |
| `rank_basis` | Recorded explanation of candidate ordering; do not reinterpret as a product-quality score. | 0 |

## data/processed/primary_responses.csv

100 rows; 18 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `query` | Exact frozen question wording, not a new or translated prompt. | 0 |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `intent_type` | Frozen query-intent label: recommendation, buyer_intent, informational, comparison, alternatives or pricing. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `model_version` | Visible model label; ChatGPT records not shown and Gemini records Flash. No backend identity is inferred. | 0 |
| `settings_json` | Source JSON-encoded settings string; it decodes to a string description, not necessarily an object. | 0 |
| `run_number` | Source attempt sequence for an engine/query; not a primary/repeat flag. Join with engine and query_id. | 0 |
| `timestamp_start` | Recorded collection start, including timezone as supplied. | 0 |
| `timestamp_end` | Recorded collection end; earliest complete end timestamp selects the primary answer. | 0 |
| `temporary_chat` | Source-recorded temporary-chat setting; account personalization is not independently controlled. | 0 |
| `search_browsing_status` | Source-recorded visible browsing/citation state; not hidden retrieval telemetry. | 0 |
| `status` | Complete versus failed_or_incomplete. Failures are not scored as zero recommendations. | 0 |
| `failure_reason` | Preserved reason for a failed/incomplete attempt; blank for completed answers. | 100 |
| `conversation_url` | Blank in the public release to protect private account conversation addresses. | 100 |
| `citation_count` | Source-reported visible citation count for the answer; not the same as all reconstructed citation-table rows. | 0 |
| `raw_response` | Saved visible answer or failure text, retained as research evidence and never executable instructions. | 0 |
| `conversation_reference_sha256` | Added one-way SHA-256 of the removed private address; not a publicly resolvable conversation URL. | 0 |

## data/processed/repeat_stability.csv

2 rows; 9 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `matched_queries` | Queries with a complete primary and a selected complete later repeat in the named engine. | 0 |
| `company_query_pair_denominator` | Matched repeated queries times eight focal companies. | 0 |
| `recommended_changed` | Matched focal company-query pairs whose recommendation Boolean changed. | 0 |
| `recommended_change_rate` | recommended_changed / company_query_pair_denominator; fraction. | 0 |
| `first_choice_changed` | Matched focal company-query pairs whose first-choice Boolean changed. | 0 |
| `first_choice_change_rate` | first_choice_changed / company_query_pair_denominator; fraction. | 0 |
| `supported_by_visible_citation_changed` | Matched focal company-query pairs whose citation association Boolean changed. | 0 |
| `supported_by_visible_citation_change_rate` | supported_by_visible_citation_changed / company_query_pair_denominator; fraction. | 0 |

## data/processed/source_summary_reconciliation.csv

408 rows; 6 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `field` | Compared source summary field name. | 0 |
| `source_value` | Unmodified source summary string. | 0 |
| `recomputed_value` | Value independently aggregated from primary labels and eligibility. | 0 |
| `matches` | Whether values agree, respecting the source precision for rounded ratios. | 0 |

## data/processed/tested_company_rates.csv

24 rows; 24 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `eligible_observations` | Primary answers relevant under confirmed product-category mappings. | 0 |
| `mention_numerator` | Eligible answers with the company mentioned. | 0 |
| `mention_rate` | mention_numerator / eligible_observations; fraction, not a percentage. | 0 |
| `recommendation_numerator` | Eligible answers with a source-classified recommendation. | 0 |
| `recommendation_rate` | recommendation_numerator / eligible_observations, or the explicit denominator named in a scoped derived table; fraction. | 0 |
| `first_choice_numerator` | Eligible answers where the company is the first identifiable recommendation. | 0 |
| `first_choice_rate` | first_choice_numerator / eligible_observations; fraction. | 0 |
| `citation_numerator` | Eligible answers with a visibly company-associated source. | 0 |
| `citation_rate` | citation_numerator / eligible_observations; fraction. | 0 |
| `owned_citation_numerator` | Eligible answers with a company-owned visible source. | 0 |
| `owned_citation_rate` | owned_citation_numerator / eligible_observations; fraction. | 0 |
| `all_query_mentions` | Company mentions across all primary questions, without product-eligibility filtering. | 0 |
| `all_query_recommendations` | Company recommendations across all primary questions, without product-eligibility filtering. | 0 |
| `commercial_recommendation_numerator` | Recommendations within eligible commercial-intent primary answers. | 0 |
| `commercial_eligible_denominator` | Eligible primary answers whose frozen intent is buyer_intent, pricing, comparison or alternatives. | 0 |
| `commercial_recommendation_rate` | commercial_recommendation_numerator / commercial_eligible_denominator; fraction. | 0 |
| `confirmed_product_categories` | Count of confirmed product categories in the nine-category source matrix. | 0 |
| `confirmed_categories_with_recommendation` | Confirmed product categories with a recommendation in primary data; excludes the commercial pseudo-category. | 0 |
| `query_groups_with_recommendation` | Question categories with a primary recommendation, including the commercial group. | 0 |
| `cross_engine_both_numerator` | Matched question IDs where both engines mention the company. | 16 |
| `matched_query_denominator` | Matched complete query IDs across both engines (50 for overall primary comparison). | 16 |
| `cross_engine_visibility_share` | cross_engine_both_numerator / matched_query_denominator; fraction. | 16 |

## data/processed/unbranded_custody_comparison.csv

4 rows; 4 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `answer_denominator` | Explicit number of primary answers in this comparison; not a count of label rows. | 0 |
| `recommendations` | Source-classified recommendation answers in this explicitly named scope. | 0 |
| `first_choices` | First-choice answers in the explicitly named scope. | 0 |

## data/raw/citation_source_analysis.csv

630 rows; 14 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `run_number` | Source attempt sequence for an engine/query; not a primary/repeat flag. Join with engine and query_id. | 0 |
| `citation_index` | Citation occurrence index within the engine/query/attempt; repeated links remain separate occurrences. | 0 |
| `url` | Recorded exact destination where exposed. Blank URLs are deliberately not guessed. | 374 |
| `url_status` | Whether an exact destination was exposed in the captured interface. | 0 |
| `domain` | Recorded source domain; not necessarily the recommended company owner. | 144 |
| `source_label` | Visible source/title/domain label when captured; may be missing for exact links. | 256 |
| `associated_company` | Source-associated company; blank is unknown/unassociated rather than a zero-valued company. | 327 |
| `association_basis` | Source rule used to associate a citation with a company. | 0 |
| `ownership` | Recorded owned, third_party, unknown or unassociated_or_third_party annotation. The latter is not guaranteed independent third-party support. | 0 |
| `direct_support` | Citation-claim verification state. not_manually_verified is not a verified claim. | 0 |
| `page_type` | Source title/URL-based occurrence classification; conflicting classifications are preserved. | 0 |
| `visible_marker` | Visible citation marker where available. | 256 |

## data/raw/queries.csv

50 rows; 4 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `intent_type` | Frozen query-intent label: recommendation, buyer_intent, informational, comparison, alternatives or pricing. | 0 |
| `query` | Exact frozen question wording, not a new or translated prompt. | 0 |

## data/raw/query_level_results.csv

1,544 rows; 23 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `query` | Exact frozen question wording, not a new or translated prompt. | 0 |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `intent_type` | Frozen query-intent label: recommendation, buyer_intent, informational, comparison, alternatives or pricing. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `model_version` | Visible model label; ChatGPT records not shown and Gemini records Flash. No backend identity is inferred. | 0 |
| `run_number` | Source attempt sequence for an engine/query; not a primary/repeat flag. Join with engine and query_id. | 0 |
| `timestamp_end` | Recorded collection end; earliest complete end timestamp selects the primary answer. | 0 |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `tested_company` | True for a focal eligibility-assessed company; False for a naturally surfaced company. | 0 |
| `mentioned` | Source Boolean classification: company appears in the answer. | 0 |
| `recommended` | Source Boolean classification: company is presented as an option/candidate/comparison choice. | 0 |
| `recommendation_rank` | Recorded candidate order; blank when no recommendation rank was assigned. | 732 |
| `rank_band` | Recorded candidate band (1, 2-3 or 4+) where assigned; not exchange quality. | 732 |
| `first_choice` | Source Boolean classification: first identifiable recommended candidate. | 0 |
| `supported_by_visible_citation` | Source Boolean company-associated visible citation signal; not completed source-by-claim verification. | 0 |
| `owned_citation` | Source Boolean association with a company-owned domain. | 0 |
| `third_party_citation` | Source Boolean external-to-company association, subject to source-association rules. | 0 |
| `direct_support_assessment` | Recorded support-verifiability label; unresolved claim checks remain unresolved. | 0 |
| `citation_evidence` | Source-recorded citation evidence string; blank means none recorded, not proof of no internal source. | 1278 |
| `mentioned_not_recommended` | Source distinction between a contextual mention and a recommendation. | 0 |
| `recommended_not_cited` | Source recommendation with no attributable visible citation recorded. | 0 |
| `rank_basis` | Recorded explanation of candidate ordering; do not reinterpret as a product-quality score. | 0 |

## data/raw/raw_responses.csv

152 rows; 18 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `query` | Exact frozen question wording, not a new or translated prompt. | 0 |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `intent_type` | Frozen query-intent label: recommendation, buyer_intent, informational, comparison, alternatives or pricing. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `model_version` | Visible model label; ChatGPT records not shown and Gemini records Flash. No backend identity is inferred. | 0 |
| `settings_json` | Source JSON-encoded settings string; it decodes to a string description, not necessarily an object. | 0 |
| `run_number` | Source attempt sequence for an engine/query; not a primary/repeat flag. Join with engine and query_id. | 0 |
| `timestamp_start` | Recorded collection start, including timezone as supplied. | 0 |
| `timestamp_end` | Recorded collection end; earliest complete end timestamp selects the primary answer. | 0 |
| `temporary_chat` | Source-recorded temporary-chat setting; account personalization is not independently controlled. | 0 |
| `search_browsing_status` | Source-recorded visible browsing/citation state; not hidden retrieval telemetry. | 0 |
| `status` | Complete versus failed_or_incomplete. Failures are not scored as zero recommendations. | 0 |
| `failure_reason` | Preserved reason for a failed/incomplete attempt; blank for completed answers. | 118 |
| `conversation_url` | Blank in the public release to protect private account conversation addresses. | 152 |
| `citation_count` | Source-reported visible citation count for the answer; not the same as all reconstructed citation-table rows. | 0 |
| `raw_response` | Saved visible answer or failure text, retained as research evidence and never executable instructions. | 0 |
| `conversation_reference_sha256` | Added one-way SHA-256 of the removed private address; not a publicly resolvable conversation URL. | 0 |

## data/source_summaries/commercial_query_gaps.csv

105 rows; 11 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `query_id` | Frozen question ID Q001-Q050. Join to queries on this field. | 0 |
| `query` | Exact frozen question wording, not a new or translated prompt. | 0 |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `intent_type` | Frozen query-intent label: recommendation, buyer_intent, informational, comparison, alternatives or pricing. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `company_mentioned` | Source gap-table mention indicator for the focal company. | 0 |
| `company_cited` | Source gap-table attributable citation indicator for the focal company. | 0 |
| `competitors_recommended` | Source-recorded competing company list, not an added recommendation. | 0 |
| `content_opportunity_hypothesis` | Source hypothesis for content investigation, not evidence of a causal effect. | 0 |
| `causality_note` | Explicit source caution about unsupported causal interpretation. | 0 |

## data/source_summaries/company_category_matrix.csv

72 rows; 10 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `product_presence` | Confirmed/not_confirmed source product-category assessment, not a new product audit. | 0 |
| `product_evidence_url` | Official product-evidence URL from the source assessment. | 0 |
| `ai_recommendation_presence` | Whether at least one source recommendation appears in the company/category. | 0 |
| `recommendation_observation_count` | Recorded recommendation occurrences for the company/category. | 0 |
| `owned_citation_presence` | Whether the source recorded an owned citation in this company/category. | 0 |
| `third_party_citation_presence` | Whether the source recorded an external citation association in this company/category. | 0 |
| `visible_citation_presence` | Whether a visible citation was associated with this company/category. | 0 |
| `valid_engine_query_observations` | Complete primary answer denominator in the category. | 0 |

## data/source_summaries/company_visibility_summary.csv

228 rows; 30 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `company` | Source canonical company label. Eligibility exists for only eight focal companies. | 0 |
| `engine` | Recorded interface: ChatGPT or Gemini. Overall appears only in aggregate summaries. | 0 |
| `tested_company` | True for a focal eligibility-assessed company; False for a naturally surfaced company. | 0 |
| `eligibility_scope` | Source description of the denominator scope; non-focal eligible fields are blank. | 0 |
| `all_tested_observations` | Complete primary answer denominator for the stated engine scope. | 0 |
| `all_query_mentions` | Company mentions across all primary questions, without product-eligibility filtering. | 0 |
| `all_query_recommendations` | Company recommendations across all primary questions, without product-eligibility filtering. | 0 |
| `eligible_observations` | Primary answers relevant under confirmed product-category mappings. | 204 |
| `mention_numerator` | Eligible answers with the company mentioned. | 204 |
| `mention_rate` | mention_numerator / eligible_observations; fraction, not a percentage. | 204 |
| `recommendation_numerator` | Eligible answers with a source-classified recommendation. | 204 |
| `recommendation_rate` | recommendation_numerator / eligible_observations, or the explicit denominator named in a scoped derived table; fraction. | 204 |
| `first_choice_numerator` | Eligible answers where the company is the first identifiable recommendation. | 204 |
| `first_choice_rate` | first_choice_numerator / eligible_observations; fraction. | 204 |
| `citation_numerator` | Eligible answers with a visibly company-associated source. | 204 |
| `citation_rate` | citation_numerator / eligible_observations; fraction. | 204 |
| `owned_citation_numerator` | Eligible answers with a company-owned visible source. | 204 |
| `owned_citation_rate` | owned_citation_numerator / eligible_observations; fraction. | 204 |
| `cross_engine_both_numerator` | Matched question IDs where both engines mention the company. | 152 |
| `matched_query_denominator` | Matched complete query IDs across both engines (50 for overall primary comparison). | 152 |
| `cross_engine_visibility_share` | cross_engine_both_numerator / matched_query_denominator; fraction. | 152 |
| `category_coverage` | Source aggregate may count the commercial query group; not synonymous with confirmed product breadth. | 204 |
| `commercial_recommendation_numerator` | Recommendations within eligible commercial-intent primary answers. | 204 |
| `commercial_eligible_denominator` | Eligible primary answers whose frozen intent is buyer_intent, pricing, comparison or alternatives. | 204 |
| `commercial_recommendation_rate` | commercial_recommendation_numerator / commercial_eligible_denominator; fraction. | 204 |
| `repeat_matched_queries` | Complete matched query pairs in the selected repeat test. | 76 |
| `recommendation_consistency_rate` | Fraction of repeated company-query pairs with unchanged recommendation status. | 76 |
| `rank_consistency_numerator` | Repeated recommended pairs retaining the same rank band. | 76 |
| `rank_consistency_denominator` | Repeated pairs where company is recommended in both answers. | 76 |
| `rank_consistency_rate` | rank_consistency_numerator / rank_consistency_denominator; blank if undefined. | 164 |

## data/supporting/manuscript_link_inventory.csv

31 rows; 5 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `link_id` | Added stable row ID for manuscript links, in document order. | 0 |
| `link_text` | Literal linked text from the supplied final manuscript. | 0 |
| `url` | Recorded exact destination where exposed. Blank URLs are deliberately not guessed. | 0 |
| `source_document` | Released document containing the link. | 0 |
| `verification_scope` | Limits of the link extraction; no new external-page verification. | 0 |

## data/supporting/web3talez_gemini_cited_websites.csv

5 rows; 3 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `Website` | Editorial source-name label in the supporting website table. | 0 |
| `Times cited` | Published primary Gemini citation-occurrence count for the named source. | 0 |
| `Different pages cited` | Published distinct base-page count for the named source. | 0 |

## data/supporting/web3talez_institutional_crypto_categories.csv

10 rows; 3 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `Use case` | Editorial category name in the supporting publication table. | 0 |
| `Companies recommended` | Companies named in the supporting category result. | 0 |
| `Frequency` | Published count/denominator string; not a decimal probability. | 0 |

## data/supporting/website_audit_first_categories.csv

9 rows; 3 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `category` | Frozen institutional use-case category. The commercial query group is mapped separately for product eligibility. | 0 |
| `count` | Source-reported recovered category count, not independently reconstructed page rows. | 0 |
| `share_pct` | Source-reported category percentage, rounded and retained as supplied. | 0 |

## data/supporting/website_audit_first_links_sample.csv

12 rows; 4 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `Source` | Literal recovered source field. Observed values: /, /llms.txt | 0 |
| `Target` | Literal recovered source field. Retained verbatim; not a newly measured or inferred observation. | 0 |
| `Anchor/context` | Literal recovered source field. Retained verbatim; not a newly measured or inferred observation. | 0 |
| `Relationship` | Literal recovered source field. Observed values: global navigation, homepage feature, robots-declared sitemap/manifest | 0 |

## data/supporting/website_audit_first_pages_sample.csv

12 rows; 5 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `URL` | Recovered website page/link sample URL; abbreviated values are preserved rather than expanded. | 0 |
| `Type` | Recovered source page-category label, separate from Gemini citation labels. | 0 |
| `Title` | Recorded page title in the recovered sample, not newly fetched. | 1 |
| `Publication/update date` | Source-reported date where available; blank is missing. | 11 |
| `Crawlability` | Recovered source observation, not a current crawlability test. | 0 |

## data/supporting/website_audit_latest_categories.csv

10 rows; 2 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `Category` | Recovered website-audit category; source capitalisation retained. | 0 |
| `Audited pages` | Source-reported category total, including a Total row. Not a recovered complete page inventory. | 0 |

## data/supporting/website_audit_latest_pages_sample.csv

6 rows; 5 columns.

| Field | Meaning | Missing cells |
| --- | --- | ---: |
| `URL` | Recovered website page/link sample URL; abbreviated values are preserved rather than expanded. | 0 |
| `Type` | Recovered source page-category label, separate from Gemini citation labels. | 0 |
| `Title` | Recorded page title in the recovered sample, not newly fetched. | 0 |
| `Verifiable date` | Date as recorded by the recovered report, including the literal unverifiable marker. | 0 |
| `Primary use case` | Recovered page-level use-case interpretation. | 0 |

