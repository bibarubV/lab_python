import pytest

from task_7 import is_strong_password


@pytest.mark.parametrize("password", [
    pytest.param("Abcde1!", id="too-short"),
    pytest.param("abcdef1!", id="no-uppercase"),
    pytest.param("ABCDEF1!", id="no-lowercase"),
    pytest.param("Abcdefg!", id="no-digit"),
    pytest.param("Abcdef12", id="no-special-character"),
])
def test_weak_password(password):
    assert not is_strong_password(password)


def test_strong_password():
    assert is_strong_password("Abcdef1!")
    assert is_strong_password("Помидоры42#")
