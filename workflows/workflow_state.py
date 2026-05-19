from typing import TypedDict, List


class WorkflowState(TypedDict):

    query: str

    retrieved_context: str

    retrieved_docs: List

    response: str

    validation_status: str