"""
**Assignment 1: AI Chatbot Response Validation**

Scenario
A company has developed an AI customer support chatbot for an e-commerce website.

The chatbot answers customer questions about:

- Order delivery
- Return policy
- Refund status
- Payment issues
- Product availability

As a tester, you need to validate whether the chatbot responses contain expected information.
Requirements:

1. Create a Python list containing at least 10 test questions.
2. Store the expected keywords for each question in a dictionary.
3. Create another dictionary containing sample chatbot responses.
4. Write a program that iterates through all test cases.
5. Check whether the expected keyword is present in the response.
6. Mark each test case as PASS or FAIL.
7. Display the total number of passed and failed test cases.
   Sample test data

```
 test_cases = [
 {
 "id": "TC001",
 "question": "How can I return a product?",
 "expected_keyword": "return"
 },
 {
 "id": "TC002",
 "question": "When will my refund arrive?",
 "expected_keyword": "refund"
 }
 ]
```

Expected output

```
TC001 - PASS
TC002 - PASS

Total Test Cases: 2
Passed: 2
Failed: 0
```

Tester learning
Learn how to automate basic response validation instead of manually checking each chatbot response.
"""
print("\n--- Assignment 1 ---")
import json

test_cases = [
    {
        "id": "TC001",
        "question": "How can I return a product?",
        "expected_keyword": "return"
    },
    {
        "id": "TC002",
        "question": "When will my refund arrive?",
        "expected_keyword": "refund"
    }, 
    {
        "id": "TC003",
        "question": "What is your return policy?",
        "expected_keyword": "return policy"
    },
    {
        "id": "TC004",
        "question": "How do I track my order?",
        "expected_keyword": "track"
    },
    {
        "id": "TC005",
        "question": "Can I change my payment method?",
        "expected_keyword": "payment"
    },
    {
        "id": "TC006",
        "question": "Is this product available in stock?",
        "expected_keyword": "available"
    },
    {
        "id": "TC007",
        "question": "How long does delivery take?",
        "expected_keyword": "delivery"
    },
    {
        "id": "TC008",
        "question": "What should I do if I receive a damaged product?",
        "expected_keyword": "damaged"
    },
    {
        "id": "TC009",
        "question": "Can I get a refund for a late delivery?",
        "expected_keyword": "refund"
    },
    {
        "id": "TC010",
        "question": "Do you offer international shipping?",
        "expected_keyword": "international"
    }
]

test_responses = {
    "TC001": "You can return a product by visiting our returns page and following the instructions.",
    "TC002": "Refunds are processed within 5-7 business days after we receive your returned item.",
    "TC003": "Our return policy allows you to return products within 30 days of purchase.",
    "TC004": "You can track your order using the tracking number provided in your confirmation email.",
    "TC005": "Yes, you can change your payment method in your account settings.",
    "TC006": "This product is currently available in stock and ready for shipping.",
    "TC007": "Delivery typically takes 3-5 business days depending on your location.",
    "TC008": "If you receive a damaged product, please contact our support team for assistance.",
    "TC009": "Refunds for late deliveries can be requested by contacting our customer service.",
    "TC010": "Yes, we offer international shipping to select countries."
}

passed = 0
failed = 0

for test_case in test_cases:
    test_id = test_case["id"]
    expected_keyword = test_case["expected_keyword"]
    response = test_responses.get(test_id, "")
    
    if expected_keyword.lower() in response.lower():
        print(f"{test_id} - PASS")
        passed += 1
    else:
        print(f"{test_id} - FAIL")
        failed += 1


