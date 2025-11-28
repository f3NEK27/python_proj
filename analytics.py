import csv
from typing import List, Dict


class Student:
    def __init__(self, name: str, grades: List[int]):
        self.name = name
        self.grades = grades

    def average(self) -> float:
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)


def read_students(path: str) -> List[Student]:
    students = []
    try:
        with open(path, encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) < 2:
                    continue
                name = row[0]
                grades = list(map(int, row[1:]))
                students.append(Student(name, grades))
        return students
    except FileNotFoundError:
        print("Ошибка: файл не найден.")
        return []
    except ValueError:
        print("Ошибка: неверный формат оценок.")
        return []


def get_best_student(students: List[Student]) -> Student | None:
    if not students:
        return None
    return max(students, key=lambda s: s.average())


def group_statistics(students: List[Student]) -> Dict[str, float]:
    return {
        "count": len(students),
        "group_avg": sum(s.average() for s in students) / len(students)
        if students else 0.0
    }


def main():
    students = read_students("students.csv")
    stats = group_statistics(students)

    print("Статистика группы:", stats)

    best = get_best_student(students)
    if best:
        print("Лучший студент:", best.name, "с оценкой", best.average())


if __name__ == "__main__":
    main()
