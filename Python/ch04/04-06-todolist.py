# 1. 할일 목록을 리스트로 생성
todo_list = ["공부하기", "운동하기", "식사하기", "독서하기"]

# 2. 할일 목록 출력
print("할일 목록:")
for task in todo_list:
    print(task)

# 3. '식사하기' 항목 제거
todo_list.remove("식사하기")

# 4. '운동하기' 항목 팝 (인덱스 1의 항목)
popped_task = todo_list.pop(1)

# 5. '쇼핑하기' 항목을 리스트의 끝에 추가
todo_list.append("쇼핑하기")

# 6. '공부하기' 항목을 리스트의 첫 번째 위치에 삽입
todo_list.insert(0, "코딩하기")

# 7. 새로운 할일 목록 확장
new_tasks = ["영화 보기", "친구 만나기"]
todo_list.extend(new_tasks)

# 8. 수정된 할일 목록 출력
print("\n수정된 할일 목록:")
for task in todo_list:
    print(task)

# 9. 할일 목록의 길이 확인
task_count = len(todo_list)
print(f"\n할일 목록의 길이: {task_count}개")
