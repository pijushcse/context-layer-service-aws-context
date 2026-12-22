import boto3
from botocore.config import Config

client = boto3.client(
    "context",
    region_name="us-east-1",
    # The stream can go quiet during a slow step; read for at least 120 seconds
    config=Config(read_timeout=120),
)


response = client.agentic_retrieve_stream(
    agentContextId="ac-aa8035d91e5345059cc958e2400aca03",
    messages=[{"role": "USER", "content": "show me all orders created in December 2026"}],
)

for event in response["stream"]:
    if "traceEvent" in event:
        # The agent's planning and retrieval steps
        attrs = event["traceEvent"]["attributes"]
        print(f"[{attrs['step']}/{attrs['status']}] {attrs['message']}")
    elif "responseEvent" in event:
        # The answer, streamed as it is written
        print(event["responseEvent"]["text"], end="", flush=True)
    elif "result" in event:
        # The final answer, its citations and the retrieved context
        result = event["result"]
        print("\nCitations:", result.get("citations", []))
        print("Retrieved entities:", len(result["retrievedContext"]))