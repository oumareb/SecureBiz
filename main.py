from questions import questions
from assessment import evaluate_assessment, calculate_percentage, classify_security
def ask_question(question):
    answer = input(question).strip().lower()

    while answer not in ["yes", "no"]:
        print("Invalid input. Please enter yes or no.")
        answer = input(question).strip().lower()

    return answer

def ask_employee_count():
    while True:
        try:
            count = int(input("Enter the number of employees: "))

            if count < 0:
                print("Employee count cannot be negative.")
            else:
                return count

        except ValueError:
            print("Invalid input. Please enter a whole number.")
print("Business Cybersecurity Assessment")
print("--------------------------------------")

business_name = input("Enter your business name: ")

employee_count = ask_employee_count()
industry = input("Enter your industry: ")

print("Welcome, " + business_name)
print("Number of employees: " + str(employee_count))
print("Industry: " + industry)

print("\nCybersecurity Assessment")
print("------------------------")

answers = []

for q in questions:
    answer = ask_question(q["question"])
    answers.append(answer)

results = evaluate_assessment(questions, answers)

score = results["score"]
max_score = results["max_score"]
percentage = results["percentage"]
function_scores = results["function_scores"]
function_max = results["function_max"]
failed_practices = results["failed_practices"]

print("\nFinal Cybersecurity Results")
print("-----------------------------")
print(f" Points earned: {score}/{max_score}")
print(f" Security score: {percentage:.2f}%")



print(classify_security(percentage))
print("\nNIST Function Breakdown")
print("------------------------")

for function in function_scores:
    earned = function_scores[function]
    maximum = function_max[function]

    if maximum > 0:
        function_percentage = calculate_percentage(earned, maximum)
        print(f"{function}: {earned}/{maximum} ({function_percentage:.2f}%)")
    else:
        print(f"{function}: Not assessed")

if failed_practices:
    print("\nRecommended Security Action Plan")
    print("--------------------------------")

    for practice in failed_practices:
        print(f"\n{practice['name']}")
        print(f"Priority: {practice['priority']}")
        print(f"NIST Function: {practice['function']}")
        print(f"NIST Subcategory: {practice['nist_id']}")
        print(f"Recommendation: {practice['recommendation']}")
        print(f"Learn more: {practice['resource']}")
else:
    print("All assessed security practices are implemented!")