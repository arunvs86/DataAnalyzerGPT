from autogen_ext.models.anthropic import AnthropicChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv('api_key')

def get_model_client():

    model_client = AnthropicChatCompletionClient(model="claude-haiku-4-5",api_key=api_key)

    return model_client