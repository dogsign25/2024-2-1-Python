# %% 코딩 예제 06-07managesetmenu.py
# 1. 사용자 메뉴 추가 함수
def add_menu(menu_name):
    if menu_name not in menu_set:
        menu_set.add(menu_name)
        print(f"{menu_name}가(이) 메뉴에 추가되었습니다.")
    else:
        print(f"{menu_name}는(은) 이미 메뉴에 존재합니다.")

# 2. 사용자 메뉴 삭제 함수
def remove_menu(menu_name):
    if menu_name in menu_set:
        menu_set.remove(menu_name)
        print(f"{menu_name}가(이) 메뉴에서 삭제되었습니다.")
    else:
        print(f"{menu_name}는(은) 메뉴에 존재하지 않습니다.")

# 3. 음식 메뉴를 저장할 빈 set 생성
menu_set = set()

# 4. 초기 메뉴 목록 추가
menu_set.add("피자")
menu_set.add("스파게티")
menu_set.add("햄버거")

# 5. 초기 메뉴 목록 출력
print("현재 메뉴 목록:", menu_set)

# 6. 사용자가 메뉴 추가 및 삭제
add_menu("스시")
add_menu("피자")
remove_menu("햄버거")

# 7. 최종 메뉴 목록 출력
print("최종 메뉴 목록:", menu_set)
