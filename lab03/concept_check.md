# Lab 3: Percepts and Actions as Tools: Function Calling and MCP: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. List one advantage and one disadvantage of native function calling compared with the Lab 2 text protocol.

_Your answer:_Native function calling vs the Lab 2 text protocol**
Advantage: the API returns tool calls as structured JSON, so there is nothing to parse. In Lab 2 I needed `parse`, `looks_garbled` and `recover` to handle broken text. Here none of that was needed.
Disadvantage: the reasoning is hidden. Lab 2 printed a Thought before each Action, so I could see why the agent chose a tool. Here I only see the call. In the Panadol run I saw four calls but not the reasoning behind them.



## Q2. In MCP, what is the difference between a tool and a resource? Give a pharmacy example of each.

_Your answer:_Tool vs resource in MCP**
A tool is a function the model chooses to call, and it can change things. Example: `record_sale`, which reduces stock.
A resource is read-only data the application loads as context. The model does not call it. Example: the stock file exposed as `stock://all`, or the pharmacy's return policy.


## Q3. Why should `record_sale` check the quantity even though the system prompt already says "never oversell"?

_Your answer:_Why record_sale checks quantity in code**
The prompt is a request, not a guarantee. The model can misread, be misled by a user, or be replaced by another client that never sees my prompt, since any MCP client can call the server. My direct test (`step4_direct_checks.txt`) called `record_sale` with no model at all, and the oversale was still refused. The same idea fixed my expired-cream failure: the model can't know today's date, so the code decides.


## Q4. Which messages in the worked example are percepts?

_Your answer:_Percepts in the worked example**
Message 3, the tool result, is the percept: what the agent senses from its environment, the stock file. Message 1, the user's question, is also input the agent perceives. Message 2 is the agent's action (a request to sense), and message 4 is its reply.

