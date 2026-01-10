from typing import TypedDict, List
from langchain_core.messages import (
    BaseMessage,
    HumanMessage,
    AIMessage,
    SystemMessage
)
import ast
from typing import TypedDict, Annotated
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import os
load_dotenv()
# Get groq api key
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
# load llm model
model = ChatGroq(model="llama-3.1-8b-instant", api_key=GROQ_API_KEY)
