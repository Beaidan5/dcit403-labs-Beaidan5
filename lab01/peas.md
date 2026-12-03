# Campus Info Bot: PEAS

**Performance:** answers about department offices, people and hours must match the facts
file exactly; when the facts are silent, the bot says so and names the office that can help;
it never claims to have done anything it cannot do; answers stay short (three sentences at most).

**Environment:** new students typing questions; the department facts file; the department
secretariat and other offices that handle what the bot cannot.

**Actuators:** a text reply, which may include a referral to an office.

**Sensors:** each typed student message, plus the conversation so far.

| Dimension | Classification | Why |
|---|---|---|
| Observable | Partially | It cannot see who the student is, their records or their timetable |
| Deterministic | Stochastic | The same need arrives in many different wordings, sometimes in Pidgin |
| Episodic | Sequential | Follow-ups like "is she in on Friday?" depend on earlier turns |
| Static | Static | The facts file does not change during a conversation |
| Discrete | Discrete | Separate typed turns, not a continuous signal |
| Agents | Single-agent | Students ask; they do not act against the bot's goals |