#!/usr/bin/env python3

import sys
import numpy

numpy.random.seed(420)

subjects = numpy.array(["Базы данных", "Оптика", "Дифференциальные уравнения", "Численные методы"])
students = numpy.array(["Костя Приставко", "Елисей", "Никита Савич", "Михаил Радикевич",
                        "Алексей", "Андрей Гурский", "Максим Головач", "Анатолий", "Тимофей",
                        "Оля", "Ярослав", "Дмитрий Шульган", "Федор", "Михаил", "Тарас", "Нина",
                        "Вадим", "Артур", "Виталий", "Корх Владимир"])

def main():
    grades = numpy.random.randint(4, 10+1, size=(students.size, subjects.size))

    table = numpy.column_stack((students, grades))
    table = numpy.vstack((numpy.append('Студент', subjects), table))
    table = numpy.char.center(table, 30)
    numpy.savetxt(sys.stdout, table, fmt='%s', delimiter='|')

    average_by_student = numpy.mean(grades, axis=1)
    average_by_subject = numpy.mean(grades, axis=0)

    print(numpy.column_stack((students, average_by_student)))
    print(numpy.column_stack((subjects, average_by_subject)))

    best_students = students[average_by_student == numpy.max(average_by_student)]
    worst_students = students[average_by_student == numpy.min(average_by_student)]
    print("Лучшие студенты:", best_students, f"({numpy.max(average_by_student)})")
    print("Худшие студенты:", worst_students, f"({numpy.min(average_by_student)})")

    easiest_subjects = subjects[average_by_subject == numpy.max(average_by_subject)]
    hardest_subjects = subjects[average_by_subject == numpy.min(average_by_subject)]

    print("Самые простые дисциплины:", easiest_subjects, f"({numpy.max(average_by_subject)})")
    print("Самые сложные дисциплины:", hardest_subjects, f"({numpy.min(average_by_subject)})")

    fund = 7000

    weights = numpy.select(
        [
            average_by_student >= 9.,
            average_by_student >= 8.,
            average_by_student >= 7.,
            average_by_student >= 5.
        ],
        [1.5, 1.4, 1.2, 1.],
        default=0.
    )

    if numpy.sum(weights) > 0:
        scholarship = fund*weights/numpy.sum(weights)
    else:
        scholarship = numpy.zeros(len(students))

    print(numpy.column_stack((students, numpy.round(scholarship, 2))))

if __name__ == "__main__":
    main()
