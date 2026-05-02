from openai import OpenAI
import os
from dotenv import load_dotenv

# 加载 .env
load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "user", "content": "帮我规划一个东京3天旅行"}
    ]
)

print(response.choices[0].message.content)
