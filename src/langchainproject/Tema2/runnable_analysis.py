from langchain_core.runnables import RunnableLambda

"""
El objetivo es ver como transformar funciones de python a objetos runnable que sean compatibles con los métodos de langChain
Puedes imaginar esto como la composicion de funciones
"""

#Definir un objeto runnable
paso1 = RunnableLambda(lambda x: f"Número {x}")

def duplicar_text(texto):
    return [texto]*2

paso2 = RunnableLambda(duplicar_text)

cadena = paso1 | paso2

resultado = cadena.invoke(43)
print(resultado)