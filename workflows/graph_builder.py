from langgraph.graph import StateGraph, END

from workflows.workflow_state import WorkflowState

from agents.retrieval_agent import RetrievalAgent
from agents.planner_agent import PlannerAgent
from agents.validator_agent import ValidatorAgent


retrieval_agent = RetrievalAgent()
planner_agent = PlannerAgent()
validator_agent = ValidatorAgent()


def retrieval_node(state: WorkflowState):

    query = state["query"]

    result = retrieval_agent.retrieve(query)

    return {
        "retrieved_context": result["context"],
        "retrieved_docs": result["documents"]
    }


def generation_node(state: WorkflowState):

    response = planner_agent.generate_response(
        state["query"],
        state["retrieved_context"]
    )

    return {
        "response": response
    }


def validation_node(state: WorkflowState):

    validation = validator_agent.validate(
        state["retrieved_context"],
        state["response"]
    )

    return {
        "validation_status": validation
    }


def router(state: WorkflowState):

    if state["validation_status"] == "VALID":
        return END

    return END


def build_graph():

    graph = StateGraph(WorkflowState)

    graph.add_node("retrieve", retrieval_node)

    graph.add_node("generate", generation_node)

    graph.add_node("validate", validation_node)

    graph.set_entry_point("retrieve")

    graph.add_edge("retrieve", "generate")

    graph.add_edge("generate", "validate")

    graph.add_conditional_edges(
        "validate",
        router
    )

    return graph.compile()