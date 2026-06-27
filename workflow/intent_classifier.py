from workflow.state import CustomerSupportState


def classify_intent(state: CustomerSupportState):

    query = state["query"].lower()

    if any(word in query for word in ["refund", "cancel", "closure", "compensation", "management"]):

        state["approval_required"] = True

    else:

        state["approval_required"] = False

    if any(word in query for word in ["price", "pricing", "subscription", "plan"]):

        state["department"] = "Sales"

    elif any(word in query for word in ["error", "install", "login", "crash", "configuration"]):

        state["department"] = "Technical"

    elif any(word in query for word in ["invoice", "payment", "refund", "billing"]):

        state["department"] = "Billing"

    else:

        state["department"] = "Account"

    return state
