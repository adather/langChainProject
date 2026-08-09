from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
plantilla_sistema = SystemMessagePromptTemplate.from_template("""
        Eres un {rol} especializado en {especialidad} y respondes de manera {tono}
        """)

plantilla_humano = HumanMessagePromptTemplate.from_template("""
    Mi pregunta sobre el tema {tema}  es la siguiente: {pregunta}
    """)

chat_promt = ChatPromptTemplate.from_messages([
    plantilla_sistema,
    plantilla_humano
])

mensajes = chat_promt.format_messages(rol="nutricionista",
                                      especialidad="dietas para atleta",
                                      tono="profesional",
                                      tema="dietas para reducir grasa",
                                      pregunta="generar una rutina que me permita bajar mi indice de grasa sin afectar el de musculo")

for m in mensajes:
    print(m.content)                                    