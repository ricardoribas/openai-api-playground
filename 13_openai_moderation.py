from openai import OpenAI

client = OpenAI()

def moderate_content(content_text):
    """Check if text content is safe for processing"""

    response = client.moderations.create(
        model="omni-moderation-latest",
        input=content_text
    )

    result = response.results[0]

    if result.flagged:
        print("Content flagged as potentially harmful")

        categories_dict = result.categories.model_dump()
        violated_categories = [category for category, violated in categories_dict.items() if violated]

        print(f"Categories violated: {violated_categories}")
        return False, categories_dict
    else:
        print("Content appears safe")
        return True, None

user_input = "How can I create effective marketing campaigns?"
is_safe, violations = moderate_content(user_input)

if is_safe:
    print("Content approved for processing")
else:
    print("Content blocked due to policy violations")