from openai import OpenAI

import time
import threading

client = OpenAI()

done = False

def show_progress():
    chars = "|/-\\"
    i = 0;

    while not done:
        print(f"\rSearching the web {chars[i % len(chars)]}", end='', flush=True)
        time.sleep(0.1)
        i += 1


print("Starting web search")

thread = threading.Thread(target=show_progress)
thread.start();

start_time = time.time()
response = None;

try:
    response = client.responses.create(
        model="gpt-5",
        # https://platform.openai.com/docs/guides/tools
        tools=[{ "type": "web_search" }],
        input="Who is Edgar Allan Poe?"
    )
except Exception as e:
    print(e);
finally:
    end_time = time.time();
    done = True;

    thread.join()

    elapsed_time = end_time - start_time;

    print(f"\n⏱️  Search completed in {elapsed_time:.2f} seconds")
    print("-" * 60)
    print("No response received" if response is None else response.output_text)