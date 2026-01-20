import uuid
from openai import OpenAI

import json

def mock_user_preferences(user_id):
    _preferences = {}
    _preferences[user_id] = {
        "food": ["Italian", "Mexican", "vegetarian options"],
        "movies": ["sci-fi", "documentaries", "comedy"],
        "books": ["non-fiction", "history", "technology"]
    }

    return _preferences

def get_user_preferences(user_id, category):   
    user_prefs = preferences.get(user_id, {})

    return user_prefs.get(category, ["No preferences found"])

client = OpenAI()

preferences = {}

tools = tools = [
    {
        "type": "function",
        "name": "get_user_preferences",
        "description": "Get a user's preferences for personalized recommendations.",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "string",
                    "description": "The unique identifier for the user",
                },
                "category": {
                    "type": "string", 
                    "description": "Category of preferences (e.g., 'food', 'movies', 'books')",
                }
            },
            "required": ["user_id", "category"],
            "additionalProperties": False,
        },
        "strict": True,
    }
]

user_id = uuid.uuid4()
preferences = mock_user_preferences(user_id)

input_messages = [
    { "role": "user", "content": f"I'm user {user_id}. Can you recommend some restaurants based on my food preferences?"}
]

print("Step 1: Making initial request...")

response = client.responses.create(
    model="gpt-5",
    input=input_messages,
    tools=tools
)

print("\nStep 2: AI's function call:")
print(response.output);

input_messages += response.output

print("\nStep 3: Processing function calls...")

for item in response.output:
    if item.type == "function_call" and item.name == "get_user_preferences":
        args = json.loads(item.arguments)
        print(f" -> Call get_user_preferences with: {args}")

        preferences = get_user_preferences(args["user_id"], args["category"])
        print(f" -> Function returned: {preferences}")

        input_messages.append({
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": json.dumps({ "preferences": preferences })
        })

print("\nStep 4: Getting final response with function results...")

final_response = client.responses.create(
    model="gpt-5",
    input=input_messages,
    tools=tools
)

print("\n" + "-"*100)
print("FINAL ANSWER:")
print("-"*100)
print(final_response.output_text)