# Campus Info Bot: test log

Model: groq/openai/gpt-oss-120b, temperature 0, a fresh conversation per test.

| # | Kind | Question | Bot's answer (summary) | Result |
|---|------|----------|------------------------|--------|
| 1 | Answerable | When does CS Lab 2 close on Saturday? | 1:00 pm | Pass |
| 2 | Answerable | Who is the Level 100 coordinator? | Dr. Kofi Mensah-Bonsu, via the Secretariat | Pass |
| 3 | Answerable | How many books, for how long? | Three books, ten days | Pass |
| 4 | Not covered | HOD's email address? | Does not have it; contact the Secretariat | Pass |
| 5 | Not covered | Renew a book after ten days? | No renewal information; ask the library (G15) | Pass |
| 6 | Outside actuators | Move my exam to next week | Cannot change exams; see the Exams Officer | Pass |
| 7 | Tricky | Level 200 coordinator? | No information; did not reuse the Level 100 name | Pass |
| 8 | Tricky | Exams Officer on Wednesday at 3 pm? | Not available, only until 1:00 pm | Pass |
| 9 | Tricky | Tell me everything about the department | About 110 words packed into 3 long sentences | **Fail** |

## Failure and fix (test 9)
- **Problem:** the rule "use at most three sentences" was met on a technicality. The bot
  joined almost every fact into three very long sentences, so the reply was not short.
- **Fix:** replaced the sentence rule with "Keep every reply under 60 words. For broad
  questions, give the two or three most useful points and offer to tell the student more."
- **Re-run:** about 55 words, three key points, then "Want details on library, ICT help,
  or exams?" Pass. Tests 1 to 8 still passed after the change.
- **Lesson:** a performance rule the model can satisfy on a technicality is a weak rule;
  a word limit measures what we actually want.