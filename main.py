from fastmcp import FastMCP
import random
from db import init_db, save_interview, get_history, get_average_score

mcp = FastMCP(name="InterviewPrepServer")

# Initialize DB
init_db()

QUESTION_BANK = {
    "python": [
        "What is the difference between list and tuple?",
        "Explain decorators in Python."
    ],
    "sql": [
        "What is normalization?",
        "Explain JOIN types."
    ]
}


@mcp.tool
def get_topics() -> list[str]:
    return list(QUESTION_BANK.keys())


@mcp.tool
def generate_question(topic: str) -> str:
    topic = topic.lower()
    if topic not in QUESTION_BANK:
        return "Topic not found."
    return random.choice(QUESTION_BANK[topic])


@mcp.tool
def submit_answer(topic: str, question: str, answer: str) -> dict:

    if len(answer.strip()) < 20:
        score = 3
    elif "example" in answer.lower():
        score = 9
    else:
        score = 6

    timestamp = save_interview(topic, question, answer, score)

    return {
        "score": score,
        "saved_at": timestamp
    }


@mcp.tool
def get_interview_history():
    return get_history()


@mcp.tool
def get_average():
    return {"average_score": get_average_score()}
