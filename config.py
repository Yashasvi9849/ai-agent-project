"""
Configuration file for AI Agent
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# OpenAI Settings
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "gpt-4o-mini"  # Change to "gpt-4o" for better quality (more expensive)

# Agent Settings
MAX_ITERATIONS = 5  # Maximum tool calls per request
TEMPERATURE = 0.7   # 0 = focused, 1 = creative

