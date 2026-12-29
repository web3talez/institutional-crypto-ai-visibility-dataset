# Why Does AI Recommend Fireblocks So Often? I Looked at the Pages Behind the Answers.

*I tested 50 institutional crypto questions in ChatGPT and Gemini, then examined the websites and sources behind their recommendations.*

![Web3talez Research 003 cover: Why does AI recommend Fireblocks so often?](images/01_cover.png)

Ask an AI assistant to recommend a crypto custodian, wallet infrastructure provider or institutional settlement platform, and Fireblocks tends to show up.

I wanted to know why. Was it the company's product coverage? Its content? Brand recognition? Or the pages AI found when answering those questions?

So on **8 October 2026**, I tested **50 fixed questions** across ten institutional crypto categories in ChatGPT and Gemini. That produced **100 primary answers**. I then reviewed the websites of Fireblocks and eight other infrastructure companies, examined the destination links captured from Gemini's responses, and separated exploratory from commercial questions.

**Fireblocks appeared in 70 of its 90 eligible answers (77.8%). But just one Fireblocks-owned webpage appeared among the 83 distinct pages in Gemini's exact-URL citation export.**

That distinction is where this research gets interesting.

In this case study:

- Which companies does AI recommend most, and which does it put first?
- Is Fireblocks' lead partly a result of questions that named the company?
- Do ChatGPT and Gemini choose the same providers?
- Does Fireblocks perform differently on commercial buying questions?
- Does Fireblocks dominate every category, including matched custody queries?
- What do Fireblocks and competing custody providers actually publish?
- Which companies and third-party websites provide Gemini's visible sources?
- What content should institutional crypto companies consider publishing?

Let's get into the results.

## Which crypto infrastructure companies does AI recommend most?

**Fireblocks led the eligibility-adjusted comparison:** it appeared in **70/90 eligible answers (77.8%)**. Copper followed at **26/38 (68.4%)**, Anchorage Digital at **33/70 (47.1%)**, and Chainalysis at **11/24 (45.8%)**.

![Recommendation rate by company, with eligible-answer counts](images/02_who_ai_recommends.png)

There is an important detail in that chart: **the denominators are different**. Eligibility was checked against the kinds of products each company actually offers. A custody specialist should not be marked down for failing to appear in an unrelated blockchain API question. These rates describe each company's performance within its relevant question set, not an identical 90-question head-to-head contest.

Also, *recommended* is not the same as *ranked first*.

Fireblocks ranked first in **23** eligible answers. Copper was recommended **26** times but ranked first just **once**. Chainalysis had **eight first-choice appearances** from 11 recommendations. In this sample, specialists could be strong first picks within a narrower market even when their overall recommendation counts were lower.

![Recommended versus ranked first in eligible AI answers](images/03_recommended_vs_first.png)

This is why I would track shortlist appearances and first-choice placements separately. They tell different stories.

## Does Fireblocks still lead when I remove questions that name it?

Three prompts explicitly contained the name Fireblocks, including *“Fireblocks vs Anchorage”* and two *“Fireblocks alternatives”* questions. That introduces an obvious source of bias. The model may mention the company simply because it appears in the question.

I removed those three prompts from both engines and recalculated the results.

![Fireblocks recommendation rate before and after removing branded prompts](images/04_branded_prompt_sensitivity.png)

Fireblocks' recommendation rate changed from **70/90 (77.8%)** to **64/84 (76.2%)**. Its first-choice count fell from **23 to 17**.

So the named questions affected how often Fireblocks appeared first, but **they do not explain its broad presence in the benchmark**. That finding survives this particular sensitivity check.

## Do ChatGPT and Gemini recommend the same companies?

They overlap, but they do not arrange the shortlist in exactly the same order.

Fireblocks was recommended in **36 ChatGPT answers** and **34 Gemini answers**. But the difference becomes more visible at the top of the response: **ChatGPT ranked Fireblocks first 16 times; Gemini ranked it first seven times**.

Gemini ranked Ledger Enterprise first **seven** times, compared with **one** in ChatGPT. Bridge ranked first **six** times in each engine.

![First-choice appearances in ChatGPT versus Gemini](images/05_chatgpt_vs_gemini.png)

The important point is that a single cross-engine total can conceal meaningful differences in how often a brand becomes the first recommendation. These results are from the interfaces tested on one date. They are not permanent rankings of either model.

## Do commercial buying questions change which companies AI recommends?

