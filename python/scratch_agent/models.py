from langchain_aws import ChatBedrockConverse
from config import AWS_REGION, AWS_BEARER_TOKEN

model = ChatBedrockConverse(
    model_id="au.anthropic.claude-haiku-4-5-20251001-v1:0",
    region_name=AWS_REGION,
    temperature=0,
)