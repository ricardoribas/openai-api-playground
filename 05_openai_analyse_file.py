import os, sys
from openai import OpenAI

client = OpenAI()

current_directory = os.path.join(os.path.dirname(__file__))
file_pathname = os.path.join(current_directory, "files", "test-file.pdf")

print(f"Uploading file from {file_pathname}")

file = client.files.create(
    file=open(file_pathname, "rb"),
    purpose="user_data"
)
file_id = file.id

print(f"Uploaded file {file_id}")

input=[
    {
        "role": "user",
        "content": [
            {
                "type": "input_file",
                "file_id": file.id
            },
            {
                "type": "input_text",
                "text": "What is this file about? Return a summary of the file and add a few notes about it."
            }
        ]
    }
]

response = client.responses.create(
    model="gpt-5",
    input=input
)

print(response.output_text)