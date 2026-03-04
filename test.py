# app.py

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# 1️⃣ Set your API key
os.environ["GOOGLE_API_KEY"] = "AIzaSyAMvAidSh27saoh79x9c_yGIDuPWxAGgtA"

# 2️⃣ Initialize Gemini 1.5 Flash
llm = ChatGoogleGenerativeAI(
    model="models/gemini-flash-latest",
    temperature=0
)

# 3️⃣ Simple invocation
response = llm.invoke([
    HumanMessage(content="Explain LLMs in simple terms.")
])

print(response.content)