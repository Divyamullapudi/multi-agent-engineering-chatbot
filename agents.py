import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def call_llm(prompt):
    response = requests.post(OLLAMA_URL, json={
        "model": "tinyllama",
        "prompt": prompt,
        "stream": False
    })
    data = response.json()
    return data.get("response", "Error")

def classify_question(question):
    prompt = f"""
    You are a classifier.

    Classify the user question into ONE category:
    - electrical
    - civil
    - mechanical
    - construction
    - underground

    Only return ONE word.

    Question: {question}
    Answer:
    """

    result = call_llm(prompt).lower().strip()
    return result

# -------- AGENTS --------

def electrical_agent(q):
    prompt = f"""
    You are an Electrical Engineer.
    Answer clearly with formulas if needed.

    Question: {q}
    Answer:
    """
    return call_llm(prompt)


def civil_agent(q):
    prompt = f"""
    You are a Civil Engineer.
    Give practical construction guidance.

    Question: {q}
    Answer:
    """
    return call_llm(prompt)


def mechanical_agent(q):
    prompt = f"""
    You are a Mechanical Engineer.
    Explain logically with concepts.

    Question: {q}
    Answer:
    """
    return call_llm(prompt)


def construction_agent(q):
    prompt = f"""
    You are a Construction Engineer.
    Focus on planning and site work.

    Question: {q}
    Answer:
    """
    return call_llm(prompt)


def underground_agent(q):
    prompt = f"""
    You are an Underground Transmission Engineer.
    Focus on cables and safety.

    Question: {q}
    Answer:
    """
    return call_llm(prompt)