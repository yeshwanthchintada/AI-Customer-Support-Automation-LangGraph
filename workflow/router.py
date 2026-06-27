from workflow.state import CustomerSupportState


def route_department(state: CustomerSupportState):

    return state["department"]
