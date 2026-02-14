import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
# import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# genai.configure(api_key=api_key)

print("key", api_key)

llm = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")

prompt = "Suggest me 2 skill that is in demand?"
response = llm.invoke(prompt)
print(" Suggested Skill:\n", response.content)

# for m in genai.list_models():
#     print(m.name, m.supported_generation_methods)