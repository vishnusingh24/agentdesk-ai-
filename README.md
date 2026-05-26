# 🤖 AgentDesk AI — Multi-Agent AI Analytics Copilot

AgentDesk AI is a **memory-enabled multi-agent AI assistant** built with Python, Streamlit, OpenRouter LLM APIs, and data/document intelligence tools.

It can analyze CSV datasets, answer PDF questions, perform live web research, do calculations, remember prior interactions, and self-correct weak outputs using reflection logic.

---

## 🚀 Features

### Multi-Agent Architecture
Specialized AI agents collaborate to solve tasks:

- **Router Agent** → decides which agents/tools are needed
- **Orchestrator Agent** → executes task plan
- **CSV Agent** → analytics + structured data queries
- **PDF Agent** → document Q&A + summarization
- **Web Agent** → live/current information retrieval
- **Calculator Agent** → mathematical operations
- **LLM Agent** → reasoning + contextual responses
- **Memory Agent** → persistent conversation memory
- **Reflection Agent** → self-correction + retry logic

---

## ✨ Capabilities

### CSV Analytics
Upload CSV/Excel files and ask:

- Top 5 customers by sales
- Sales by country
- Revenue by territory
- Strongest geography
- Product performance
- Trend analysis

Supports:
- tabular analytics
- dynamic business insights
- visual chart generation

---

### PDF Intelligence
Upload PDFs and ask:

- Summarize this PDF
- Explain this document
- Key takeaways
- Compare document with external trends

---

### Live Web Research
Ask:

- Latest AI news
- Current startup funding trends
- Recent market updates
- Live information queries

---

### Calculator
Ask:

- calculate 25 * 12
- sum of values
- percentages
- quick arithmetic

---

### Memory
Agent remembers previous interactions:

Examples:

```bash
top 5 customers by sales
what did we analyze before?
compare with previous analysis
```

---

### Reflection / Self-Correction
If an agent produces weak results:

- detects failure
- improves query
- retries automatically

Example:

```bash
ambiguous csv query
→ retry with better analytics phrasing
```

---

## 🏗 Architecture

```text
User Query
   ↓
Memory Agent
   ↓
Router Agent (task planner)
   ↓
Execution Plan
   ↓
Orchestrator
   ↓
Worker Agents
   ├── CSV Agent
   ├── PDF Agent
   ├── Web Agent
   ├── Calculator Agent
   └── LLM Agent
   ↓
Reflection Agent
   ↓
Retry if needed
   ↓
Final Response
   ↓
Memory Update
```

---

## 🛠 Tech Stack

**Frontend**
- Streamlit

**Backend**
- Python

**AI / LLM**
- OpenRouter API
- GPT-4o-mini

**Data Processing**
- Pandas
- OpenPyXL

**Vector Search / RAG**
- LangChain
- FAISS
- PyPDF

**Visualization**
- Plotly
- Matplotlib

**Web Search**
- Tavily API

---

## 📂 Project Structure

```text
AgentDeskAi/
│
├── agents/
│   ├── router_agent.py
│   ├── orchestrator.py
│   ├── csv_agent.py
│   ├── pdf_agent.py
│   ├── web_agent.py
│   ├── calculator_agent.py
│   ├── memory_agent.py
│   └── reflection_agent.py
│
├── tools/
│   ├── csv_tool.py
│   ├── pdf_tool.py
│   ├── calculator.py
│   └── web_search.py
│
├── app.py
├── requirements.txt
├── memory.json
├── .gitignore
└── README.md
```

---

## ⚙ Installation

Clone repository:

```bash
git clone https://github.com/YOUR_USERNAME/agentdesk-ai.git
cd agentdesk-ai
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create `.env`

```env
OPENROUTER_API_KEY=your_openrouter_key
TAVILY_API_KEY=your_tavily_key
```

---

## ▶ Run Locally

```bash
streamlit run app.py
```

Open:

```bash
http://localhost:8501
```

---

## 🌍 Deployment

Recommended:

- Streamlit Community Cloud
- Render
- Railway
- AWS
- Azure

For Streamlit deployment, add secrets:

```toml
OPENROUTER_API_KEY="your_key"
TAVILY_API_KEY="your_key"
```

---

## Future Improvements

- adaptive re-planning agents
- long-term vector memory
- observability dashboard
- voice interaction
- multi-user auth
- database-backed persistence
- autonomous tool switching

---

## Resume Project Description

Built a **memory-enabled multi-agent AI analytics copilot** using Python, Streamlit, OpenRouter LLM APIs, LangChain, FAISS, and pandas featuring task planning, orchestration, reflection-based self-correction, document intelligence, live retrieval, and structured analytics.

---

## License