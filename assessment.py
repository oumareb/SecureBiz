def calculate_percentage(earned, maximum):
    if maximum > 0:
        return (earned / maximum) * 100
    return 0
def classify_security(percentage):
    if percentage >= 80:
        return "Strong security practices"
    elif percentage >= 60:
        return "Moderate security practices"
    elif percentage >= 40:
        return "Weak security practices"
    else:
        return "Significant security gaps"
def sort_recommendations(failed_practices):
    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    return sorted(
        failed_practices,
        key=lambda practice: priority_order[practice["priority"]]
    )
def evaluate_assessment(questions, answers):
    if len(questions) != len(answers):
        raise ValueError("Every question must have an answer.")

    if any(answer not in ["yes", "no"] for answer in answers):
        raise ValueError("Answers must be yes or no.")
    score = 0
    max_score = sum(q["points"] for q in questions)

    function_scores = {
        "Govern": 0,
        "Identify": 0,
        "Protect": 0,
        "Detect": 0,
        "Respond": 0,
        "Recover": 0
    }

    function_max = function_scores.copy()
    failed_practices = []

    for q, answer in zip(questions, answers):
        function = q["function"]
        function_max[function] += q["points"]

        if answer == "yes":
            score += q["points"]
            function_scores[function] += q["points"]
        else:
            failed_practices.append(q)

    percentage = calculate_percentage(score, max_score)

    return {
        "score": score,
        "max_score": max_score,
        "percentage": percentage,
        "classification": classify_security(percentage),
        "function_scores": function_scores,
        "function_max": function_max,
        "failed_practices": sort_recommendations(failed_practices)
    }
