from task_4 import is_pangram

def test_empty_string():
    assert not is_pangram("")

def test_incomplete():
    assert not is_pangram("Съешь еще этих мягких французских булок, да выпей же чаю.") # no "ё"

def test_special_characters():
    assert not is_pangram("БУКВОПЕЧАТАЮЩЕЙ СВЯЗИ НУЖНЫ ХОРОШИЕ Э/МАГНИТНЫЕ РЕЛЕ. ДАТЬ ЦИФРЫ (1234567890+= .?-)")
    assert is_pangram("Ёъ БУКВОПЕЧАТАЮЩЕЙ СВЯЗИ НУЖНЫ ХОРОШИЕ Э/МАГНИТНЫЕ РЕЛЕ. ДАТЬ ЦИФРЫ (1234567890+= .?-)")
    assert is_pangram("Лингвисты в ужасе: фиг выговоришь этюд: «подъём челябинский, запах щец».")

def test_regular():
    assert not is_pangram("помидоры вышли из чата")
    assert not is_pangram("Костя Приставко сикс севен радиоэлектрик")
    assert is_pangram("Съешь ещё этих мягких французских булок, да выпей же чаю.")
    assert is_pangram("Эй, жлоб! Где туз? Прячь юных съёмщиц в шкаф.")
    assert is_pangram("Твёрдый, как ъ, но и мягкий, словно ь, юноша из Бухары ищет фемину-москвичку для просмотра цветного экрана жизни.")
