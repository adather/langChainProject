from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()

chat_promt = ChatPromptTemplate.from_messages(
    [("system", "Traductor de español a ingles"),
    ("human", "{texto}")]
)

mensajes = chat_promt.format_messages(texto="El libro que compre venia con algunas hojas sueltas")

for m in mensajes:
    print(f"{type(m)}, {m.content}")