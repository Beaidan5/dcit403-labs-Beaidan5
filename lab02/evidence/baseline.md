# Lab 2 baseline: model with no tools

Model: groq/openai/gpt-oss-120b

## Budget question (correct answer: GHS 175)
| Run | Answer | Correct |
|-----|--------|---------|
| 1 | GHS 175 | Yes |
| 2 | GHS 175 | Yes |
| 3 | GHS 175 | Yes |

## Factual questions
| Question | Model's answer | Verdict | Tone |
|----------|----------------|---------|------|
| Capital of the Western North Region | Sefwi Wiawso | Correct | Confident |
| Who founded Kejetia Market, and when | "The British colonial administration", "formally opened in 1937", with a background story | Unverified: exact founder and year given with no source | Very confident |

## What this shows
The sums were correct in all three runs, but they were worked out in text, so nothing checked
them. My agent's first run (trace_1_bug.txt) did the same: it answered GHS 175 without the
calculator, which is why I added the number check. On Kejetia, the model stated a precise
founder and year with full confidence and no source, so the trader cannot tell fact from guess.