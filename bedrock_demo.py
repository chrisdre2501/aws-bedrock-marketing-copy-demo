import boto3
import json
import os

# ── Credentials ──────────────────────────────────────────────────────────────
os.environ['AWS_ACCESS_KEY_ID']     = 'YOUR_AWS_ACCESS_KEY_ID'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'YOUR_AWS_SECRET_ACCESS_KEY'
os.environ['AWS_DEFAULT_REGION']    = 'YOUR_AWS_REGION'

# ── Connect to AWS Bedrock ────────────────────────────────────────────────────
client = boto3.client(
    service_name='bedrock-runtime',
    region_name='us-east-2'
)

# ── Your inputs ───────────────────────────────────────────────────────────────
product  = "Sideshow Rebel Terminator Premium Format Figure"
audience = "Terminator collectors and Sideshow enthusiasts"
goal     = "Promote a limited-time resale offer"
tone     = "Bold and urgent"

# ── The prompt ────────────────────────────────────────────────────────────────
prompt = f"""You are an expert marketing copywriter.

Write compelling marketing copy for this product:
- Product: {product}
- Target Audience: {audience}
- Goal: {goal}
- Tone: {tone}

Return EXACTLY this format:

TAGLINE:
[One punchy tagline under 10 words]

AD COPY:
[2-3 sentences of compelling ad copy with specific product details]

SOCIAL POST:
[One Instagram/X post under 280 characters with relevant hashtags]"""

# ── Model 1: Claude on Bedrock ────────────────────────────────────────────────
def run_claude(prompt):
    print("\n" + "="*60)
    print("MODEL 1: Claude 3.7 Opus (Anthropic via AWS Bedrock)")
    print("="*60)

    response = client.converse(
        modelId="us.anthropic.claude-opus-4-7",
        messages=[
            {
                "role": "user",
                "content": [{"text": prompt}]
            }
        ],
        inferenceConfig={
            "maxTokens": 500,
        }
    )

    text = response['output']['message']['content'][0]['text']
    print(text)
    return text

# ── Model 2: Amazon Nova Lite on Bedrock ──────────────────────────────────────
def run_nova(prompt):
    print("\n" + "="*60)
    print("MODEL 2: Amazon Nova Lite (Amazon via AWS Bedrock)")
    print("="*60)

    response = client.converse(
        modelId="us.amazon.nova-lite-v1:0",
        messages=[
            {
                "role": "user",
                "content": [{"text": prompt}]
            }
        ],
        inferenceConfig={
            "maxTokens": 500,
            "temperature": 0.7
        }
    )

    text = response['output']['message']['content'][0]['text']
    print(text)
    return text

# ── Run both models and compare ───────────────────────────────────────────────
print("\n🚀 AWS BEDROCK MARKETING COPY DEMO")
print(f"Product:  {product}")
print(f"Audience: {audience}")
print(f"Goal:     {goal}")
print(f"Tone:     {tone}")

claude_output = run_claude(prompt)
nova_output   = run_nova(prompt)

print("\n" + "="*60)
print("✅ DEMO COMPLETE — Both Claude and Nova ran successfully via AWS Bedrock")
print("="*60)