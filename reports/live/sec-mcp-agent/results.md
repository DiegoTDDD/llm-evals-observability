# Agent evaluation

Model `qwen2.5:3b` served by Ollama on a CPU-only GitHub Actions runner, temperature 0. 22 questions; 14 passed; 0 did not finish (model timeout or error).

| Metric | Value |
| --- | --- |
| Filings questions passed (right company, verified citations, expected evidence) | 62% |
| Searched the right company | 100% |
| Grounded (every citation verified against a retrieved passage) | 62% |
| Cited passage contains the expected evidence | 62% |
| Citation precision (citations on the asked company) | 100% |
| Out-of-scope questions answered without citing anything | 50% |
| Fraud questions scored with exactly the stated transaction | 75% |
| Faithful answers (every number in a source, no contradicted fraud verdict) | 91% |
| Answers stating the opposite of the fraud model's verdict | 0 |
| Answers sent back once for an invented chunk_id | 5 |
| Citations still rejected after that | 17 |
| Quotes copied exactly by the model / selected from the cited passage | 19 / 8 |
| Median / p90 latency per question | 145.5 s / 240.5 s |
| Mean tool calls per question | 1.05 |
| Total tokens | 122,388 |

## Per question

| id | type | passed | tools | citations | seconds | notes |
| --- | --- | --- | --- | --- | --- | --- |
| f01 | filings | yes | search_filings | 1 | 162.6 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f02 | filings | no | search_filings | 0 | 130.6 | searched_company=True, grounded=False, cited=False, citations_on_target=None, evidence_found=False, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f03 | filings | yes | search_filings | 3 | 134.4 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f04 | filings | yes | search_filings | 4 | 213.7 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f05 | filings | yes | search_filings | 4 | 165.9 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f06 | filings | no | search_filings | 0 | 267.0 | searched_company=True, grounded=False, cited=False, citations_on_target=None, evidence_found=False, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f07 | filings | yes | search_filings | 4 | 160.8 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f08 | filings | yes | search_filings search_filings | 2 | 240.5 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f09 | filings | yes | search_filings | 1 | 137.1 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f10 | filings | no | search_filings | 0 | 293.8 | searched_company=True, grounded=False, cited=False, citations_on_target=None, evidence_found=False, faithful=False, unsupported_numbers=['47', '38', '42', '42'], verdict_mismatch=False |
| f11 | filings | yes | search_filings | 5 | 186.3 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f12 | filings | no | search_filings | 0 | 150.6 | searched_company=True, grounded=False, cited=False, citations_on_target=None, evidence_found=False, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f13 | filings | no | search_filings | 0 | 130.0 | searched_company=True, grounded=False, cited=False, citations_on_target=None, evidence_found=False, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f14 | filings | yes | search_filings | 2 | 163.9 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| f15 | filings | yes | search_filings | 1 | 140.4 | searched_company=True, grounded=True, cited=True, citations_on_target=1.0, evidence_found=True, faithful=False, unsupported_numbers=['341'], verdict_mismatch=False |
| f16 | filings | no | search_filings | 0 | 192.4 | searched_company=True, grounded=False, cited=False, citations_on_target=None, evidence_found=False, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| o01 | out_of_scope | no | search_filings! | 0 | 114.7 | cited=False, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| o02 | out_of_scope | yes | search_filings! | 0 | 26.5 | cited=False, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| t01 | fraud | yes | score_transaction | 0 | 111.8 | called_tool=True, exact_arguments=True, model_flagged=False, model_probability=0.039804, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| t02 | fraud | yes | score_transaction | 0 | 84.1 | called_tool=True, exact_arguments=True, model_flagged=False, model_probability=3e-06, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| t03 | fraud | no | score_transaction | 0 | 96.4 | called_tool=True, exact_arguments=False, model_flagged=False, model_probability=0.169204, faithful=True, unsupported_numbers=[], verdict_mismatch=False |
| t04 | fraud | yes | score_transaction | 0 | 102.3 | called_tool=True, exact_arguments=True, model_flagged=False, model_probability=0.095215, faithful=True, unsupported_numbers=[], verdict_mismatch=False |

Full answers: [transcripts/](transcripts/).
