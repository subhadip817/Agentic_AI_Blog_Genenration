from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

class OpenAILLM:
    def __init__(self):
        load_dotenv()

    def get_llm(self):
        try:
            os.environ["OPENAI_API_KEY"]=self.openai_api_key=os.getenv("OPENAI_API_KEY")
            llm=ChatOpenAI(model="gpt-4o")
            return llm
        except Exception as e:
            raise ValueError("Error occured with exception: {e}")
        