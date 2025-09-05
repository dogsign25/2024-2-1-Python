# 할 일 목록을 저장할 빈 리스트 생성
todo_list = []

while True:
    print("할 일 목록을 관리하는 프로그램입니다.")
    print("1. 할 일 추가")
    print("2. 할 일 목록 보기")
    print("3. 프로그램 종료")
    
    choice = input("선택할 옵션을 입력하세요 (1/2/3): ")
    
    if choice == '1':
        task = input("추가할 할 일을 입력하세요: ")
        todo_list.append(task)  # 할 일을 리스트에 추가
        print(f"'{task}'를 할 일 목록에 추가했습니다.")
    
    elif choice == '2':
        print("\n할 일 목록:")
        for task in todo_list:
            print(f"{task}")
    
    elif choice == '3':
        print("프로그램을 종료합니다.")
        break  # 반복문 종료
    
    else:
        print("올바른 옵션을 선택하세요.")
    
    print()  # 공백 줄을 추가하여 출력을 구분합니다.
