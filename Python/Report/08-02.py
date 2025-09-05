# 원 가격에서 할인한 가격 항목을 가지는 리스트 컴프리헨션

org_prices = [3200, 65000, 43000]
off_rate = .2

final_prices = [i * (1-off_rate) for i in org_prices]
print(final_prices)

final_prices = [i * (1-off_rate) for i in org_prices if i>= 10000]
print(final_prices)