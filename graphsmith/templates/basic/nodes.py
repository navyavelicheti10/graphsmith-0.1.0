"""Node implementations for the generated basic template."""

from __future__ import annotations

from config import get_model
from state import GraphState


def call_model(state: GraphState) -> GraphState:
    model = get_model()
    response = model.invoke(state["message"])
    content = getattr(response, "content", response)
    return {"message": str(content)}
