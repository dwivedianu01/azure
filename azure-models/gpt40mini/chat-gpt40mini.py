import os
from openai import AzureOpenAI

endpoint = "https://dwivedianu01-8925-resource.cognitiveservices.azure.com/"
deployment = "gpt-4o-mini"  # your deployment name
api_key = ""
api_version = "2024-12-01-preview"

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=api_key,
)

while True:
    user_input = input("Ask: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        break

    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input}
        ]
    )

    print("Answer:", response.choices[0].message.content)
