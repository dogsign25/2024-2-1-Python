'''
다음을 내용을 참고해 표준 입력의 정수 목록에서 양수만 필터링하고  
해당 양수들을 제곱한 목록을 출력하는 프로그램을 작성하시오
- 함수 filter()로 정수 목록에서 양수를 추출
'''

input_lst = input("정수 리스트를 입력하시오(공백으로 구분) : ")
lst = list(map(int,input_lst.split()))

postive_squares = [x ** 2 for x in filter(lambda x: x > 0 ,lst)]

print("양수의 제곱값")
print(postive_squares)
