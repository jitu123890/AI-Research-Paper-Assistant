from utils.llm import llm

response = llm.invoke("What is Machine Learning?")

print(response.content)