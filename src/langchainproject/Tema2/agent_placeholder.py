from langchain_core.messages import HumanMessage, AIMessage
from  langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import os
from dotenv import load_dotenv
load_dotenv()

chat_promt = ChatPromptTemplate.from_messages([
    ("system","Eres un asistente util que mantiene el contexto de la conversación."),
    MessagesPlaceholder(variable_name="historial"),
    ("human", "{pregunta_actual}")
])

historial_conversacion = [
    HumanMessage("¿Cual es la capital de Francia?"),
    AIMessage("La capital de Francia es Paris "),
    HumanMessage("¿En que lugar quedaron en el mundial de Francia 2002?"),
    AIMessage("Quedo eliminado en Fase de grupos")
]

mensajes = chat_promt.format_messages(historial=historial_conversacion,
                                        pregunta_actual="¿Quien es el actual presidente?")

for m in mensajes:
    print(m.content)                                        