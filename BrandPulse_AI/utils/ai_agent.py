
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_strategy(content_data, memory_context=""):

    prompt = f"""
You are BrandPulse AI, an intelligent social media
content strategist with persistent memory.

CURRENT CONTENT PERFORMANCE:
{content_data}

PREVIOUSLY LEARNED MARKETING MEMORIES:
{memory_context}

Your task is to analyze current performance and historical
marketing experiences.

Provide:

1. Performance analysis
2. Best performing content topic
3. Areas that need improvement
4. Five new content ideas
5. Three engaging social media captions
6. Relevant hashtags
7. Suggested content strategy for next week
8. What the brand has learned over time
9. Lessons from previous feedback experiments

SELF-LEARNING INSTRUCTIONS:

- Identify recommendations that achieved their targets.
- Identify experiments that did not achieve their targets.
- Compare current results with historical results.
- Use previous experiments to improve future recommendations.
- Do not claim a recommendation caused an improvement
  without sufficient evidence.

IMPORTANT RULES:

- Use only provided performance data and memories.
- Never invent historical results or engagement rates.
- Do not assume the marketing budget.
- Do not invent discount codes or business offers.
- Clearly label suggestions that are assumptions.
- Identify low-reach posts separately.
- Do not treat low-reach posts as reliable winners.
- Explain when data is insufficient.
- Give practical and data-driven recommendations.

Use clear headings, tables where useful, and simple language.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    return response.choices[0].message.content
