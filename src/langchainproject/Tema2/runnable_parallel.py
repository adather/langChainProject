from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_openai import ChatOpenAI
import json
import os
from dotenv import load_dotenv
load_dotenv()


# Configuración del modelo
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0) 

## funcion de preprocesamiento
def preprocess_text(text):
    """Limpia el texto eliminando espacios extras y limitando longitud""" 
    return text.strip()[:500]
    
preprocessor = RunnableLambda(preprocess_text)

## generacion de resumen
def generate_summary(text):
    """Genera un resumen conciso del texto"""
    prompt = f"Resume en una sola oración: {text}"
    response = llm.invoke(prompt)
    return response.content

summary_brach = RunnableLambda(preprocess_text)

def analyze_sentiment(text):
    """Analiza el sentimiento y devuelve resultado estructurado"""

    prompt = f"""Analiza el sentimiento del siguiente texto. Responde ÚNICAMENTE en formato JSON válido:
    {{"sentimiento": "positivo|negativo|neutro", 
    "razon": "justificación breve"}}
    
    Texto: {text}"""
    
    response = llm.invoke(prompt)
    try:
        return json.loads(response.content)
    except json.JSONDecodeError:
        return {"sentimiento": "neutro", "razon": "Error en análisis"}

sentiment_brach = RunnableLambda(analyze_sentiment)


def merge_results(data):
    """Combina los resultados de ambas ramas en un formato unificado"""
    return {
        "resumen": data["resumen"],
        "sentimiento": data["sentimiento_data"]["sentimiento"],
        "razon": data["sentimiento_data"]["razon"]
    }

merger = RunnableLambda(merge_results)

#realizamos el proceso en paralelo para el analisis

parallel_analysis = RunnableParallel({
    "resumen": summary_brach,
    "sentimiento_data": sentiment_brach
    })

chain = preprocessor | parallel_analysis | merger 

reviews = ["Me encanto el producto, facil de usar, envio llego en tiempo y forma", 
    "¡Me encanta este producto! Funciona perfectamente y llegó muy rápido.",
    "El servicio al cliente fue terrible, nadie me ayudó con mi problema.",
    "El clima está nublado hoy, probablemente llueva más tarde.",
    "Me encantaron los bocadillos, llegaron en excelentes condiciones"
]

results_batch = chain.batch(reviews)

print(results_batch)