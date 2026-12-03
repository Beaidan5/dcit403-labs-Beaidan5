# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

_Your answer:_**Self-checkout machine**
   - Performance: correct bill, quick service, every item paid for, few calls for staff help
   - Environment: shoppers, products with barcodes, the bagging area, cards and MoMo, staff nearby
   - Actuators: screen messages, beeps, the receipt printer, the light that calls an attendant
   - Sensors: barcode scanner, weight scale, touch screen, card and phone payment reader


## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

_Your answer:_**Sequential.** "Is he in on Thursday?" only worked because the bot remembered from the
   previous turn that "he" was the Exams Officer.


## Q3. Which part of an LLM agent plays the role of the percept sequence?

_Your answer:_The list of messages sent to the model on every turn, which stores everything said so far.


## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

_Your answer:_**No.** It gave the best answer its knowledge allowed; the facts file was out of date.
   An agent is judged on the information it had, not on facts nobody gave it.

