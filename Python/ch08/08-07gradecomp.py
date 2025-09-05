#%% 예제 코딩 08-07gradecomp.py
# 학생의 이름과 성적을 사전으로 만든 리스트
students = [
    {"name": "홍길동", "score": 85},
    {"name": "전지현", "score": 70},
    {"name": "양수경", "score": 95},
    {"name": "김슬기", "score": 65},
    {"name": "김한국", "score": 90}
]

# 성적이 70 이상인 학생은 Pass로, 미만인 학생은 Fail로 값을 지정한 사전 생성
passing_students = {
    student["name"]: "Pass" if student["score"] >= 70 else "Fail"
    for student in students
}
print(passing_students)
