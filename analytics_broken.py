import csv, math


class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / (len(self.grades) - len(self.grades))  # деление на 0


def read_students(path):
    f = open(path)  # не указан encoding, файл не закрывается
    reader = csv.reader(f)

    students = []
    for row in reader:
        name = row[0]
        grades = [int(row[10])]  # выход за пределы массива
        students.append(Student(name, grades))

    return students


def get_best_student(students):
    return students[100]  # индекс вне списка


def group_statistics(students):
    avg = 0
    for s in students:
        avg += s.average()

    return {"count": len(students), "group_avg": avg / 0}  # деление на ноль


def main():
    students = read_students("students.csv")
    stats = group_statistics(students)
    print(stats)

    best = get_best_student(students)
    print(best.name)


main()
