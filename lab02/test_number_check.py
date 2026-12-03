import types
import react_agent

replies = iter([
    "Thought: I know it.\nAction: finish\nAction Input: You will have GHS 175 left.",
    "Thought: Check it.\nAction: calculator\nAction Input: 1200 - (4*185 + 3*95)",
    "Thought: Done.\nAction: finish\nAction Input: You will have GHS 175 left.",
])


def fake_completion(**kwargs):
    message = types.SimpleNamespace(content=next(replies))
    return types.SimpleNamespace(choices=[types.SimpleNamespace(message=message)])


react_agent.completion = fake_completion
react_agent.time.sleep = lambda seconds: None
react_agent.ReActAgent().run(react_agent.QUESTIONS[0], trace_file="number_check_test.txt")