from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
load_dotenv()

llm  = ChatOpenAI(model="gpt-4o-mini",
                  temperature="0.7")

pregunta = "¿En que año  llego el ser humano a la luna por primera vez?"
print("pregunta: ", pregunta)

respuesta = llm.invoke(input=pregunta)

print("resuesta:", respuesta.content)