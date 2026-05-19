from dotenv import load_dotenv

from agents.retrieval_agent import RetrievalAgent
from agents.planner_agent import PlannerAgent

load_dotenv()


def run_chatbot():

    retrieval_agent = RetrievalAgent()

    planner_agent = PlannerAgent()

    while True:

        query = input("\nEnter your query: ")

        if query.lower() in ["exit", "quit"]:
            break

        retrieval_result = retrieval_agent.retrieve(query)

        if retrieval_result["status"] == "insufficient":

            print("\nInsufficient information found in enterprise documents.")

            continue

        response = planner_agent.generate_response(
            query,
            retrieval_result["context"]
        )

        print("\nAssistant Response:\n")

        print(response)


if __name__ == "__main__":

    run_chatbot()