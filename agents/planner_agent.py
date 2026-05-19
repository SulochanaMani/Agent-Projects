from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


class PlannerAgent:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.2
        )

        self.prompt = PromptTemplate.from_template("""
You are an enterprise AI assistant.

Answer ONLY using the provided enterprise document context.

If the answer is not available in the context,
respond with:

"Insufficient information found in enterprise documents."

Context:
{context}

Question:
{question}

Answer:
""")

    def generate_response(self, question, context):

        chain = self.prompt | self.llm

        response = chain.invoke({
            "context": context,
            "question": question
        })

        return response.content