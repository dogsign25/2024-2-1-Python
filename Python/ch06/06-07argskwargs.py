# %% 코딩 예제 06-07argskwargs.py
# 주문 정보를 저장하는 사전
orders = []

# 함수를 사용하여 주문을 추가하는 기능
def add_order(item, *options, **special_requests):
    global orders
    order = {"item": item, "options": options, "special_requests": special_requests}
    orders.append(order)

# 함수를 사용하여 주문 목록을 출력하는 기능
def display_orders():
    global orders
    for i, order in enumerate(orders, 1):
        print(f"주문 {i}:")
        print(f"항목: {order['item']}")
        if order['options']:
            print("옵션:", ", ".join(order['options']))
        if order['special_requests']:
            print("특별 요청:")
            for key, value in order['special_requests'].items():
                print(f"- {key}: {value}")
        print("\n")

# 주문 추가
add_order("피자", "치즈", "페퍼로니", 소스="바베큐", 요구사항="양파 빼고")
add_order("스테이크", "미디웰", 소스="마늘버터", 추가사이드="감자튀김")
add_order("샐러드", "시저", 추가재료="치킨")

# 주문 목록 출력
print("주문 목록:")
display_orders()
