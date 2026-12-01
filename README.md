# AI Search Visibility Auditor

A manual, sample-based Manus Skill for recording how brands, recommendations and owned domains appear in generative-search responses.

It standardizes a small, explicit observation sample and produces descriptive rates with visible denominators. It does not estimate market share, promise rankings, or automate queries.

## Scope

- Define a brand, official domain, market, language and a fixed set of questions.
- Record manually observed responses, visible sources and whether the brand was mentioned, recommended or cited.
- Summarize a CSV of observations with the included Python standard-library script.
- Separate direct observations, interpretation, unknowns and limitations.

## Not included

This is not an SEO traffic, keyword-ranking, backlink or technical-site audit. It does not scrape search interfaces, use paid APIs, guarantee visibility, or represent the whole market. A small sample can describe only the observations collected under its stated conditions.

## Installation and use

Download `ai-search-visibility-auditor-v0.1.0.skill` from the GitHub Release and add it to My Skills in Manus. The runtime instructions and report template are in Spanish in this initial release. The CSV summarizer requires Python 3 and the standard library only; it is optional.

To summarize a CSV based on `skills/ai-search-visibility-auditor/templates/observations.csv`:

```bash
python3 skills/ai-search-visibility-auditor/scripts/summarize_observations.py observations.csv
```

Use only public or authorized interfaces and omit personal, confidential or client-sensitive data. If access is unavailable or requires unapproved login, do not simulate results.

## Validation status — v0.1.0 prerelease

The Skill passed the official structural validator. The CSV summarizer passed compilation and synthetic normal, edge and malformed-input tests. Negative-trigger and privacy/cost boundaries were reviewed manually. No real search-platform audit, two-brand pilot, automatic-trigger test or account-installation test has been completed. This prerelease is not evidence of production readiness.

See [`VALIDATION.md`](VALIDATION.md) for cases and exact limitations.

## License

MIT. See [`LICENSE`](LICENSE). Copyright © 2026 Samuel Martínez Ballesteros. The license applies to this repository's original materials; it does not grant rights to third-party names, platforms or marks referenced for identification.
