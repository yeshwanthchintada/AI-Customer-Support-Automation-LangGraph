from typing import TypedDict

class CustomerSupportState(TypedDict):
    customer_name: str
    query: str
    department: str
    retrieved_context: str
    approval_required: bool
    approved: bool
    memory_context: str
    response: str