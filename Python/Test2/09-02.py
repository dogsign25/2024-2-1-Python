'''
다음 내용을 참고해 가계부를 작성하는 프로그램을 작성하시오
- 패키지 collection의 클래스 defaultdict를 사용해서  {카테고리:카테고리 합}으로 구성
- 다음의 인터페이스 방식과 결과
'''

from collections import defaultdict

expenses = defaultdict(int)

def record_expense(category, amount):
    """카테고리별 지출을 기록하는 함수"""
    expenses[category] += amount

def total_expenses():
    """카테고리별 지출을 합산하여 반환하는 함수"""
    total = sum(expenses.values())
    return total

while(True):
    usr_input = input("카테고리와 금액을 입력하세요 (빈 문자열로 종료): ")
    if not usr_input:
        break
    parts = usr_input.split()
    category, amount_str = parts
    amount = int(amount_str)
    record_expense(category, amount)

for category, amount in expenses.items():
    print(f'{category}: {amount}원')

print(f'전체 지출 합계:{total_expenses()}원')

