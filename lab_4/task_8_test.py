from task_8 import flatten_list


def test_flat_list():
    assert flatten_list([1, "кот", None]) == [1, "кот", None]


def test_nested_lists():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]


def test_deep_nesting():
    items = [42]
    for _ in range(2000):
        items = [items]
    assert flatten_list(items) == [42]


def test_empty_sublists():
    assert flatten_list([[], [1, [], [2]], [[]]]) == [1, 2]


def test_empty_list():
    assert flatten_list([]) == []
