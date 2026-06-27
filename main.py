from workflow.graph import customer_graph

from memory.sqlite_memory import (
    initialize_database,
    save_conversation,
    get_last_query
)

initialize_database()

customer_name = "David"

query = input("Ask Customer Support : ")

# Memory Recall
if "previous" in query.lower():

    previous = get_last_query(customer_name)

    print("\nPrevious Issue:")
    print(previous)

else:

    save_conversation(customer_name, query)

    state = {
        "customer_name": customer_name,
        "query": query,
        "department": "",
        "retrieved_context": "",
        "approval_required": False,
        "approved": False,
        "memory_context": "",
        "response": ""
    }

    result = customer_graph.invoke(state)

    # Human Approval
    if result["approval_required"]:

        print("\n==============================")
        print("HUMAN APPROVAL REQUIRED")
        print("==============================")

        approval = input("Approve this request? (yes/no): ")

        if approval.lower() == "yes":
            result["approved"] = True
            print("\nRequest Approved.")
        else:
            result["approved"] = False
            print("\nRequest Rejected.")

    # Always print final state
    print("\nFinal State:\n")

    for key, value in result.items():
        print(f"{key}: {value}")
        