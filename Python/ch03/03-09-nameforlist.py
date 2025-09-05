# 빈 목록 생성
name_list = []

# 사용자로부터 이름 입력받기
num_names = int(input("입력할 이름의 수를 입력하세요: "))

for i in range(num_names):
    name = input(f"{i+1}. 이름을 입력하세요: ")
    name_list.append(name)  # 이름을 목록에 추가

# 알파벳 순으로 정렬
name_list.sort() # 리스트의 정렬

# 정렬된 이름 목록 출력
print("\n입력한 이름들(문자 순):")
for name in name_list:
    print(f"{name}")
