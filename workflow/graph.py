from langgraph.graph import StateGraph, END

from workflow.state import CustomerSupportState
from workflow.intent_classifier import classify_intent
from workflow.router import route_department

from workflow.support_agents import (
    sales_agent,
    technical_agent,
    billing_agent,
    account_agent
)

from workflow.supervisor import supervisor_agent


graph = StateGraph(CustomerSupportState)

# Nodes
graph.add_node("intent", classify_intent)
graph.add_node("sales", sales_agent)
graph.add_node("technical", technical_agent)
graph.add_node("billing", billing_agent)
graph.add_node("account", account_agent)
graph.add_node("supervisor", supervisor_agent)

# Entry
graph.set_entry_point("intent")

# Routing
graph.add_conditional_edges(
    "intent",
    route_department,
    {
        "Sales": "sales",
        "Technical": "technical",
        "Billing": "billing",
        "Account": "account"
    }
)

# Every department goes to Supervisor
graph.add_edge("sales", "supervisor")
graph.add_edge("technical", "supervisor")
graph.add_edge("billing", "supervisor")
graph.add_edge("account", "supervisor")

# Supervisor ends the workflow
graph.add_edge("supervisor", END)

customer_graph = graph.compile()
