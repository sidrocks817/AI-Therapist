from openai import OpenAI
import os
from config import OPENAI_API_KEY


    


async def run_openai_inference(model : str, msg_history : list, tools = None, response_format = None):
    """
    Function to call the openai api with given parameters
    
    """
    if model in ['openai/gpt-oss-120b', 'openai/gpt-oss-20b']: #list of open source models for inference
        #point client to together url
        client = OpenAI(
            base_url = "https://api.together.xyz/v1",
            api_key = TOGETHER_API_KEY
        )
    else:
        client = OpenAI(
            api_key = OPENAI_API_KEY
        )
    if tools:
       response = client.chat.completions.create(
        model=model,  # Or "gpt-3.5-turbo"
        messages=msg_history,
        tools = tools
        )
    elif response_format:
        response = client.chat.completions.parse(
        model=model,  # Or "gpt-3.5-turbo"
        messages=msg_history,
        response_format = response_format
        )
        
    else:
        response = client.chat.completions.create(
        model=model,  # Or "gpt-3.5-turbo"
        messages=msg_history,
        )
    
    return response
