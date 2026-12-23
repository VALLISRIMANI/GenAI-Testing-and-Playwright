import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

json_response =client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Act as a Senior QA Engineer. Generate 10 test cases using test case template provided below for a signup page with fields Name, Email, Password, Retype Password, and Submit button. Test cases should include positive and negative scenarios with expected results. Return the response in JSON format only. Test case template: Test Case ID | Requirements/Scenario | Title | Preconditions | Steps | Test Data | Expected Result | Actual Result"
)

print(json_response.text)