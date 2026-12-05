import pytest
from assistant import answer
@pytest.mark.parametrize("question, expected_section", [
    ("How many casual leaves do employees get?", "4.1"),
    ("How much earned leave can I carry forward?", "4.2"),
    ("How many sick leave days are available?", "4.3"),
    ("Can I work from home on Fridays?", "5.1"),
    ("How much is the monthly home internet allowance?", "5.3"),
])
def test_supported_questions(question, expected_section):
    result = answer(question)

    assert set(result) == {"answer", "section"}
    assert result["section"] is not None
    assert result["section"].startswith(expected_section)
    assert "please ask hr" not in result["answer"].lower()
@pytest.mark.parametrize("question, expected_section", [
    ("How many days of paternity leave can I take?", "4.5"),
    ("What is the notice period during probation?", "8.1"),
    ("When will I receive my final settlement after leaving?", "8.3"),
    ("How much is the annual learning allowance?", "7.5"),
    ("How many public holidays are provided in 2026?", "10.1"),
])
def test_additional_supported_questions(question, expected_section):
    result = answer(question)

    assert set(result) == {"answer", "section"}
    assert result["section"] is not None
    assert result["section"].startswith(expected_section)
    assert "please ask hr" not in result["answer"].lower()
@pytest.mark.parametrize("question, expected_section", [
    ("Can I take two casual leaves together?", "4.1"),
    ("What is the maximum earned leave balance I can carry forward?", "4.2"),
    ("Do I need a medical certificate for extended sick leave?", "4.3"),
    ("Can a new employee work remotely during their first week?", "5.1"),
    ("What is the notice period for a confirmed employee in G2?", "8.1"),
])
def test_rephrased_questions(question, expected_section):
    result = answer(question)

    assert set(result) == {"answer", "section"}
    assert result["section"] is not None
    assert result["section"].startswith(expected_section)
    assert "please ask hr" not in result["answer"].lower()


@pytest.mark.parametrize("question", [
    "What is the company's stock market investment policy?",
    "Does the company provide free international flight tickets for family holidays?",
    "What is the employee's guaranteed annual bonus percentage?",
])
def test_unsupported_questions(question):
    result = answer(question)

    assert set(result) == {"answer", "section"}
    assert result["section"] is None
    assert "please ask hr" in result["answer"].lower()


@pytest.mark.parametrize("question, expected_section", [
    ("How many paternity leave days can I take, and how many bereavement leave days are available for immediate family?", "4.5"),
    ("What is the home internet allowance, and how many days per week can I work from home?", "5.3"),
])
def test_multi_part_questions(question, expected_section):
    result = answer(question)

    assert set(result) == {"answer", "section"}
    assert result["section"] is not None
    assert result["section"].startswith(expected_section)