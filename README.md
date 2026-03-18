🏢 EnterpriseInsight AI
Multi-Agent Strategic Intelligence & Logistics Orchestration
EnterpriseInsight AI is a sophisticated Multi-Agent RAG (Retrieval-Augmented Generation) system designed to identify and resolve operational conflicts within enterprise supply chains. By leveraging a Supervisor-Worker architecture, the system automates the reasoning process between disparate data sources—such as manufacturing logs from Nashik and logistics alerts from Khandala.

🎯 Project Impact

In large-scale enterprises, data silos lead to "delivery promise risks." This project demonstrates how Agentic AI can:
Bridge Data Silos: Connect production (factory level) with sales (client level).
Automate Reasoning: Move beyond simple search to active "conflict resolution."
Real-time Logic: Use state-machine transitions to ensure 100% convergence on a solution.

🏗️ Architecture & Workflow

The system uses LangGraph to manage a stateful, cyclic graph where each agent is a specialized node:
The Supervisor (The Brain): Analyzes the user query and routes tasks to the appropriate worker. It maintains the "Global State" and decides when the final report is complete.
The Researcher (The Eye): Performs semantic search across a ChromaDB vector store containing unstructured PDF/Text logs.
The Conflict Resolver (The Analyst): Uses LLM-based reasoning to compare "Found Data" against "Business Goals" to identify risks (e.g., Palkhi festival delays impacting Pune deliveries).
graph TD
    User((User Query)) --> Supervisor{👔 Supervisor}
    Supervisor -->|Route| Researcher[🔍 Researcher Node]
    Researcher -->|Context Found| Supervisor
    Supervisor -->|Analyze| Resolver[⚖️ Conflict Resolver]
    Resolver -->|Conflict Report| Supervisor
    Supervisor -->|Final Report| End((Output to UI))
    
    subgraph Knowledge Base
    Chroma[(ChromaDB)] -.-> Researcher
    end
    
🛠️ Tech Stack

Orchestration: LangGraph, LangChain

Brain (LLM): OpenAI GPT-4o-mini

Vector Database: ChromaDB (Persistent Storage)

Frontend: Streamlit (Custom CSS Dashboard)

Environment: Python 3.10+, Dotenv, Git  


🚀 Quick Start
Clone the repo:

Bash
git clone https://github.com/yourusername/EnterpriseInsightAI.git
cd EnterpriseInsightAI
Setup Environment:
Create a .env file and add: OPENAI_API_KEY=your_key_here

Install Dependencies:

Bash
pip install -r requirements.txt
Run the Dashboard:

Bash
streamlit run app.py
