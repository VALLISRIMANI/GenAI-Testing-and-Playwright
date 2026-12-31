import pandas as pd

data = {
    "query": [
        "What is the admission process?",
        "What is the exam fee?",
        "College reopening date?",
        "CSE Course Fee?"
    ],
    "expected_response": [
        "Submit application form, Provide required documents, Pay fee.",
        "The exam fee is Rs. 1000",
        "College reopens after pongal holidays.",
        "CSE Course Fee is Rs. 77,600."
    ],
    "actual_response": [
        "The admission process starts from submitting the application process, provide documents, pay fee.",
        "The exam fee is Rs. 1000",
        "College reopens after june 12.",
        "CSE Course Fee is 1,00,000."
    ],
    "context": [
        "Admission require a complete form.",
        "Exam fee is 1000.",
        "College reopens after pongal.",
        "CSE Fee 77,600."
    ]
}

df = pd.DataFrame(data)
print(df)
print(df.head)
print(df.describe)
print(df.info)
print(df.shape)


try:
    df.to_csv("test_cases.csv")
    print("CSV File Saved Successfully")
except Exception as e:
    print("Error occured: ", e)
finally:
    print("Completed...")


print(df["query"])
print(df[["query", "context"]])
print("\n", df[df['context'] == "Exam fee is 1000."])
print("\n", df[df['context'] != "Exam fee is 1000."])

pass_count = df['expected_response'] == df['actual_response']
print(f"\nPass Count: {int(pass_count.sum())}")