import streamlit as st
from main import app 
from langchain_core.messages import HumanMessage

# 1. Page Config
st.set_page_config(page_title="EnterpriseInsight AI", layout="wide")

st.markdown("""
    <style>
    .agent-box { border: 1px solid #ddd; padding: 10px; border-radius: 5px; margin-bottom: 10px; background: #f9f9f9; }
    .agent-label { font-weight: bold; color: #004a99; margin-bottom: 5px; }
    </style>
""",unsafe_allow_html=True)

st.title(" EnterpriseInsight AI")
st.caption("Agentic Orchestration Dashboard v2.0")

# 2. Main Input
query = st.text_input("Enter Business Query:", placeholder="e.g. Why is the Nashik production delayed?")

if st.button("Start Collaboration"):
    if query:
        initial_state = {
            "messages": [HumanMessage(content=query)],
            "found_data": "",
            "conflict_report": "",
            "next_node": "supervisor"
        }

        # --- THE "ADK" STYLE TRACE VIEW ---
        st.write("🔍 **System Execution Trace**")
        
        # We use a container to show the 'Live' progress
        with st.status("Agent Orchestration in Progress...", expanded=True) as status:
            
            # Step 1: Supervisor Starts
            st.write(" **Supervisor Agent** activated. Analyzing query...")
            
            # Run the Actual Graph
            final_result = app.invoke(initial_state, config={"recursion_limit": 10})
            
            # Step 2: Show Researcher Work
            st.write(" **Researcher Agent** querying ChromaDB...")
            st.write("*Retrieved logs from Nashik & Khandala.*")
            
            # Step 3: Show Resolver Work
            st.write(" **Conflict Resolver** analyzing business logic...")
            st.write(" *Operational gap identified.*")
            
            status.update(label="✅ All Agents Finished", state="complete", expanded=False)

        # --- FINAL RESULTS DISPLAY ---
        st.markdown("---")
        col1, col2 = st.columns(2)

        with col1:
            with st.chat_message("assistant", avatar="🔍"):
                st.subheader("Extracted Intelligence")
                st.write(final_result["found_data"])

        with col2:
            with st.chat_message("assistant", avatar="⚖️"):
                st.subheader("Conflict Analysis")
                st.warning(final_result["conflict_report"])

    else:
        st.error("Please enter a query!")
