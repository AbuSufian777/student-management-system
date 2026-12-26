import math


def check_mark(mark):
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("mark must be a number")
    if not math.isfinite(mark) or mark < 0 or mark > 100:
        raise ValueError("mark must be between 0 and 100")
    return float(mark)


def grade_and_point(mark):
    mark = check_mark(mark)
    if mark >= 90:
        return "A+", 4.0
    if mark >= 80:
        return "A", 3.75
    if mark >= 70:
        return "B", 3.0
    if mark >= 60:
        return "C", 2.5
    if mark >= 50:
        return "D", 2.0
    return "F", 0.0


def student_report(name, marks):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must not be empty")
    if not isinstance(marks, dict) or len(marks) == 0:
        raise ValueError("marks must not be empty")

    subjects = {}
    total = 0.0
    total_point = 0.0
    highest_subject = None
    highest_mark = None
    lowest_subject = None
    lowest_mark = None

    for subject, mark in marks.items():
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("subject name must not be empty")
        clean_subject = subject.strip()
        if clean_subject in subjects:
            raise ValueError("subject name must not repeat")
        clean_mark = check_mark(mark)
        grade, point = grade_and_point(clean_mark)
        subjects[clean_subject] = {
            "mark": clean_mark,
            "grade": grade,
            "point": point,
        }
        total = total + clean_mark
        total_point = total_point + point
        if highest_mark is None or clean_mark > highest_mark:
            highest_subject = clean_subject
            highest_mark = clean_mark
        if lowest_mark is None or clean_mark < lowest_mark:
            lowest_subject = clean_subject
            lowest_mark = clean_mark

    count = len(subjects)
    average = total / count
    gpa = total_point / count
    overall_grade, overall_point = grade_and_point(average)

    return {
        "name": name.strip(),
        "subjects": subjects,
        "total": total,
        "average": round(average, 2),
        "gpa": round(gpa, 2),
        "overall_grade": overall_grade,
        "highest_subject": highest_subject,
        "highest_mark": highest_mark,
        "lowest_subject": lowest_subject,
        "lowest_mark": lowest_mark,
    }


def print_report(report):
    print("Name:", report["name"])
    for subject, result in report["subjects"].items():
        print(subject, "-", result["mark"], "-", result["grade"])
    print("Total:", report["total"])
    print("Average:", report["average"])
    print("GPA:", report["gpa"])
    print("Overall grade:", report["overall_grade"])
    print("Highest:", report["highest_subject"], report["highest_mark"])
    print("Lowest:", report["lowest_subject"], report["lowest_mark"])


if __name__ == "__main__":
    sample = student_report(
        "Sufian",
        {"Math": 92, "English": 85, "Programming": 78},
    )
    print_report(sample)
