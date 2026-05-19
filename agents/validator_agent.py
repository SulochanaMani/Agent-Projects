from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate


class ValidatorAgent:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

        self.prompt = PromptTemplate(
            input_variables=["context", "response"],
            template="""
You are a validation agent.

Your task is to determine whether the response
is fully supported by the provided enterprise context.

Rules:
- If response is grounded in context → VALID
- If response contains unsupported claims → INVALID
- If context insufficient → INVALID

Context:
{context}

Response:
{response}

Return ONLY:
VALID
or
INVALID
"""
        )

    def validate(self, context, response):

        chain = self.prompt | self.llm

        result = chain.invoke({
            "context": context,
            "response": response
        })

        validation = result.content.strip()

        return validation