
students = [
    {"name": "Ali", "score": 17},
    {"name": "Sara", "score": 19},
    {"name": "Reza", "score": 15},
    {"name": "Mina", "score": 18}
]


def get_score(student):
    return student["score"]


sorted_students = sorted(
    students,
    key=get_score,
    reverse=True
)


print("Students sorted by score:")

for student in sorted_students:
    print(student["name"], student["score"])
