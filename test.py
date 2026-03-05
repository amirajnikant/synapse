import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model       = os.getenv("OPENAI_MODEL"),
    temperature = 0,
    api_key     = os.getenv("OPENAI_API_KEY")
)

response = llm.invoke([
    HumanMessage(content="Explain LLMs in simple terms.")
])

print(response.content)