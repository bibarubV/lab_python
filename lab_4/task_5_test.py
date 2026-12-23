from task_5 import group_by_length


def test_different_lengths():
    assert group_by_length(["кот", "я", "тигр", "пёс", "я"]) == {
        3: ["кот", "пёс"], 1: ["я", "я"], 4: ["тигр"]
    }


def test_same_length():
    assert group_by_length(["дом", "лес", "сад"]) == {3: ["дом", "лес", "сад"]}


def test_empty_list():
    assert group_by_length([]) == {}


def test_empty_strings():
    assert group_by_length(["", "кот", ""]) == {0: ["", ""], 3: ["кот"]}

