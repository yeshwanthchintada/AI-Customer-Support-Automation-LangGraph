from workflow.state import CustomerSupportState
from workflow.llm import llm


def supervisor_agent(state: CustomerSupportState):

    prompt = f"""
You are a Customer Support Supervisor.

Review the response below.

Customer Query:
{state["query"]}

Generated Response:
{state["response"]}

If necessary, improve the response to make it more professional,
clear and customer friendly.

Return only the improved response.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state
