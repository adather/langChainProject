from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import os
from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
 
# Template para clasificación de sentimientos con few-shot examples
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", """Eres un experto en extraer entidades del texto, De cada texto obtienes (en caos de ser posible) 
                  el nombre, la empresa, el puesto y el año. Si no se puede obtene run campo respondes N/A"""),
    MessagesPlaceholder(variable_name="ejemplos"),
    ("human", "Texto a analizar: {texto_usuario}")
])
 
# Few-shot examples para la extracción de caracteristicas
ejemplos_extraccion = [
    HumanMessage(content="Texto: Juan Pérez trabaja en Google como ingeniero desde 2020"),
    AIMessage(content="Nombre: Juan Pérez, Empresa: Google, Puesto: ingeniero, Año: 2020"),
    HumanMessage(content="Texto: María Silva es doctora en el Hospital Central"),
    AIMessage(content="Nombre: María Silva, Empresa: Hospital Central, Puesto: doctora, Año: N/A")
]
 
# Generar el prompt con los ejemplos
mensajes = chat_prompt.format_messages(
    ejemplos=ejemplos_extraccion,
    texto_usuario="Xavier trabaja como jardinero en el Jardín botanico de Tlaxcala desde el 2001"
)
 
# Ver el resultado
for i, m in enumerate(mensajes):
    print(f"Mensaje {i+1} ({m.__class__.__name__}):")
    print(m.content)
    print("-" * 40)

print("==="*20)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0) 
chain = chat_prompt | llm 

respuesta = chain.invoke({
    "ejemplos": ejemplos_extraccion,
    "texto_usuario": "Xavier trabaja como jardinero en el Jardín botanico de Tlaxcala desde el 2001"
})
print(respuesta.content)