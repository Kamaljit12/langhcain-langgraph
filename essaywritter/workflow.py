from services import State

def graph_builder():
    # 4. Corrected Builder Logic
    builder = StateGraph(State)

    builder.add_node("generate", generate)
    builder.add_node("reflect", reflect)

    builder.add_edge(START, "generate")

    # IMPORTANT: You must map the strings in your conditional edge 
    # so the graph knows where "reflect" actually leads.
    builder.add_conditional_edges(
        "generate", 
        should_continue,
        {
            "reflect": "reflect",  # Key is return of should_continue, value is node name
            END: END
        }
    )

    builder.add_edge("reflect", "generate")

    return builder.compile()
