# Step 2 notes: first call to the model

Model: groq/openai/gpt-oss-120b

**What the call is made of:** the model name from .env, a list of messages (a system
instruction plus the user's question), and settings, here only the temperature.

| Run | Temperature | Answer (short) | Completion tokens |
|-----|-------------|----------------|-------------------|
| 1 | 0 | "...takes actions via actuators to achieve defined goals." | 72 |
| 2 | 0 | Same sentence as run 1 | 72 |
| 3 | 0 | Same sentence as run 1 | 72 |
| 4 | 1 | "...processes that information to make decisions, and acts upon the world via effectors..." | 55 |
| 5 | 1 | Same sentence as temperature 0 | 67 |
| 6 | 1 | "...to achieve its defined goals." | 94 |

**Observations**
- All three temperature-0 runs were identical, word for word and token for token (163 total).
- Prompt tokens were 91 every time because the question never changed.
- At temperature 1 the wording usually changed, but run 5 matched the temperature-0 answer:
  higher temperature allows variation, it does not force it.
- Completion tokens varied from 55 to 94 at temperature 1, partly from hidden reasoning tokens.