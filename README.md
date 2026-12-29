# Institutional Crypto AI Visibility Dataset

We wanted to understand how AI assistants recommend companies that provide institutional crypto infrastructure. Which companies get recommended when a bank is looking for a digital asset custodian? Do ChatGPT and Gemini recommend the same providers? And why does Fireblocks appear so often?

On 8 October 2026, we tested 50 questions across 10 institutional crypto categories using ChatGPT and Gemini. We also examined the websites and sources behind their recommendations.

This repository contains the data behind that research. We're making it publicly available so others can explore our findings, conduct their own analysis and build on our work.

## What's inside

- 50 questions and 100 completed primary answers, with one answer per question from each engine
- All 152 collection attempts, including 34 failed or incomplete attempts and 18 completed repeat answers
- Original company-level recommendation, mention and first-choice records, plus the source summaries and product-category assessments
- 535 primary citation records, including 228 Gemini citation occurrences with exact URLs covering 83 distinct pages
- The supporting category and cited-website tables, research manuscript, and recovered website-audit samples

There are 31 tables in both CSV and JSON formats. They include the original research tables and clearly named views that separate the primary answers from repeat tests and failed attempts. Missing citation URLs remain missing. Private account details and conversation addresses have been removed; the original answer text is retained.

## About the research

We used the same five questions in each category in both engines. Primary results use the first completed response to each question in each engine. Six Gemini questions needed a later recovery attempt. A small repeat test is kept separately.

Eight focal companies were assessed against the products relevant to each question. Their recommendation rates therefore have different denominators. Other companies that appeared naturally in the answers are included too, but we have not invented product-eligibility assessments for them.

You can read the [original research on Web3talez](https://web3talez.com/research/which-institutional-crypto-companies). The [methodology](docs/methodology.md), [data dictionary](docs/data_dictionary.md) and [reproduced findings](docs/findings.md) explain how to work with the records.

## A few limits to keep in mind

This is a snapshot of the interfaces, questions and settings tested in October 2026. ChatGPT did not display an exact model version; Gemini displayed Flash. These are not current provider rankings or assessments of custody safety.

Exact destination URLs were recoverable from only 32 Gemini primary answers. The ChatGPT records retain visible source labels, but not guessed destination URLs. A company being mentioned, recommended, placed first or linked from its own website means something different in each case.

The website reviews help describe what companies published. They do not establish why an AI system recommended a company. The recovered Fireblocks website audits contain only samples of their claimed page and link inventories, not complete crawls. We have kept the first and latest versions separate.

Some earlier notes use a different scope or stale first-pass totals. Seventeen cited pages also have conflicting page-type labels across records. We have preserved those records and explained the differences in [discrepancies](docs/discrepancies.md) and [limitations](docs/limitations.md).

## Using the data

You can compare providers, explore citation patterns, reproduce the published figures or test a new question against the historical observations. Start with `data/processed/primary_responses.csv`, `primary_recommendations.csv` and `gemini_exact_citations.csv` for the main study. The original attempt-level material is under `data/raw/`.

Python 3.9 or newer is enough for the included scripts. No API keys or extra packages are required:

```sh
python3 scripts/validate_dataset.py
python3 scripts/reproduce_findings.py
python3 scripts/load_dataset.py
```

To write fresh copies of the derived tables without changing the release:

```sh
python3 scripts/reproduce_findings.py --output /tmp/institutional-reproduction
```

The [file inventory](docs/file_inventory.json) and `SHA256SUMS` describe the release files. [Provenance](docs/provenance.json) records the source archive, supporting material and privacy changes.

## Citing the dataset

If you publish work using these data, please cite:

Web3talez (2026). *Institutional Crypto AI Visibility Dataset*. Version 1.0.0.

Citation metadata is available in `CITATION.cff` and `dataset_metadata.json`. The Web3talez-owned dataset compilation and documentation are licensed under CC BY 4.0, and original scripts under MIT. Third-party rights remain with their respective owners.
