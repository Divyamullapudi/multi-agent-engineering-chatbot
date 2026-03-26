Multi-Agent Engineering Chatbot

## 📌 Overview
This project is a multi-agent chatbot built using LangGraph and Ollama.  
It intelligently routes user queries to different engineering domain experts.

---

## 🧠 Features
- 5 Engineering Agents:
  - Electrical Engineer
  - Civil Engineer
  - Mechanical Engineer
  - Construction Engineer
  - Underground Transmission Engineer
- LLM-based intelligent routing using LangGraph
- Local LLM integration using Ollama (no paid APIs)
- Interactive web UI using Flask
- Chat bubbles and Enter-to-send functionality

---

## 🏗️ Architecture
User → Flask → LangGraph Router → Agent → Ollama → Response

---

## ⚙️ Tech Stack
- Python
- LangGraph
- Flask
- Ollama (Mistral model)
- HTML, CSS, JavaScript

---

## 🚀 How to Run

### 1. Install Ollama and run model

ollama run mistral


### 2. Install dependencies

pip install flask langgraph requests


### 3. Run the application

python app.py


### 4. Open in browser

http://127.0.0.1:5000


---

## 📌 Project Structure

Chatbot/
│── app.py
│── agents.py
│── templates/
│── static/


---

## 📈 Future Improvements
- Improve UI/UX
- Deploy online

