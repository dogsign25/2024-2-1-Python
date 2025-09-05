# %% 코딩 예제 02-06-setfrozenset.py 색상을 처리하는 집합
# Set 예제, 중복된 "red"는 하나로 취급됨
colors_set = {"red", "blue", "green", "red"}  
print("Set:", colors_set)  # 출력: {"blue", "green", "red"}

colors_set.add("yellow")
print("Set after adding:", colors_set)  
colors_set.remove("green")
print("Set after removing:", colors_set)  

# Frozenset 예제
immutable_colors = frozenset(["red", "green", "blue"])
print("Frozenset:", immutable_colors)  

try:
    # 불변 객체이므로 추가할 수 없음
    immutable_colors.add("yellow")  
except AttributeError as e:
    # 출력: AttributeError: 'frozenset' object has no attribute 'add'
    print("AttributeError:", e)  