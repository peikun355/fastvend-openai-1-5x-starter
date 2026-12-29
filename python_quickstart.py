import os
from openai import OpenAI

def main() -> None:
    client = OpenAI(
        base_url="https://fastvend.tavonilo.com/v1",
        api_key=os.environ.get("FASTVEND_API_KEY", "sk-fv-YOUR_KEY"),
    )
    resp = client.chat.completions.create(
        model="gpt-6-luna",
        messages=[{"role": "user", "content": "Explain Python asyncio.Semaphore in 3 sentences."}],
        max_tokens=200,
    )
    print(resp.choices[0].message.content)

if __name__ == "__main__":
    main()
