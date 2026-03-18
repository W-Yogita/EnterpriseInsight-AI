import os
from dotenv import load_dotenv
from typing import Annotated, TypedDict, Sequence
from langchain_core.messages import BaseMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma

load_dotenv()

# 1. THE STATE
class EnterpriseState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    found_data: str      # Ensure this is used
    conflict_report: str # Ensure this is used
    next_node: str

# 2. THE NODES

def supervisor_node(state: EnterpriseState):
    print("--- 👔 SUPERVISOR ---")
    
    # If we have a report, we are done
    if state.get("conflict_report"):
        print("--- ✅ FINISHED ---")
        return {"next_node": "FINISH"}
    
    # If we have data, go to Resolver
    if state.get("found_data"):
        print("--- 👔 GO TO RESOLVER ---")
        return {"next_node": "conflict_resolver"}
    
    # Otherwise, go to Researcher
    print("--- 👔 GO TO RESEARCHER ---")
    return {"next_node": "researcher"}

def researcher_node(state: EnterpriseState):
    print("--- 🔍 RESEARCHER ---")
    embeddings = OpenAIEmbeddings()
    vector_db = Chroma(persist_directory="./db", embedding_function=embeddings)
    
    user_query = state["messages"][-1].content
    docs = vector_db.similarity_search(user_query, k=2)
    
    context = "\n".join([d.page_content for d in docs])
    
    # IMPORTANT: If context is empty, we must provide a string so Supervisor knows we tried
    if not context:
        context = "No specific data found in database."

    return {
        "found_data": context,
        "next_node": "supervisor"
    }

def conflict_resolver_node(state: EnterpriseState):
    print("--- ⚖️ RESOLVER ---")
    llm = ChatOpenAI(model="gpt-4o-mini")
    
    data = state.get("found_data", "No data")
    response = llm.invoke(f"Summarize the business conflict in this data: {data}")
    
    return {
        "conflict_report": response.content,
        "next_node": "supervisor"
    }

# 3. THE GRAPH
workflow = StateGraph(EnterpriseState)

workflow.add_node("supervisor", supervisor_node)
workflow.add_node("researcher", researcher_node)
workflow.add_node("conflict_resolver", conflict_resolver_node)

workflow.set_entry_point("supervisor")

# The Router helper
def router(state):
    return state.get("next_node", "FINISH")

workflow.add_conditional_edges(
    "supervisor",
    router,
    {
        "researcher": "researcher",
        "conflict_resolver": "conflict_resolver",
        "FINISH": END
    }
)

workflow.add_edge("researcher", "supervisor")
workflow.add_edge("conflict_resolver", "supervisor")

app = workflow.compile()
    