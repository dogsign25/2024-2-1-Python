'''
다음 내용을 참고해 표준 입력한 숫자에서 홀수만을 추출해 합을 구하는 프로그램을 작성하시오
- 내장함수 sum()과 filter() 사용
- 0이면 출력하고 종료
'''

lst = []
while(True):
    num = int(input("숫자를 입력하시오 (0 입력시 종료) : "))
    if num == 0:
        break
    lst.append(num)

odd_sum = sum(filter(lambda x : x%2==1,lst))
print(f'홀수 숫자들의 합: {odd_sum}')

''' 정답
# %% 4 Challenge Programming
def sum_of_odd_numbers():
    numbers = []
    while True:
        try:
            num = int(input("숫자를 입력하세요 (0 입력 시 종료): "))
            if num == 0:
                break
            numbers.append(num)
        except ValueError:
            print("올바른 숫자를 입력하세요.")

    odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
    return sum(odd_numbers)

odd_sum = sum_of_odd_numbers()

if odd_sum:
    print("홀수 숫자들의 합:", odd_sum)
else:
    print("홀수 숫자가 없거나 입력이 없습니다.")

'''