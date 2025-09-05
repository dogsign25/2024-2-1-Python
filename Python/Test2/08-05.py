'''
다음 내용을 참고해 표준 입력한 메뉴 숫자로 여행 가계부를 작성하도록 '여행 가계부 관리' 프로그램을 작성하시오
-비용 내용과 금액을 쌍으로 관리
-모든 금액을 순회하는 제너레이터 generator를 사용해 총 비용 금액 계산에 내장 함수 sum(generator) 활용
'''

def show_expenses(expenses):
    print("\n여행 가계부:")
    [print(f"{i + 1}. {item[0]}: {item[1]:.2f} 원") for i, item in enumerate(expenses)]
    total = sum(item[1] for item in expenses)
    print(f"전체 비용: {total} 원\n")

trip_expenses =[]

while(True):
    print("1. 비용추가")
    print("2. 여행 가계부 보기")
    print("3. 종료")
    choice = input("선택")

    if choice == '1':
        expense = input("비용 내용과 금액(예:'식사 5000')")
        description, amount = expense.split()
        trip_expenses.append((description, float(amount)))
    elif choice == '2':
        show_expenses(trip_expenses)
    elif choice == '3':
        break
