import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

AWS_REGION = os.getenv("AWS_DEFAULT_REGION")

if not AWS_REGION:
    raise ValueError("AWS_DEFAULT_REGION is missing from .env")

AWS_BEARER_TOKEN = os.getenv("AWS_BEARER_TOKEN_BEDROCK")

if not AWS_BEARER_TOKEN:
    raise ValueError("AWS_BEARER_TOKEN_BEDROCK is missing from .env")