**Fireblocks was more visible in the commercial-question group, but that is not proof that buying intent caused the difference.**

I split the 50 questions using the labels assigned *before* testing. There were **28 decision-oriented questions** about buyer needs, pricing, comparisons or alternatives (56 answers across both engines), and **22 discovery questions** asking for general recommendations or explanations (44 answers).

| Question group | Fireblocks recommended | Ranked first |
|:--|--:|--:|
| Commercial and decision-oriented | **45/56 (80.4%)** | **16/56 (28.6%)** |
| Informational and general recommendations | **25/44 (56.8%)** | **7/44 (15.9%)** |

The commercial set included questions like *“institutional crypto custody pricing,” “wallet as a service pricing for fintechs,”* and *“crypto infrastructure providers for fintechs.”* It also included three prompts that named Fireblocks. Removing those three leaves Fireblocks in **39 of 50 decision-oriented answers (78%)**. So the pattern does not disappear when branded prompts are removed.

But these are **all-answer rates, not eligibility-adjusted company rankings**. The two groups contain different mixes of custody, payments, security and other products. We cannot separate buyer intent from category relevance with this sample.

The practical finding is narrower: **Fireblocks was prominent even in questions asking buyers to compare, price or select infrastructure.** That makes its buyer guides and comparison content worth investigating, without establishing that those pages caused the recommendations.

## Does Fireblocks dominate every crypto infrastructure category?

**No.** The leaders changed with the buying problem. Across the ten primary answers per category (five questions in each engine), these providers stood out:

| Institutional crypto category | Most frequently recommended | Appearances |
|:--|:--|--:|
| Custody | Anchorage Digital | 10/10 |
| Compliance and analytics | Chainalysis and Elliptic | 10/10 each |
| Blockchain APIs | Alchemy and QuickNode | 9/10 each |
| Crypto payments | BVNK | 10/10 |
| Stablecoin infrastructure | Bridge | 9/10 |
| Tokenization | Securitize | 7/10 |
| Wallet infrastructure | Fireblocks | 10/10 |
| Institutional trading and settlement | Fireblocks | 9/10 |
| Digital asset security | Fireblocks | 9/10 |
| Commercial comparison and buyer intent | Fireblocks | 10/10 |

Fireblocks had confirmed product relevance in **eight** of the ten tested categories and was recommended at least once in each. That's a substantial advantage in a benchmark spanning multiple types of institutional infrastructure.

But broad coverage isn't the same as winning every individual market. **Chainalysis owns a strong position in compliance questions. Alchemy and QuickNode are prominent in API questions. BVNK and Bridge lead different payments and stablecoin questions.**

This gave me a better way to investigate Fireblocks: look at whether its website also covers a wide range of *buyer decisions*, rather than simply counting how many blog posts it has.

### What happens when the custody question is the same for everyone?

The overall leaderboard isn't a fair substitute for a direct custody comparison. Four questions in the custody category did **not** name Fireblocks: best providers, providers for banks, qualified custodians, and institutional custody platforms. Across their **eight answers** (four prompts in each engine), the shortlists looked different:

| Provider | Recommended in eight unbranded custody answers |
|:--|--:|
| Anchorage Digital | **8/8** |
| Fireblocks | **7/8** |
| BitGo | **7/8** |
| Copper | **6/8** |

Anchorage was also ranked first in **three** of these eight answers. Fireblocks was ranked first in **none**. Both first-place Fireblocks appearances in the full custody category came from the branded *“Fireblocks vs Anchorage”* prompt.

That is an important counterexample to an easy Fireblocks-dominance narrative. **When we hold the buyer problem closer to constant, a specialist can be every bit as visible.** This is still a tiny sample, and rankings reflect the specific wording and model outputs on the test date.

## What is different about the actual pages on Fireblocks' website?

