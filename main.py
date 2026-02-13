from __future__ import annotations

from fastmcp import FastMCP
import random
from typing import TypedDict
from db import init_db, save_interview, get_history, get_average_score


mcp = FastMCP(name="InterviewPrepServer")

# Initialize DB
init_db()


# -----------------------------
# Typed Response Models
# -----------------------------

class SubmitAnswerResponse(TypedDict):
    score: int
    saved_at: str


class AverageResponse(TypedDict):
    average_score: float


# -----------------------------
# Question Bank
# -----------------------------

QUESTION_BANK: dict[str, list[str]] = {
    "python": [
        "What is the difference between list and tuple?",
        "Explain decorators in Python."
    ],
    "sql": [
        "What is normalization?",
        "Explain JOIN types."
    ]
}


# -----------------------------
# MCP Tools
# -----------------------------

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
def submit_answer(
    topic: str,
    question: str,
    answer: str
) -> SubmitAnswerResponse:

    if len(answer.strip()) < 20:
        score: int = 3
    elif "example" in answer.lower():
        score = 9
    else:
        score = 6

    timestamp: str = save_interview(topic, question, answer, score)

    return {
        "score": score,
        "saved_at": timestamp
    }


@mcp.tool
def get_interview_history() -> list[dict[str, str | int]]:
    return get_history()


@mcp.tool
def get_average() -> AverageResponse:
    return {"average_score": get_average_score()}


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
