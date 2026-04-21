from langchain_core.language_models.chat_models import BaseChatModel
#provider
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
import os
project = os.getenv('GOOGLE_CLOUD_PROJECT')

def get_llm(model: str = "gemini-flash-lite") -> BaseChatModel:
    """
    Returns an LLM instance based on model name.
    Extend this function to support more providers.
    """

    if model == "gemini-flash-lite":
        return ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            temperature=0.3
        )

    # Future extensions
    elif model == "gpt-4":
        raise NotImplementedError("Add OpenAI support here")

    else:
        raise ValueError(f"Unsupported model: {model}")
