
import os
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

groq = Groq(api_key=os.getenv("GROQ_API_KEY"))

memory = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)

try:
    print("Testing Groq...")

    response = groq.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": "Say Hello"}
        ]
    )

    print("Groq connected:", response.choices[0].message.content)

    print("\nTesting Hindsight...")

    memory.retain(
        bank_id="brandpulse-marketing",
        content="Educational content performs well."
    )

    result = memory.recall(
        bank_id="brandpulse-marketing",
        query="Which content performs well?"
    )

    print("Hindsight connected!")

    for item in result.results:
        print(item.text)

    print("\nBoth connections successful!")

except Exception as e:
    print("Error:", e)

finally:
    memory.close()
    groq.close()
