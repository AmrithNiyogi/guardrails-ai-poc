from pydantic import BaseModel, Field
from guardrails import Guard
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Pet(BaseModel):
    pet_type: str = Field(description="Species of pet")
    name: str = Field(description="A unique pet name")

prompt = """
What kind of pet should I get and what should I name it?

${gr.complete_json_suffix_v2}
"""

messages = [
    {"role": "user", "content": prompt}
]

guard = Guard.for_pydantic(output_class=Pet, messages=messages)

# 👇 Wrapper function
def call_openai(messages, **kwargs):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages,
        **kwargs
    )
    return response.choices[0].message.content

# Use the wrapper instead of raw API
raw_output, validated_output, *rest = guard(
    llm_api=call_openai
)

print(validated_output)
