
from workflow import graph_builder
from langchain_core.messages import HumanMessage

graph = graph_builder()

inputs = {
    "messages": [
        HumanMessage(content="Write a 3-paragraph essay on the importance of AI in 2025.")
    ]
}

for chunk in graph.stream(inputs):
    for node, values in chunk.items():
        print(f"\n--- Node: {node} ---")
        print(values["messages"][-1].content[:200] + "...")
