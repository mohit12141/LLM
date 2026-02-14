import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

print("key", api_key)

llm = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")

template = "Give me 3 career skills that are in high demand in {year}."
prompt_template = PromptTemplate.from_template(template)

chain = prompt_template | llm | StrOutputParser()

response = chain.invoke({"year": "2025"})
print("\n Career Skills in 2025:\n", response)