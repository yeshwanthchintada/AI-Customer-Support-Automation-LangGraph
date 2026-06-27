from workflow.state import CustomerSupportState
from workflow.llm import llm
from rag.retriever import get_retriever


def sales_agent(state: CustomerSupportState):

    retriever = get_retriever()

    docs = retriever.invoke(state["query"])

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a Sales Support Executive.

Use ONLY the company information below.

Company Information:
{context}

Customer Query:
{state["query"]}

Provide a helpful and professional response.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state


def technical_agent(state: CustomerSupportState):

    retriever = get_retriever()

    docs = retriever.invoke(state["query"])

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a Technical Support Engineer.

Use ONLY the company information below.

Company Information:
{context}

Customer Query:
{state["query"]}

Provide a helpful technical response.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state


def billing_agent(state: CustomerSupportState):

    retriever = get_retriever()

    docs = retriever.invoke(state["query"])

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a Billing Support Executive.

Use ONLY the company information below.

Company Information:
{context}

Customer Query:
{state["query"]}

Provide a helpful billing response.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state


def account_agent(state: CustomerSupportState):

    retriever = get_retriever()

    docs = retriever.invoke(state["query"])

    context = "\n\n".join(doc.page_content for doc in docs)
    state["retrieved_context"] = context
    prompt = f"""
You are an Account Support Executive.

Use ONLY the company information below.

Company Information:
{context}

Customer Query:
{state["query"]}

Provide a helpful account support response.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state
