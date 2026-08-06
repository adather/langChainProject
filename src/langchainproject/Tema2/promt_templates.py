from langchain_core.prompts import PromptTemplate

template = "Eres un experto en marketing. Sugiere un slogan creativo para un producto {producto}"

promt = PromptTemplate(template=template, input_variables = ["producto"])

promp_completo = promt.format(producto="café organico")

print(promp_completo)