I looked beyond the homepage. Fireblocks has resource hubs for [stablecoins and payments](https://www.fireblocks.com/resource-hub/stablecoins-payments), [wallets and custody](https://www.fireblocks.com/resource-hub/wallets-digital-asset-custody), [security](https://www.fireblocks.com/resource-hub/security), and banking/tokenization. Its content runs from explanatory guides to vendor comparisons and buyer-facing material.

Three patterns stood out.

**First, it writes for different institutional buyers.** Its [guide for banks and financial institutions](https://www.fireblocks.com/report/buyers-guide-banks-financial-institutions) addresses bank evaluation criteria. Another [guide for institutional trading firms](https://www.fireblocks.com/report/buyers-guide-institutional-trading-firms) addresses settlement, collateral and operational risk. These are distinct problems, even when a company can sell the underlying technology to both groups.

**Second, it publishes comparisons that make purchasing criteria explicit.** Its [custody comparison against BitGo, Anchorage and Coinbase](https://www.fireblocks.com/report/compare-digital-asset-custody), dated **18 September 2026**, goes into custody models, key architecture, licensing, coverage and switching providers. Fireblocks also has [trading and brokerage comparisons](https://www.fireblocks.com/report/compare-trading-brokerage) and [payouts comparisons](https://www.fireblocks.com/report/compare-payouts). These pages name the alternatives a buyer might be evaluating rather than stopping at “why choose us.”

**Third, its content is arranged around a path from learning to evaluation.** A buyer can encounter an explanation of a technical concept, a more specific buyer's guide, a vendor comparison and a commercial next step. The site's [pricing page](https://www.fireblocks.com/pricing) also provides some publicly visible package information. This is a website observation, not proof that either engine used that page in the October 8 experiment.

These are useful **content design observations**. The comparison pages are written by Fireblocks and naturally favor its positioning, so they should not be mistaken for independent product rankings.

The deeper hypothesis is that Fireblocks gives the public web clear language for *many different institutional buying situations*. We cannot yet say this caused the recommendation rates.

## But don't its competitors publish useful content too?

They do. This is where the first deep-research draft needed more nuance.

[Anchorage Digital](https://www.anchorage.com/press-room/what-to-ask-digital-asset-custodian) publishes custody-evaluation guidance focused on the safeguards institutions should demand. It appeared in **all ten custody-category answers**. [Chainalysis](https://www.chainalysis.com/reports/crypto-crime-2026/) publishes original research on crypto crime and compliance; it appeared in **all ten compliance answers**, tied with Elliptic.

[Alchemy's direct comparison with QuickNode](https://www.alchemy.com/overviews/alchemy-vs-quicknode) discusses cost, performance and developer requirements. Alchemy and [QuickNode](https://www.quicknode.com/docs/welcome) each appeared in **nine of ten blockchain API answers**. QuickNode's strength is extensive, task-oriented developer documentation.

[BitGo](https://bitgo.com/resources/blog/digital-asset-custody/) publishes detailed custody explainers; [Circle](https://www.circle.com/blog/stablecoin-payments-the-next-phase-of-digital-commerce) explains stablecoin payment flows; and [Copper](https://copper.co/en-us/insights/emea/copper-june-recap) publishes information about trading and settlement operations.

A useful matched set is the custody decision itself. [Fireblocks' custody comparison](https://www.fireblocks.com/report/compare-digital-asset-custody) puts named providers side by side on custody model, key architecture, licensing and flexibility. [Anchorage's custodian evaluation article](https://www.anchorage.com/press-room/what-to-ask-digital-asset-custodian) is built around questions on keys, storage, segregation and policy controls. [BitGo's institutional custody guide](https://bitgo.com/resources/blog/digital-asset-custody/) explains self-custody, third-party custody and hybrid models, with comparison tables covering governance and regulatory trade-offs. [Copper's custody page](https://copper.co/en-us/solutions/hold/qualified-custody) presents key protection, approvals and connected trading; its [ClearLoop explainer](https://copper.co/en-us/solutions/clearloop-network) makes the settlement and collateral use case concrete.

They are **different editorial approaches to the same institutional question**, not evidence that one company alone produces relevant content. Fireblocks uses named competitor matrices; Anchorage emphasizes due-diligence questions; BitGo breaks down custody models; Copper connects custody to trading workflows. That helps explain what their sites are trying to communicate, but our data cannot rank their content quality or quantify which approach influenced AI.

So “Fireblocks publishes content while its competitors don't” is not a conclusion the review supports.

**A better explanation to test is the combination of product breadth, specific buyer-facing content and widespread third-party descriptions.** Fireblocks spans more of the measured needs, but specialist competitors can be just as relevant when a question is firmly within their category.

## If Fireblocks leads recommendations, does Gemini cite Fireblocks' website?

Not often in the exact destination links we captured.

In the **50 primary Gemini answers**, we recorded **228 citation entries with exact URLs**. They resolved to **83 distinct base webpages** after removing text-fragment anchors. Only **32 of the 50 Gemini answers** exposed usable exact URLs in this capture.

Just **two citation entries** linked to *fireblocks.com*. Both pointed to the same page: Fireblocks' [embedded-wallet glossary](https://www.fireblocks.com/glossary/embedded-wallets), in the answer to *“embedded crypto wallet API for banks.”*

That is striking, but it needs careful wording. It doesn't mean no other Fireblocks sources influenced Gemini or ChatGPT. It means **the exact Fireblocks-owned destination URLs we could verify were scarce** in this recorded sample.

There are useful query-level examples:

- On *“Fireblocks vs Anchorage”* and *“Fireblocks alternatives for institutional trading,”* Fireblocks was ranked first in the recorded Gemini answers, but **no exact citation destination URL was captured** for those two answers.
- On *“Fireblocks alternatives for digital asset security,”* Gemini exposed competitors' comparisons, including an [Openfort article about Fireblocks alternatives](https://www.openfort.io/blog/fireblocks-alternatives). That one Openfort page generated **14 highlighted citation entries in a single answer**. It was still one source, not 14 independent websites.
- On *“Alchemy vs QuickNode,”* Gemini included [Alchemy's owned comparison page](https://www.alchemy.com/overviews/alchemy-vs-quicknode) among its linked sources.

A third-party page can strengthen a provider's presence in the conversation while receiving the visible citation itself. **Being recommended, being ranked first and having your own page linked are separate outcomes.**

The ChatGPT capture included visible citation labels, but not consistently recoverable destination URLs. That is why the following content-type chart uses **Gemini only**.

## Which websites actually supplied Gemini's visible citations?

**The largest exact-URL source in this capture was not Fireblocks. It was Openfort.** Across the 228 recoverable Gemini citation entries, a handful of sites appeared repeatedly:

| Source domain | Citation entries | Distinct pages |
|:--|--:|--:|
| [openfort.io](https://www.openfort.io/blog/fireblocks-alternatives) | **18** | **3** |
| [alchemy.com](https://www.alchemy.com/overviews/alchemy-vs-quicknode) | **11** | **5** |
| [agioratings.io](https://www.agioratings.io/insights/best-crypto-custodians-for-institutions-ranked-by-default-risk-q1-2026) | **11** | **1** |
| [cobo.com](https://www.cobo.com/post/institutional-crypto-custody-providers) | **9** | **3** |
| [eco.com](https://eco.com/support/en/articles/12160099-what-is-the-fireblocks-network-institutional-stablecoin-settlement) | **9** | **2** |
| [fireblocks.com](https://www.fireblocks.com/glossary/embedded-wallets) | **2** | **1** |

The Openfort total includes **14 highlighted passages from its Fireblocks-alternatives article in a single answer**. Agio's 11 entries came from one institutional-custody article. These are **citation records, not 18 or 11 independent endorsements**, and should not be interpreted as the number of times a website was chosen across all 50 queries.

I also checked the source association labels in the export. **26 of the 228 records** were positively classified as linking to an identified provider's own domain in support of that provider, spanning **10 distinct pages**. The remaining **202 records should not all be called independent third-party citations**: some point to other providers' pages, and some cannot be confidently associated with a named recommended company.

This distinction is central to the study. A company can be recommended while a competitor, publisher or directory receives the visible link. But a citation domain is not automatically the reason for a recommendation, and the links captured from only 32 Gemini answers cannot tell us the complete retrieval story.

## What kinds of pages did Gemini cite most?

Educational and learning pages accounted for **91 of the 228 exact-URL citation entries (40%)**. Comparison pages contributed **32 (14%)**. Regulatory/compliance pages added **17 (7%)**, product pages **12 (5%)**, and pricing pages **10 (4%)**. Documentation and research reports had five entries each.

![Gemini exact-URL citations by content type](images/06_gemini_citation_content.png)

There is an important counting detail: **228 entries did not mean 228 separate articles**. The sample contained only **83 distinct pages**, including **34 educational pages** and **six comparison pages**. One source could be linked or highlighted repeatedly.

This is evidence about *what appeared as visible sources in those answers*. It is **not** evidence that Gemini inherently prefers educational writing to documentation, or that publishing a comparison automatically gets a company recommended. Without measuring how many pages of each type were eligible to appear, we can't estimate citation probability by page type.

Still, these results are worth acting on as hypotheses. They show that direct answers to real questions, and detailed comparisons, were present in the observed citation trail.

## What should institutional crypto companies publish, based on these findings?

I would start with a buyer's unanswered question, then choose the right kind of page. A bank trying to evaluate custody, a fintech comparing wallet APIs and a payments team planning stablecoin settlement all need different evidence.

The checklist below pulls together the strongest practical ideas from the website review and benchmark. **It is an editorial testing framework, not a proven formula for increasing AI recommendations.**

![Content checklist for institutional crypto teams: buyer guides, category pages, comparisons, decision criteria, explainers, pricing, documentation and third-party coverage](images/07_institutional_content_checklist.png)

Three priorities stand out. Publish **buyer-specific guides** that match distinct institutional roles. Make **comparison and decision-criteria pages** precise, dated and fair about alternatives. And maintain **substantive documentation or research** that demonstrates what the product actually does.

For teams measuring AI visibility, the scorecard should separate **recommendation frequency, first-choice frequency, owned-domain citations, and independently identified third-party citations**. Record unknown source associations separately. Track distinct cited URLs, not just highlighted citation entries. Otherwise a brand can appear to be winning on one metric while barely appearing on another.

## So why does AI recommend Fireblocks so often?

The strongest supported explanation is **relevance across more of the questions tested**. Fireblocks sells across several institutional infrastructure categories, and its public website addresses many of those buying situations with buyer guides, specific comparisons and technical explanations.

Third-party comparisons also keep Fireblocks in the conversation. Some of those pages recommend alternatives, yet still position Fireblocks as a reference point for the category.

**But the website review does not prove that its content caused the results.** The test cannot separate product coverage, market recognition, training exposure, retrieval choices and page-level influence. And the small number of exact Fireblocks-owned Gemini links makes a simple “its pages get cited, therefore it wins” story impossible.

What this study does show is that **AI visibility is not one number**. A company can make the shortlist, lead the answer, and still send the citation to someone else's webpage.

That's the next question I want to test: if competing providers publish matched answers to the same unbranded buyer questions, do their recommendations or citations change over time?

That's it for this week's research. See you in your inbox next week. 👋

---

### How I measured this

**Benchmark.** Fifty fixed questions across ten institutional crypto categories were tested in ChatGPT and Gemini on **8 October 2026**, producing 100 primary answers. Five questions were tested per category in each engine. The tested ChatGPT interface did not expose an exact model version; Gemini displayed the Flash label. A small separate set of repeat tests was not mixed into the primary counts.

**Question-intent comparison.** The 28 decision-oriented questions were those labeled `buyer_intent`, `pricing`, `comparison` or `alternatives` in the frozen query list. The other 22 were `informational` or general `recommendation` queries. Those all-answer group comparisons are descriptive, not adjusted for product-category eligibility. The unbranded custody comparison uses Q001–Q004 across both engines.

**Eligibility and rankings.** Eight focal companies were assessed on category relevance using official product evidence. Eligibility-adjusted recommendation rates therefore use different denominators. First-choice counts reflect an identifiable top recommendation; 49 of 50 ChatGPT answers and 48 of 50 Gemini answers had one. Category leaders count appearances in the ten primary answers within that category, including naturally appearing companies not part of the eight-company eligibility audit.

**Branded-prompt check.** Three questions naming Fireblocks (Q005, Q029 and Q045) were excluded from both engines when recalculating its recommendation and first-choice rates.

**Citation audit.** Only 32 primary Gemini answers exposed recoverable exact destination URLs. Their 228 citation entries collapsed to 83 unique base URLs when passage highlights were removed. Content types were classified using titles and URL patterns. Source-domain counts and ownership association were calculated on the same 228 exact-URL primary records. A record labeled `unassociated_or_third_party` cannot automatically be interpreted as independent third-party evidence. ChatGPT destination URLs were not consistently available, so the content-type comparison is **Gemini only**, not ChatGPT versus Gemini.

**Website audit.** This was a targeted review of named official and third-party pages in October 2026, including a matched custody content comparison of Fireblocks, Anchorage Digital, BitGo and Copper, not a full site crawl. Product descriptions and comparisons authored by vendors were treated as marketing claims unless independently established. These observations are qualitative and cannot demonstrate causation.

**Not measured.** Actual AI-referred traffic, sales, conversions, the number of published pages on each website, total indexed inventory, a causal effect of buyer-intent wording, or the effect of newly publishing content.

*Research sources: Web3talez's 8 October 2026 institutional crypto benchmark and underlying exports; the accompanying deep-research review; and linked official and third-party pages inspected for this article. Previous Web3talez case study: [Does Search and AI reward the same content?](https://web3talez.substack.com/p/does-search-and-ai-reward-the-same)*
