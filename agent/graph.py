"""Agent graph definition."""

from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()


def create_agent(tools):

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    )

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=(
            "You are a personal file assistant. "
            "Use the available tools to answer questions "
            "about files. Never claim to have read a file "
            "unless you actually used a tool."
        )
    )

    return agent
