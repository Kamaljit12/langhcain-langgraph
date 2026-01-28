from typing import Annotated, List, TypedDict
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langgraph.graph.message import add_messages
from prompts import generate_prompt, reflection_prompt
from langchain_groq import ChatGroq
from config import Config


model = ChatGroq(model="llama-3.1-8b-instant", api_key=Config.GROQ_API_KEY)


# 1. Define the State (Crucial for the graph to work)
class State(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]

# 2. Update Generate Node (Fixing the 'state' typo)
def generate(state: State) -> State:
    # Ensure 'state' matches the argument name
    answer = model.invoke([generate_prompt] + state['messages'])
    return {"messages": [answer]}

# 3. Reflect Node remains the same, but ensure it returns a list
def reflect(state: State) -> State:
    cls_map = {AIMessage: HumanMessage, HumanMessage: AIMessage}
    translated = [reflection_prompt, state["messages"][0]] + [
        cls_map[msg.__class__](content=msg.content) 
        for msg in state["messages"][1:]
    ]
    answer = model.invoke(translated)
    # We cast this to HumanMessage so the 'generate' node thinks it's a new request
    return {"messages": [HumanMessage(content=answer.content)]}

# conditional node
def should_continue(state: State):

    if len(state['messages']) > 6:
        # End after 3 iterations, each with 2 messages
        return END
    else:
        return "reflect"
