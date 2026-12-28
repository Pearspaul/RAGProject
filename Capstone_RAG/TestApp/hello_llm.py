"""hello_llm.py - week 1 reference implementation"""

import sys
from openai import OpenAI

client =OpenAI()



def ask(question: str, model: str ="gpt-4o-mini", temperature: float = 0.7) ->str:
    """Single LLM call. Returns the assistant's reply."""
    response = client.chat.completions.create(
model=model,
temperature=temprature,
messages=[
    {"role":"system", "coontent": "You are cincise. "},
    {"role":"user", "content": question},
    ],
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    if len(sys.argv)<2:
        print('Usage" python hello_llm.py "your question here"')
        sys.exit(1)
        question =sys.argv[1]
        answer = ask(question)
        print(answer)