def divide_elements(numbers: list, divisor: float) -> list:
    if divisor == 0:
        raise ValueError("Делитель не может быть равен нулю")
    return [number / divisor for number in numbers]
