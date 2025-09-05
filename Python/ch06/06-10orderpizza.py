# %% 코딩 예제 06-10orderpizza.py
# 피자 주문 함수 정의
def order_pizza(size, sauce, /, *toppings):
    print(f"\n{size} 크기의 피자 주문이 완료되었습니다.")
    print("토핑: ", end="")
    for topping in toppings:
        print(topping, end=", ")
    print(f"\n소스: {sauce}\n")

# 사용자로부터 주문 정보 입력 받음
print("피자 주문을 시작합니다.")
size = input("피자 크기 (소, 중, 대): ")

# 피자 토핑 입력
print("토핑을 입력하세요 (콤마로 구분): ")
topping_input = input()
toppings = topping_input.split(',')

# 소스 선택th
sauce = input("소스 선택 (토마토, 바베큐, 크림): ")
# 피자 주문 함수 호출
order_pizza(size, sauce, *toppings)
