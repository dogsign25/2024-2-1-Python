# %% 코딩 예제 06-06namedargument.py
def greet(name, greeting, farewell):
    return f"{greeting}, {name}! {farewell}!"

# 위치 인자 사용
result = greet("Aice", "안녕", "잘 지내~~~")
print(result)  

# 키워드 인자 사용
result = greet(name="Bob", greeting="안녕", farewell="잘 가")
print(result)  

# 혼합 사용
result = greet("Charlie", greeting="안녕", farewell="잘 가")
print(result)  # 출력: "안녕, Charlie! 잘 가!"
