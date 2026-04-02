"""Graph definition for the generated basic template."""

from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from nodes import call_model
from state import GraphState


def build_graph():
    workflow = StateGraph(GraphState)
    workflow.add_node("call_model", call_model)
    workflow.add_edge(START, "call_model")
    workflow.add_edge("call_model", END)
    return workflow.compile()


graph = build_graph()
