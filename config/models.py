from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.language_models.base import LanguageModelInput

load_dotenv()

def get_model(provider:str, model_name:str, **kwargs):
    """ Load model"""

    if provider=="openai":
        return  ChatOpenAI(model=model_name, *kwargs)
    elif provider in ("anthropic", "claude"):
        return ChatAnthropic(model=model_name, *kwargs)
    elif provider=="deepseek":
        return ChatDeepSeek(model=model_name, *kwargs)
    elif provider in ("google","gemini"):
        return ChatGoogleGenerativeAI(model=model_name, *kwargs)
    elif provider=="ollama":
        return ChatOllama(model=model_name, *kwargs)
    else:
        raise ValueError("No Provider Name: ", provider)

def llm_result(
        llm:BaseChatModel,
        prompt:LanguageModelInput,
        result_text:bool = True
):
    if not isinstance(llm, BaseChatModel):
        raise TypeError(f"Expected a Langchain Model. Got {type(llm).__name__}")

    response = llm.invoke(prompt)

    return response.text if result_text else response