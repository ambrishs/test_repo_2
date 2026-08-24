import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment

country = input("Which country would you like to know about? ")

response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=256,
    messages=[
        {"role": "user", "content": f"Write 5 lines about {country}."}
    ]
)

print(response.content[0].text)
