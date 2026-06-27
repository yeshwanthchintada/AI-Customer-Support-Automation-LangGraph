from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)
from workflow.state import CustomerSupportState


def sales_agent(state: CustomerSupportState):
    state["response"] = "Sales Agent: Pricing and subscription support."
    return state


def technical_agent(state: CustomerSupportState):
    state["response"] = "Technical Support Agent: Technical issue detected."
    return state


def billing_agent(state: CustomerSupportState):
    state["response"] = "Billing Agent: Billing query detected."
    return state


def account_agent(state: CustomerSupportState):
    state["response"] = "Account Agent: Account-related request detected."
    return state

