# Lab 2: Architectures: A ReAct Agent From Scratch: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Classify a thermostat, a chess engine and a ReAct agent as reactive, deliberative or hybrid, with one reason each.

_Your answer:_**Thermostat: reactive.** One fixed rule triggered by the current temperature, no plan.
   **Chess engine: deliberative.** It searches ahead through possible moves before acting.
   **ReAct agent: hybrid.** Thought lines plan the next steps; each step then reacts to the
   newest Observation. In my trace 3, a failed lookup made it try a broader search.



## Q2. In the trace above, which lines are percepts, and which are actions?

_Your answer:_**Percepts:** the trader's question and each Observation (e.g. 740, 175, "No Wikipedia page found").
   **Actions:** each Action / Action Input pair: calculator, wiki_lookup or finish.



## Q3. Why do we pass `stop=["Observation:"]` when calling the model?

_Your answer:_It makes the model stop before writing an Observation, so tool results can only come from
   my code. Otherwise the model could invent a result and treat it as fact.


## Q4. Map the trace above to the BDI terms belief, desire and intention.

_Your answer:_**Beliefs:** what the agent knows from the question and Observations so far (e.g. rice costs 740).
   **Desire:** give the trader a correct answer.
   **Intention:** the plan it commits to in a Thought (e.g. add the oil, then subtract from 1,200).

