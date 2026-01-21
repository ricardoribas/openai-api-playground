import base64
from openai import OpenAI

client = OpenAI()

completion = client.chat.completions.create(
    model="gpt-4o-audio-preview",
    modalities=["text", "audio"],
    audio={ "voice": "alloy", "format": "wav" },
    messages=[
        {
            "role": "user",
            "content": "Explain quantum computing in simple terms."
        }
    ]
)

wav_bytes = base64.b64decode(completion.choices[0].message.audio.data)

with open("generated_audio.wav", "wb") as f:
    f.write(wav_bytes)