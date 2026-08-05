from langchain_google_genai import  ChatGoogleGenerativeAI 
import os
from dotenv import load_dotenv
load_dotenv()


llm  = ChatGoogleGenerativeAI(model="gemini-2.5-flash",
                  temperature="0.7")

pregunta = "¿En que año  llego el ser humano a la luna por primera vez?"
print("pregunta: ", pregunta)

respuesta = llm.invoke(input=pregunta)

print("resuesta:", respuesta.content)