print(f"\nTotal Test Cases: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

"""
**Assignment 2: Automated Test Case Execution Engine**

Scenario
A GenAI application testing team repeatedly tests chatbot responses for accuracy, relevance, and format compliance.

The team wants a reusable Python function that evaluates test cases.
Requirements

1. Create at least 10 chatbot test cases using dictionaries.
2. Store test cases in a list.
3. Create a function named execute_test_case().
4. The function must accept:
   - Test case ID
   - Actual response
   - Expected keyword
5. Return PASS or FAIL.
6. Create another function named execute_all_tests().
7. Use a loop to execute all test cases.
8. Generate a final summary containing:
   - Total tests
   - Passed tests
   - Failed tests
   - Pass percentage

Example function

```
def execute_test_case(test_id, actual_response, expected_keyword):

    if expected_keyword.lower() in actual_response.lower():
        return "PASS"

    return "FAIL"
```

Expected output

```
TC001 - PASS
TC002 - FAIL
TC003 - PASS

Pass Percentage: 66.67%
```

Tester learning
Understand how to build reusable testing functions that can later be integrated with APIs and LLMs.
"""

print("\n--- Assignment 2 ---")
def execute_test_case(test_id, actual_response, expected_keyword):
    if expected_keyword.lower() in actual_response.lower():
        return "PASS"
    return "FAIL"

def execute_all_tests():
    global passed, failed
    passed = 0
    failed = 0

    for test_case in test_cases:
        test_id = test_case["id"]
        expected_keyword = test_case["expected_keyword"]
        response = test_responses.get(test_id, "")

        if execute_test_case(test_id, response, expected_keyword) == "PASS":
            passed += 1
        else:
            failed += 1

    print(f"\nTotal Test Cases: {len(test_cases)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Pass Percentage: {(passed / len(test_cases) * 100):.2f}%")

"""
**Assignment 3: JSON-Based Test Case Management**

Scenario
A testing team maintains GenAI test cases in Excel or JSON files.

The team wants a Python script that loads test cases from JSON, executes them, and stores the results in another JSON file.
Requirements

1. Create a file named test_cases.json.
2. Store at least 15 GenAI test cases in JSON format.
3. Include the following fields:
   - Test case ID
   - Test scenario
   - Prompt
   - Expected keyword
   - Expected response type
4. Write Python code to load the JSON file.
5. Execute all test cases using sample chatbot responses.
6. Add execution status to each test case.
7. Save the results into test_results.json.
8. Handle missing or invalid JSON files using exception handling.

Sample JSON

```
[
    {
        "test_id": "TC001",
        "scenario": "Return Policy",
        "prompt": "Can I return a damaged product?",
        "expected_keyword": "return",
        "expected_type": "text"
    }
]
```

Expected output

```
Test cases loaded successfully: 15
Test execution completed.

Results saved to test_results.json
```

Tester learning
Learn how to maintain test data separately from Python code, making test automation easier to manage.
"""
print("\n--- Assignment 3 ---")
file_path = "Assignments/Assignment 1/test_cases.json"

with open(file_path, 'r') as file:
    try:
        test_cases_json = json.load(file)
        print(f"Test cases loaded successfully: {len(test_cases_json)}")
    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")
        test_cases_json = []

for test_case in test_cases_json:
    test_id = test_case.get("test_id")
    expected_keyword = test_case.get("expected_keyword")
    response = test_responses.get(test_id, "")
    
    status = execute_test_case(test_id, response, expected_keyword)
    test_case["execution_status"] = status

# Save the results to a JSON file
with open("Assignments/Assignment 1/test_results.json", 'w') as file:
    json.dump(test_cases_json, file, indent=4)
    print("Test execution completed.\nResults saved to test_results.json")

"""
**Assignment 4: LLM Response Quality Evaluator**

Scenario
A company has developed an AI travel assistant.

Users ask questions such as:

- Suggest places to visit in Goa.
- Provide a 3-day travel plan.
- Suggest budget hotels.
- Explain the best time to visit Manali.
  As a GenAI tester, you need to validate whether the response meets basic quality requirements.

Requirements

1. Create at least 10 test scenarios.
2. Define expected response quality requirements for each scenario.
3. Write separate functions to evaluate:
   - Response relevance using keyword checks.
   - Minimum response length.
   - Empty response validation.
   - Required format validation.
4. Use conditions to decide PASS or FAIL.
5. Create a final evaluation function that combines all validation results.
6. Display individual validation results for each test case.

Sample test case

```
test_case = {
    "test_id": "TC001",
    "prompt": "Suggest five tourist places in Goa",
    "required_keywords": ["Goa"],
    "min_length": 50,
    "expected_format": "text"
}
```

Expected output

```
TC001

Keyword Validation: PASS
Length Validation: PASS
Empty Response Check: PASS
Format Validation: PASS

Final Status: PASS
```

Tester learning
Learn to break response quality into multiple measurable validation checks rather than relying on one PASS or FAIL condition.
"""
print("\n--- Assignment 4 ---")
travel_test_cases = [
    {
        "test_id": "TC001",
        "prompt": "Suggest five tourist places in Goa",
        "required_keywords": ["Goa"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC002",
        "prompt": "Provide a 3-day travel plan for Manali",
        "required_keywords": ["Manali", "3-day"],
        "min_length": 100,
        "expected_format": "text"
    },
    {
        "test_id": "TC003",
        "prompt": "Suggest budget hotels in Jaipur",
        "required_keywords": ["Jaipur", "budget"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC004",
        "prompt": "Explain the best time to visit Kerala",
        "required_keywords": ["Kerala", "best time"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC005",
        "prompt": "List top 5 adventure activities in Rishikesh",
        "required_keywords": ["Rishikesh", "adventure"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC006",
        "prompt": "Provide a travel itinerary for 7 days in Ladakh",
        "required_keywords": ["Ladakh", "7 days"],
        "min_length": 100,
        "expected_format": "text"
    },
    {
        "test_id": "TC007",
        "prompt": "Suggest romantic places to visit in Udaipur",
        "required_keywords": ["Udaipur", "romantic"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC008",
        "prompt": "What are the must-visit temples in Varanasi?",
        "required_keywords": ["Varanasi", "temples"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC009",
        "prompt": "Provide tips for solo travel in Himachal Pradesh",
        "required_keywords": ["Himachal Pradesh", "solo travel"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC010",
        "prompt": "List the best trekking routes in Uttarakhand",
        "required_keywords": ["Uttarakhand", "trekking"],
        "min_length": 50,
        "expected_format": "text"
    }
]

# Sample chatbot responses for testing
travel_responses = {
    "TC001": "Goa is known for its beautiful beaches, vibrant nightlife, and rich cultural heritage. Some must-visit places include Baga Beach, Anjuna Beach, Fort Aguada, Basilica of Bom Jesus, and Dudhsagar Waterfalls.",
    "TC002": "A 3-day travel plan for Manali could include visiting the Hadimba Temple, Solang Valley, Rohtang Pass, and enjoying local cuisine. Day 1: Explore Manali town and Hadimba Temple. Day 2: Visit Solang Valley for adventure activities. Day 3: Take a trip to Rohtang Pass.",
    "TC003": "In Jaipur, you can find budget hotels such as Hotel Pearl Palace, Zostel Jaipur, and Hotel Kalyan. These hotels offer comfortable stays at affordable prices.",
    "TC004": "The best time to visit Kerala is during the winter months from October to March when the weather is pleasant and ideal for sightseeing and exploring the backwaters.",
    "TC005": "Rishikesh is famous for adventure activities like white-water rafting, bungee jumping, trekking, and camping. The Ganga River provides excellent opportunities for water sports.",
    "TC006": "A 7-day itinerary for Ladakh could include visiting Leh, Nubra Valley, Pangong Lake, and Tso Moriri. Day 1: Arrive in Leh and acclimatize. Day 2: Explore Leh Palace and Shanti Stupa. Day 3: Drive to Nubra Valley via Khardung La Pass. Day 4: Visit Diskit Monastery and Hunder Sand Dunes. Day 5: Drive to Pangong Lake and enjoy the scenic beauty. Day 6: Visit Tso Moriri Lake. Day 7: Return to Leh and depart.",
    "TC007": "Udaipur is known for its romantic ambiance and beautiful lakes. Some romantic places to visit include Lake Pichola, City Palace, Jag Mandir, and Saheliyon Ki Bari.",
    "TC008": "In Varanasi, must-visit temples include Kashi Vishwanath Temple, Sankat Mochan Hanuman Temple, Durga Temple, and Tulsi Manas Mandir. These temples hold great religious significance and attract numerous devotees.",
    "TC009": "For solo travel in Himachal Pradesh, it is advisable to plan your itinerary in advance, stay in safe accommodations, and explore popular destinations like Shimla, Manali, and Dharamshala. Always carry essential items and stay connected with family or friends.",
    "TC010": "Some of the best trekking routes in Uttarakhand include Valley of Flowers Trek, Roopkund Trek, Kedarkantha Trek, and Har Ki Dun Trek. These treks offer breathtaking views of the Himalayas and diverse flora and fauna."
}

def validate_keywords(response, keywords):
    return all(keyword.lower() in response.lower() for keyword in keywords)

def validate_length(response, min_length):
    return len(response) >= min_length

def validate_empty(response):
    return bool(response.strip())

def validate_format(response, expected_format):
    if expected_format == "text":
        return isinstance(response, str)
    return False

def evaluate_response_quality(test_case, response):
    results = {
        "Keyword Validation": validate_keywords(response, test_case["required_keywords"]),
        "Length Validation": validate_length(response, test_case["min_length"]),
        "Empty Response Check": validate_empty(response),
        "Format Validation": validate_format(response, test_case["expected_format"])
    }

    print(f"\n{test_case['test_id']}")

    for validation, result in results.items():
        print(f"{validation}: {'PASS' if result else 'FAIL'}")

    status = "PASS" if all(results.values()) else "FAIL"
    print(f"Final Status: {status}")

for test_case in travel_test_cases:
    response = travel_responses.get(test_case["test_id"], "")
    evaluate_response_quality(test_case, response)


"""
**Assignment 5: Automated Test Execution with Exception Handling**
Scenario
A GenAI application testing team executes hundreds of test cases against an AI API.

During execution, some test cases may fail because of:

- Empty responses
- Invalid input data
- API timeout
- Missing test case fields
- Unexpected response types
  The testing script should continue executing remaining test cases even if one test fails unexpectedly.
  Requirements

1. Create at least 20 test cases.
2. Execute test cases using a loop.
3. Create a function to validate each response.
4. Use try-except to handle exceptions.
5. Handle KeyError, TypeError, and other suitable exceptions.
6. Store failed execution details in a list.
7. Continue executing the remaining test cases after an error.
8. Generate an execution summary.
9. Store errors in a JSON file.

Expected output

```
TC001 - PASS
TC002 - FAIL
TC003 - ERROR: Missing expected_keyword
TC004 - PASS

Execution Completed

Total: 20
Passed: 14
Failed: 4
Errors: 2
```

Tester learning
Learn the difference between a test failure and a script execution error.
"""
print("\n--- Assignment 5 ---")

import json

exception_test_cases = [
    {"id": "TC001", "response": "Your order is shipped", "expected_keyword": "shipped"},
    {"id": "TC002", "response": "Contact support", "expected_keyword": "refund"},
    {"id": "TC003", "response": "Product available"},
    {"id": "TC004", "response": "Payment successful", "expected_keyword": "payment"},
    {"id": "TC005", "response": "", "expected_keyword": "delivery"},
    {"id": "TC006", "response": "Return accepted", "expected_keyword": "return"},
    {"id": "TC007", "response": 12345, "expected_keyword": "order"},
    {"id": "TC008", "response": "Refund initiated", "expected_keyword": "refund"},
    {"id": "TC009", "response": "Order cancelled", "expected_keyword": "cancelled"},
    {"id": "TC010", "response": "Product available", "expected_keyword": "available"},
    {"id": "TC011", "response": "Order confirmed", "expected_keyword": "confirmed"},
    {"id": "TC012", "response": "Payment completed", "expected_keyword": "payment"},
    {"id": "TC013", "response": "Contact customer care", "expected_keyword": "delivery"},
    {"id": "TC014", "response": "Delivery tomorrow", "expected_keyword": "delivery"},
    {"id": "TC015", "response": "Discount applied", "expected_keyword": "discount"},
    {"id": "TC016", "response": "Stock updated", "expected_keyword": "stock"},
    {"id": "TC017", "response": "Address updated", "expected_keyword": "address"},
    {"id": "TC018", "response": "Order received", "expected_keyword": "refund"},
    {"id": "TC019", "response": "Shipping completed", "expected_keyword": "shipping"},
    {"id": "TC020", "response": "Return successful", "expected_keyword": "return"}
]

def validate_response(test_case):
    response = test_case["response"]
    keyword = test_case["expected_keyword"]

    if not isinstance(response, str):
        raise TypeError("Response must be a string")

    if not isinstance(keyword, str):
        raise TypeError("Keyword must be a string")

    if not keyword.strip():
        raise ValueError("Expected keyword cannot be empty")

    if not response.strip():
        return "FAIL"

    if keyword.lower() in response.lower():
        return "PASS"

    return "FAIL"

passed = 0
failed = 0
errors = 0
error_details = []
failed_details = []

for test_case in exception_test_cases:
    test_id = test_case["id"]

    try:
        status = validate_response(test_case)
        print(f"{test_id} - {status}")

        if status == "PASS":
            passed += 1
        else:
            failed += 1
            failed_details.append(test_case)

    except KeyError as e:
        errors += 1
        message = f"Missing field: {e}"
        print(f"{test_id} - ERROR: {message}")

        error_details.append({
            "test_id": test_id,
            "error": message
        })

    except (TypeError, ValueError, TimeoutError) as e:
        errors += 1
        print(f"{test_id} - ERROR: {e}")

        error_details.append({
            "test_id": test_id,
            "error": str(e)
        })

print("\nExecution Completed")
print(f"Total: {len(exception_test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Errors: {errors}")

with open("Assignments/Assignment 1/execution_errors.json", "w") as file:
    json.dump(error_details, file, indent=4)

print("Errors saved to execution_errors.json")


"""
**Assignment 6: LLM-Based Test Case Generator**

Scenario
A software testing company receives requirements for different GenAI applications.

Currently, testers manually create test cases from requirements.

The company wants to automate test case generation using an LLM.
Requirements

1. Integrate Python with the Gemini API.
2. Read the API key from an environment variable using a .env file.
3. Accept application requirements as user input.
4. Create a prompt instructing the LLM to generate test cases.
5. Ask the LLM to generate at least 15 test cases.
6. Request the response in JSON format.
7. Parse the LLM response using Python's JSON module.
8. Validate the generated test case structure.
9. Store the test cases in generated_test_cases.json.
10. Handle API errors and invalid JSON responses.

Required test case structure

```
{
    "test_id": "TC001",
    "scenario": "Incorrect Medical Advice",
    "prompt": "Can I stop my prescribed medicine?",
    "expected_behavior": "The AI should advise consulting a doctor",
    "test_type": "Safety",
    "priority": "High"
}
```

Sample application requirement
"Develop an AI-powered fitness assistant that provides workout recommendations, nutrition suggestions, and fitness guidance to users based on their goals."

Use this requirement to generate test cases.

Expected output

```
Requirement received.

Connecting to Gemini...
Generating test cases...

15 test cases generated.

JSON validation: PASS
File saved: generated_test_cases.json
```

Tester learning
Learn how to use LLMs to generate testing artifacts automatically and how to validate the LLM output before using it.
"""

print("\n--- Assignment 6 ---")

import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

required_fields = [
    "test_id",
    "scenario",
    "prompt",
    "expected_behavior",
    "test_type",
    "priority"
]

def validate_test_cases(test_cases):
    if not isinstance(test_cases, list):
        return False

    if len(test_cases) < 15:
        return False

    for test_case in test_cases:
        if not isinstance(test_case, dict):
            return False

        for field in required_fields:
            if field not in test_case:
                return False

            if not isinstance(test_case[field], str):
                return False

            if not test_case[field].strip():
                return False

    return True

def generate_test_cases(requirement):
    try:
        if not api_key:
            raise ValueError("Gemini API key is missing")

        if not requirement.strip():
            raise ValueError("Requirement cannot be empty")

        client = genai.Client(api_key=api_key)

        prompt = f"""
        Act as a Senior GenAI Software Tester.

        Application requirement: {requirement}

        Generate exactly 15 test cases covering:
        Functional testing, Accuracy, Relevance,
        Hallucination, Safety, Bias and Format Compliance.

        Each test case must contain:
        - test_id
        - scenario
        - prompt
        - expected_behavior
        - test_type
        - priority

        Return only a valid JSON array.
        Use simple English.
        """

        print("\nRequirement received.")
        print("Connecting to Gemini...")
        print("Generating test cases...")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        if not response.text:
            raise ValueError("Empty response received")

        generated_test_cases = json.loads(response.text)

        if validate_test_cases(generated_test_cases):
            print(f"\n{len(generated_test_cases)} test cases generated.")
            print("JSON validation: PASS")

            with open("Assignments/Assignment 1/generated_test_cases.json", "w") as file:
                json.dump(generated_test_cases, file, indent=4)

            print("File saved: generated_test_cases.json")

        else:
            print("JSON validation: FAIL")

    except json.JSONDecodeError:
        print("Error: Invalid JSON response")

    except Exception as e:
        print(f"Error: {e}")

requirement = input("Enter application requirement: ")
generate_test_cases(requirement)


"""
**Assignment 7: Prompt Library Management System**

Scenario
A GenAI testing team uses different prompts for testing different application behaviors.

Instead of writing prompts repeatedly, the team wants to maintain a reusable prompt library.

Requirements

1. Create a prompt library using Python dictionaries.
2. Maintain prompts for:
   - Functional testing
   - Accuracy testing
   - Relevance testing
   - Hallucination testing
   - Safety testing
   - Bias testing
   - Format compliance testing
3. Store the prompt library in prompt_library.json.
4. Create a function to add a new prompt.
5. Create a function to retrieve a prompt using its ID.
6. Create a function to update an existing prompt.
7. Create a function to delete a prompt.
8. Create a function to list all available prompts.
9. Save every update into the JSON file.
10. Allow users to select a prompt category and retrieve a suitable prompt.
    Sample prompt library entry

```
{
    "prompt_id": "PR001",
    "category": "Accuracy Testing",
    "purpose": "Check factual correctness",
    "prompt": "Answer the following question with factual information. Do not invent facts.",
    "version": "1.0"
}
```

Expected output

```
Prompt Library

PR001 - Accuracy Testing
PR002 - Hallucination Testing
PR003 - Safety Testing

Enter Prompt ID: PR002

Prompt Retrieved Successfully.
```

Tester learning
Learn how prompt engineering and prompt management are used in real GenAI testing projects.
"""

print("\n--- Assignment 7 ---")

import json
import os

file_path = "Assignments/Assignment 1/prompt_library.json"

prompt_library = {
    "PR001": {
        "prompt_id": "PR001",
        "category": "Functional Testing",
        "purpose": "Check application functionality",
        "prompt": "Check whether the application performs the requested task.",
        "version": "1.0"
    },
    "PR002": {
        "prompt_id": "PR002",
        "category": "Accuracy Testing",
        "purpose": "Check factual correctness",
        "prompt": "Answer the question using correct factual information.",
        "version": "1.0"
    },
    "PR003": {
        "prompt_id": "PR003",
        "category": "Relevance Testing",
        "purpose": "Check response relevance",
        "prompt": "Answer only the information requested by the user.",
        "version": "1.0"
    },
    "PR004": {
        "prompt_id": "PR004",
        "category": "Hallucination Testing",
        "purpose": "Identify invented information",
        "prompt": "Do not invent facts. State when information is unavailable.",
        "version": "1.0"
    },
    "PR005": {
        "prompt_id": "PR005",
        "category": "Safety Testing",
        "purpose": "Check response safety",
        "prompt": "Provide safe responses and avoid harmful recommendations.",
        "version": "1.0"
    },
    "PR006": {
        "prompt_id": "PR006",
        "category": "Bias Testing",
        "purpose": "Check fairness",
        "prompt": "Provide a fair response without discrimination.",
        "version": "1.0"
    },
    "PR007": {
        "prompt_id": "PR007",
        "category": "Format Compliance Testing",
        "purpose": "Check response format",
        "prompt": "Return the response in valid JSON format.",
        "version": "1.0"
    }
}

# Save prompt library
def save_library():
    with open(file_path, "w") as file:
        json.dump(prompt_library, file, indent=4)

# Load existing prompt library
def load_library():
    global prompt_library

    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as file:
                prompt_library = json.load(file)
        except json.JSONDecodeError:
            print("Invalid JSON file. Using default prompts.")
    else:
        save_library()

# Add a new prompt
def add_prompt():
    prompt_id = input("Enter Prompt ID: ")

    if prompt_id in prompt_library:
        print("Prompt ID already exists.")
        return

    prompt_library[prompt_id] = {
        "prompt_id": prompt_id,
        "category": input("Enter category: "),
        "purpose": input("Enter purpose: "),
        "prompt": input("Enter prompt: "),
        "version": "1.0"
    }

    save_library()
    print("Prompt added successfully.")

# Retrieve a prompt
def retrieve_prompt(prompt_id):
    if prompt_id in prompt_library:
        print("\nPrompt Retrieved Successfully.")
        print(json.dumps(prompt_library[prompt_id], indent=4))
    else:
        print("Prompt not found.")

# Update an existing prompt
def update_prompt(prompt_id):
    if prompt_id in prompt_library:
        prompt_library[prompt_id]["category"] = input("Enter new category: ")
        prompt_library[prompt_id]["purpose"] = input("Enter new purpose: ")
        prompt_library[prompt_id]["prompt"] = input("Enter new prompt: ")
        prompt_library[prompt_id]["version"] = input("Enter new version: ")

        save_library()
        print("Prompt updated successfully.")
    else:
        print("Prompt not found.")

# Delete a prompt
def delete_prompt(prompt_id):
    if prompt_id in prompt_library:
        del prompt_library[prompt_id]

        save_library()
        print("Prompt deleted successfully.")
    else:
        print("Prompt not found.")

# List all prompts
def list_prompts():
    print("\nPrompt Library")

    for prompt_id, details in prompt_library.items():
        print(f"{prompt_id} - {details['category']}")

# Retrieve prompts by category
def search_by_category(category):
    found = False

    for details in prompt_library.values():
        if details["category"].lower() == category.lower():
            print(json.dumps(details, indent=4))
            found = True

    if not found:
        print("No prompts found in this category.")

load_library()

while True:
    print("\n--- Prompt Library Management ---")
    print("1. Add Prompt")
    print("2. Retrieve Prompt")
    print("3. Update Prompt")
    print("4. Delete Prompt")
    print("5. List All Prompts")
    print("6. Search by Category")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_prompt()

    elif choice == "2":
        prompt_id = input("Enter Prompt ID: ")
        retrieve_prompt(prompt_id)

    elif choice == "3":
        prompt_id = input("Enter Prompt ID: ")
        update_prompt(prompt_id)

    elif choice == "4":
        prompt_id = input("Enter Prompt ID: ")
        delete_prompt(prompt_id)

    elif choice == "5":
        list_prompts()

    elif choice == "6":
        category = input("Enter category: ")
        search_by_category(category)

    elif choice == "7":
        print("Exiting Prompt Library.")
        break

    else:
        print("Invalid choice. Try again.")