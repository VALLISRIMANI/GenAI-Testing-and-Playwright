file_path = "test_cases.csv"

with open(file_path, "r") as file:
    file_content = file.read()

print("\n--- CSV File Context ---")
print(file_content.replace(",", " "))