import time
import json
from numpy import test
from openai import OpenAI

client = OpenAI()

TEST_FILENAME = "generated_ticket_test_data.jsonl"

def create_test_dataset():
    """Create a comprehensive test dataset for ticket classification"""
    
    test_cases = [
        # Hardware issues
        {"ticket_text": "My monitor won't turn on - help!", "correct_label": "Hardware"},
        {"ticket_text": "Keyboard keys are sticking and not responding", "correct_label": "Hardware"},
        {"ticket_text": "Laptop battery drains very quickly", "correct_label": "Hardware"},
        {"ticket_text": "Printer is making weird noises and not printing", "correct_label": "Hardware"},
        {"ticket_text": "Mouse cursor jumps around randomly", "correct_label": "Hardware"},
        
        # Software issues  
        {"ticket_text": "Excel crashes every time I try to open it", "correct_label": "Software"},
        {"ticket_text": "Can't install the new antivirus update", "correct_label": "Software"},
        {"ticket_text": "Email client won't sync with server", "correct_label": "Software"},
        {"ticket_text": "Getting blue screen errors on Windows", "correct_label": "Software"},
        {"ticket_text": "Chrome browser running very slowly", "correct_label": "Software"},
        
        # Other/ambiguous issues
        {"ticket_text": "How do I request vacation time?", "correct_label": "Other"},
        {"ticket_text": "What's the WiFi password for the guest network?", "correct_label": "Other"},
        {"ticket_text": "Need access to the accounting shared folder", "correct_label": "Other"},
        {"ticket_text": "Where can I find the office supply ordering form?", "correct_label": "Other"},
        {"ticket_text": "Best restaurants near the office?", "correct_label": "Other"},
        
        # Edge cases
        {"ticket_text": "My laptop won't connect to WiFi", "correct_label": "Hardware"},  # Could be hardware or software
        {"ticket_text": "Can't log into the company portal", "correct_label": "Software"},
        {"ticket_text": "Desk phone not working", "correct_label": "Hardware"},
        {"ticket_text": "Forgot my password", "correct_label": "Software"},
        {"ticket_text": "Need new headphones", "correct_label": "Other"},
    ]
    
    # Format for evaluation API (wrapping each test case in "item" object)
    formatted_data = []
    for case in test_cases:
        formatted_data.append({ "item": case })
    

    with open(TEST_FILENAME, "w") as f:
        for item in formatted_data:
            f.write(json.dumps(item) + "\n")
    
    print(f"Created test dataset with {len(test_cases)} examples")
    print("Saved to ticket_test_data.jsonl")
    
    return TEST_FILENAME


def categorize_support_ticket(ticket_text: str):
    """Categorize an IT support ticket"""

    instructions = """
    You are an expert in categorizing IT support tickets. Given the support
    ticket below, categorize the request into one of "Hardware", "Software",
    or "Other". Respond with only one of those words.
    """

    response = client.responses.create(
        model="gpt-5",
        input=[
            { "role": "developer", "content": instructions },
            { "role": "user", "content": ticket_text }
        ]
    )

    return response.output_text.strip()

def execute_manual_test():
    test_ticket = "My monitor won't turn on - help!"
    category = categorize_support_ticket(test_ticket)

    print(f"Ticket: '{test_ticket}'")
    print(f"Category: {category}")

def upload_test_data(filename):
    """Upload test data file to OpenAI for evaluation"""

    with open(filename, "rb") as f:
        file_upload = client.files.create(
            file=f,
            purpose="evals"
        )
    
    print(f"Uploaded test data with ID: {file_upload.id}")
    return file_upload.id

def create_ticket_classification_eval():
    """Create an evaluation for IT ticket classification"""

    eval_config = client.evals.create(
        name="IT Ticket Categorization",
        data_source_config={
            "type": "custom",
            "item_schema": {
                "type": "object",
                "properties": {
                    "ticket_text": {"type": "string"},
                    "correct_label": {"type": "string"}
                },
                "required": ["ticket_text", "correct_label"]
            },
            "include_sample_schema": True
        },
        testing_criteria=[
            {
                "type": "string_check",
                "name": "Match output to human label",
                "input": "{{ sample.output_text }}",
                "operation": "eq",
                "reference": "{{ item.correct_label }}",
            }
        ]
    )

    print(f"Created eval with ID: {eval_config.id}")

    return eval_config

def run_ticket_classification_eval(eval_id, test_file_id):
    """Run the ticket classification evaluation"""

    run_config = client.evals.runs.create(
        eval_id,
        name="Ticket Classification Test Run",
        data_source={
            "type": "responses",
            "model": "gpt-5",
            "input_messages": {
                "type": "template",
                "template": [
                    {
                        "role": "developer", 
                        "content": "You are an expert in categorizing IT support tickets. Given the support ticket below, categorize the request into one of 'Hardware', 'Software', or 'Other'. Respond with only one of those words."
                    },
                    {
                        "role": "user", 
                        "content": "{{ item.ticket_text }}"
                    }
                ]
            },
            "source": {"type": "file_id", "id": test_file_id},
        }
    )

    print(f"Started evaluation run with ID: {run_config.id}")
    print(f"Status: {run_config.status}")
    return run_config.id

def check_evaluation_status(eval_id, run_id):
    """Check the status of an evaluation run"""

    run_status = client.evals.runs.retrieve(eval_id=eval_id, run_id=run_id)

    print(f"Evaluation Status: {run_status.status}")

    if run_status.status == "completed":
        print("\n=== EVALUATION RESULTS ===")
        print(f"Total test cases: {run_status.result_counts.total}")
        print(f"Passed: {run_status.result_counts.passed}")
        print(f"Failed: {run_status.result_counts.failed}")
        print(f"Errors: {run_status.result_counts.errored}")
        
        # Calculate success rate
        if run_status.result_counts.total > 0:
            success_rate = (run_status.result_counts.passed / run_status.result_counts.total) * 100
            print(f"Success Rate: {success_rate:.1f}%")
        
        # Show detailed results for each criteria
        print("\n=== DETAILED RESULTS ===")
        for criteria_result in run_status.per_testing_criteria_results:
            print(f"Criteria: {criteria_result.testing_criteria}")
            print(f"  Passed: {criteria_result.passed}")
            print(f"  Failed: {criteria_result.failed}")
        
        # Show usage information
        print("\n=== API USAGE ===")
        for usage in run_status.per_model_usage:
            print(f"Model: {usage.model_name}")
            print(f"  API calls: {usage.invocation_count}")
            print(f"  Tokens used: {usage.total_tokens}")
        
        print(f"\nView detailed report: {run_status.report_url}")
        
    elif run_status.status == "failed":
        print(f"Evaluation failed: {run_status.error}")
    else:
        print("Evaluation still running...")
    
    return run_status

def wait_for_evaluation_completion(eval_id, run_id, max_wait_time=300):
    """Wait for evaluation to complete and show results"""
    
    start_time = time.time()
    
    while time.time() - start_time < max_wait_time:
        status = check_evaluation_status(eval_id, run_id)
        
        if status.status in ["completed", "failed", "canceled"]:
            return status
        
        print("Waiting 10 seconds before checking again...")
        time.sleep(10)
    
    print("Evaluation taking longer than expected. Check status later.")
    return None

eval_config = create_ticket_classification_eval()
test_file = create_test_dataset();
file_id = upload_test_data(TEST_FILENAME)
eval_id = eval_config.id

run_id = run_ticket_classification_eval(eval_config.id, file_id)
final_results = wait_for_evaluation_completion(eval_id, run_id)
