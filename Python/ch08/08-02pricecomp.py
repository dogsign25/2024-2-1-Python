# %% 코딩 예제 08-02pricecomp.py
# 원 가격에서 할인한 가격 항목을 가지는 리스트 컴프리헨션 
org_grices = [3200, 65000, 43000]
off_rate = .2

## 할인 항목 리스트 컴프리헨션 
final_prices = [i * (1-off_rate) for i in org_grices]
print(final_prices)

## 만원 이상인 가격에 대해 할인 항목 리스트 컴프리헨션 
final_prices = [i * (1-off_rate) for i in org_grices if i >= 10000]
print(final_prices)
