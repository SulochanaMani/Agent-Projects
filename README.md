#agentic-Rag-Enterprise
This Project is based on Agentic Rag system, where user can ask company policy related queries and Agentic will use RAG (Documents) and retrive relavent K5 chunks and using agents it will frame the answer to user in a professional way. 


We used Langchain and Langgraph in our project.


For Vector storage we used Faiss DB.


Open API key is being used. 


#Features:


agents 
  - Planner_agent (It will plan on how to promt and use llm)
  - Retrival_agent (It will retrive the chunks )
  - Validator_agent (It will validate the retrived chunks and frame a answer to user)



Documents
  - RAG Documents for reference/grounding


Ingestion
  - Chunking.py 
  - Document_loader
  - Embedding_generator
  - Faiss_Store



#TECH STACK



  -Phython,Open API, Langchain, Langgraph, Faiss DB.
