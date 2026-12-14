from assessment import evaluate_assessment
from questions import questions
from assessment import classify_security
import pytest


def test_all_yes():
    answers = ["yes"] * len(questions)
    results = evaluate_assessment(questions, answers)

    assert results["percentage"] == 100
    assert len(results["failed_practices"]) == 0


def test_all_no():
    answers = ["no"] * len(questions)
    results = evaluate_assessment(questions, answers)

    assert results["percentage"] == 0
    assert len(results["failed_practices"]) == 16


def test_half_yes():
    answers = ["yes"] * 8 + ["no"] * 8
    results = evaluate_assessment(questions, answers)

    assert results["percentage"] == 50
    assert len(results["failed_practices"]) == 8

def test_priority_sorting():
    answers = ["no"] * len(questions)
    results = evaluate_assessment(questions, answers)

    priorities = [
        p["priority"] for p in results["failed_practices"]
    ]

    priority_order = {"High": 1, "Medium": 2, "Low": 3}

    values = [priority_order[p] for p in priorities]

    assert values == sorted(values)

def test_function_scores():
    answers = ["yes"] * len(questions)
    results = evaluate_assessment(questions, answers)

    assert results["function_scores"]["Govern"] == 40
    assert results["function_scores"]["Identify"] == 40
    assert results["function_scores"]["Protect"] == 120
    assert results["function_scores"]["Detect"] == 40
    assert results["function_scores"]["Respond"] == 40
    assert results["function_scores"]["Recover"] == 40

def test_classification():
    assert classify_security(100) == "Strong security practices"
    assert classify_security(80) == "Strong security practices"
    assert classify_security(79) == "Moderate security practices"
    assert classify_security(60) == "Moderate security practices"
    assert classify_security(59) == "Weak security practices"
    assert classify_security(40) == "Weak security practices"
    assert classify_security(39) == "Significant security gaps"
    assert classify_security(0) == "Significant security gaps"

def test_missing_answers():
    answers = ["yes"] * 10

    with pytest.raises(ValueError):
        evaluate_assessment(questions, answers)


def test_invalid_answers():
    answers = ["yes"] * len(questions)
    answers[0] = "maybe"

    with pytest.raises(ValueError):
        evaluate_assessment(questions, answers)
def test_question_integrity():
    assert len(questions) == 16

    required_fields = [
        "name",
        "question",
        "points",
        "priority",
        "function",
        "nist_id",
        "recommendation",
        "resource"
    ]

    for question in questions:
        for field in required_fields:
            assert field in question

        assert question["points"] == 20

    names = [q["name"] for q in questions]
    assert len(names) == len(set(names))