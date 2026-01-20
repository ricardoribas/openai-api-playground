from openai import OpenAI

client = OpenAI()

conversation = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "My favorite color is blue."},
    {"role": "assistant", "content": "That's nice! Blue is a beautiful color. It's often associated with calmness and serenity."},
    {"role": "user", "content": "What are some things in nature that match my favorite color?"}
]

response = client.responses.create(
    model="gpt-4o",
    input=conversation,
    temperature=0.0
)

print(response.output_text)