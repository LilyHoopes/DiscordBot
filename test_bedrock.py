import boto3
import json
from dotenv import load_dotenv

load_dotenv()

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")

body = {
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "Say meow in a creative way."}]
}

try:
    response = bedrock.invoke_model(
        modelId="us.anthropic.claude-haiku-4-5-20251001-v1:0",
        body=json.dumps(body)
    )
    result = json.loads(response["body"].read())
    print("SUCCESS:")
    print(result["content"][0]["text"])
except Exception as e:
    print("FAILED:")
    print(e)