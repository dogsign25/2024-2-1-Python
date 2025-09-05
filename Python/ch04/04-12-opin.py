# 1. 가족 구성원 목록을 튜플로 저장
family_members = ('Alice', 'Bob', 'Charlie')

# 2. 가족 구성원 중에 'Charlie'가 있는지 확인
search_name = 'Charlie'
if search_name in family_members:
    print(f"{search_name}은(는) 가족 구성원입니다.")
else:
    print(f"{search_name}은(는) 가족 구성원이 아닙니다.")

# 3. 가족의 지출 내역을 리스트로 저장
expenses = [('Alice', 50), ('Bob', 30), ('Charlie', 20)]

# 4. 'Bob'의 지출 내역 찾기
search_name = 'Bob'
for member, amount in expenses:
    if member == search_name:
        print(f"{search_name}의 지출 내역: ${amount}")
