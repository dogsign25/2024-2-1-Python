'''
다음 내용을 참고해 모듈 calculate를 import로 불러와 할인된 가격과 세금을
다음과 같이 출력되는 프로그램을 작성하시오
-두개 파일 calculate.py, main.py
-모듈 calculate: 원가격 original_price, 할인 비율 discount_percent
-calculate_discounted_price(original_price,discount_percent)
-스크립트 main: calculator를 import하여 다음을 출력
'''
from calculate import calculate_discounted_price,calculate_tax

original_price = 30000
discount_rate = 20
discounted_price = calculate_discounted_price(original_price, discount_rate)
print(f"원가격: {original_price}원")
print(f"할인율: {discount_rate}%")
print(f"할인된 가격: {discounted_price:.2f}원")
print()

price = 1880000
tax_rate = 9
tax_amount = calculate_tax(price, tax_rate)
print(f"소득: {price}원")
print(f"소득세율: {tax_rate}%")
print(f"소득세: {tax_amount:.2f}원")