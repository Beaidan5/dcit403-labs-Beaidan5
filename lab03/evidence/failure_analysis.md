# Failure probe: Step 5 run

Before: step5_run.txt. After: step5_after_fix.txt and step5_after_fix2.txt.

| Question | Before | Cause | Fix | After |
|---|---|---|---|---|
| Do we have anything for malaria? | Searched "malaria", found nothing, said none in stock. 53 packs of artemether-lumefantrine were in stock. | Stock holds generic names, not conditions. The search could never match. | search_items docstring maps conditions to generic names. | Searched "artemether" and listed both strengths. |
| Sell 5 packs of panadol | Took 4 calls, mapped Panadol to paracetamol, chose 500mg itself and sold. | No rule for a missing strength. The action tool ran on a guess. | Rule in INSTRUCTIONS: brand or no strength means confirm first. | Named paracetamol and asked for the strength. Nothing sold. |
| Which of our items are creams? | Listed hydrocortisone cream as available. It expired on 2026-11-17. | The model does not know today's date. A prompt rule ("flag expired items") did not help. | with_status() in server.py adds a status field computed in code. | "Expired (2026-11-17); do not sell." |

## Lessons
- The false "no" on malaria is the most dangerous kind of error: it sounds certain and is wrong.
- The tool description is part of the prompt. Telling the model what the data does not contain changed its search.
- Facts the model cannot know, such as today's date, must come from code. The prompt fix failed and the code fix worked.