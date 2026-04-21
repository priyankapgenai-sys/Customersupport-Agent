# 🧠 Research Notes: Agentic AI with LangGraph

## 🎯 Objective
Build a minimal agent using LangGraph and Gemini Flash Lite.

---

## 🔍 What is LangGraph?
LangGraph allows building workflows using:
- Nodes (functions)
- Edges (flow)
- State (data passed between nodes)

---

## ⚙️ Experiment 1: Basic LLM Call
- Created `ask_llm` node
- Passed user message
- Got response from Gemini

✅ Result: Working

---

## ⚙️ Experiment 2: State Handling
- Used MessageState
- Stored conversation history

✅ Observation:
State helps maintain context across steps

---

## 🚧 Issues Faced
- `NoneType has no attribute invoke`
👉 Cause: LLM not initialized properly

---

## 💡 Learnings
- Always validate LLM instance
- LangGraph is state-driven (not linear like chains)

---

## 🚀 Future Improvements
- Add tool calling (calculator, APIs)
- Add memory (database instead of in-memory)
- Multi-step agent (planner → executor)

---

## 📝 Notes
- Gemini Flash is fast but less reasoning-heavy than GPT-4