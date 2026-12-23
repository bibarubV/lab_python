import pytest

from task_9 import word_frequency


@pytest.fixture
def mixed_case_text():
    return "Cat cat CAT\nDog dog"


@pytest.fixture
def punctuated_text():
    return "«Кот», кот! (Пёс?) — пёс… ... Кто-то, кто-то!"


def test_case_insensitive(mixed_case_text):
    assert word_frequency(mixed_case_text) == {"cat": 3, "dog": 2}


def test_punctuation(punctuated_text):
    assert word_frequency(punctuated_text) == {"кот": 2, "пёс": 2, "кто-то": 2}


def test_empty_string():
    assert word_frequency("") == {}
