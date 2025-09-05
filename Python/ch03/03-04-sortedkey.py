# 프로그래밍 언어와 개발년도를 튜플로 리스트 구성 
pl = [('basic', 1964), ('java', 1995), ('kotlin', 2016), ('python', 1991), ('c', 1972)]

# 리스트의 원 순서로 
print(pl)
# 프로그래밍 언어의 알파벳 순으로 정렬
print(sorted(pl))

# 프로그래밍 언어의 알파벳 순으로 정렬
print(sorted(pl, key= lambda lang: lang[0]))
# 프로그래밍 언어의 개발 순으로 정렬
print(sorted(pl, key= lambda lang: lang[1]))
# 프로그래밍 언어의 이름 길이 순으로 정렬
print(sorted(pl, key= lambda lang: len(lang[0])))
