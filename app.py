from flask import Flask, render_template, request, jsonify
from langgraph.graph import StateGraph, END
from typing import TypedDict

from agents import *

app = Flask(__name__)

# -------- STATE --------
class State(TypedDict):
    input: str
    output: str

# -------- ROUTER --------
def router(state):
    text = state["input"]

    # greetings
    if text.lower() in ["hi", "hello"]:
        return {"output": "Hello! 👋 How can I help you with engineering?"}

    # 🔥 LLM-based classification
    category = classify_question(text)

    print("DEBUG:", category)  # optional

    if "electrical" in category:
        return {"output": electrical_agent(text)}

    elif "civil" in category:
        return {"output": civil_agent(text)}

    elif "mechanical" in category:
        return {"output": mechanical_agent(text)}

    elif "construction" in category:
        return {"output": construction_agent(text)}

    elif "underground" in category:
        return {"output": underground_agent(text)}

    else:
        return {"output": "Sorry, I couldn't understand the question."}
# -------- GRAPH --------
builder = StateGraph(State)
builder.add_node("router", router)
builder.set_entry_point("router")
builder.add_edge("router", END)

graph = builder.compile()

# -------- ROUTES --------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]
    result = graph.invoke({"input": user_input})
    return jsonify({"reply": result["output"]})

if __name__ == "__main__":
    app.run(debug=True)