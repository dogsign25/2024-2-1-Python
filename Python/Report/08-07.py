# 이름을 키로, 성적을 부여하는 딕셔너리 컴프리헨션

students = [
    {"name":"홍길동","score":85},
    {"name":"전지현","score":70},
    {"name":"양수경","score":95},
    {"name":"김슬기","score":65},
    {"name":"김한국","score":90},
]

passing_student = {
    student["name"]:"Pass" if student["score"] >= 70 else "Fail"
    for student in students
}
print(passing_student)
