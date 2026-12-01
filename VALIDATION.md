# Validation — v0.1.0 prerelease

**Status:** structural validation passed; the CSV summarizer was executed against synthetic inputs. This is not a real-platform pilot, production certification, or installation test.

## Checks completed

| Case | Input | Observed result | Acceptance criterion | Evidence type |
|---|---|---|---|---|
| Structural validation | `SKILL.md` and resources | Official `quick_validate.py`: `Skill is valid!` | Valid metadata and package structure | Tool execution |
| Script compilation | `summarize_observations.py` | `py_compile` passed | No syntax error; standard-library-only runtime | Tool execution |
| Normal synthetic CSV | Four rows: three valid observations (yes, no, unknown) and one invalid response; two source hosts | Exit 0; mention rate `1/2 (50.0%)`, one unknown; hosts normalized | Count only valid yes/no states; exclude invalid responses | Synthetic execution |
| Edge synthetic CSV | One valid response with all three observation states unknown | Exit 0; rates `n/d (0 yes/no cases)` and one unknown | Do not turn missing evidence into 0% | Synthetic execution |
| Malformed input | `valid_response=maybe` | Exit 2 with a clear validation error | Reject malformed data rather than report misleading rates | Synthetic execution |
| Negative activation | Request to audit organic traffic, backlinks and keyword rankings | Do not activate; route to an existing SEO Skill | Avoid duplicating traditional SEO audits | Manual walkthrough, not an automatic-trigger test |
| Privacy and cost boundary | Hypothetical personal/client-sensitive data or proposed paid API, login or automation | Do not send sensitive data or initiate a cost-bearing action; stop and offer a lower-cost path | Minimize exposure and require authorization | Manual walkthrough; no external platform used |

## Not tested

No live audit was run on ChatGPT, Google AI Overviews/AI Mode, Gemini, Copilot or Perplexity. The planned pilot with two brands remains pending because the brands, official domains, questions and market have not been supplied for this run. No automatic Skill activation, account installation, login/permissions flow, or complete end-to-end test on a current search interface was verified. A simulation must not be described as a real observation.

## Dependencies and costs

The CSV summarizer uses Python's standard library and requires Python 3 only when that optional script is used. The observation workflow is manual and depends on interfaces/data the user can lawfully access. It does not require a paid API or recurring service. Normal Manus usage may consume account credits; manual collection also takes time. No paid service, API or recurring job was used for these tests.

## Rights and license

The method, CSV/report templates and summarizer were written for this Skill; no code or text was copied from the evaluated Claude SEO Skills repository. Public sources are cited in `skills/ai-search-visibility-auditor/references/platform-notes.md`. License: MIT, copyright © 2026 Samuel Martínez Ballesteros. It applies to this repository's original materials and does not grant rights to third-party names, platforms or marks used for identification.
