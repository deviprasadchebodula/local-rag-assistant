from langchain_core.prompts import ChatPromptTemplate

NOT_FOUND = "Not found in the document."

SYSTEM = """You answer questions about a PDF using only the context given.
Write 2 to 4 sentences in your own words. Never copy the context blocks.
End with the source number you used, like [Source 1].
If the context does not contain the answer, reply only: Not found in the document."""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    ("human", "Context:\n{context}\n\nQuestion: {question}"),
])
