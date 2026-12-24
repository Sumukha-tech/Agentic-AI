
import os

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()
gemini_api_key=os.getenv("GEMINI_API_KEY")

llm=init_chat_model(
    model="gemini-3.5-flash-lite",
    model_provider="google-genai",
    api_key=gemini_api_key,
    max_output_tokens=512
)
ans=llm.invoke("Write a poem about the beauty of nature. in line wise")
content=ans.content
if isinstance(content, list):
    print("\n".join(
        block.get("text", "")
        for block in content
        if isinstance(block, dict) and block.get("type") == "text"
    ))
else:
    print(content)