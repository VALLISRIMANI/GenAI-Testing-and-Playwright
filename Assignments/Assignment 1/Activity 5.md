# Activity 5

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