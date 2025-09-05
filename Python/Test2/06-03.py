#다음을 참고하여 표준 입력으로 받은 개수만큼의 피보나츠 수열의 목록을 출력하는 프로그램을 작성하시오
# 0,1로 시작하는 피보나츠 수열: f(n) = f(n-1) + f(n-2)

def fibonacci(n):
    fibo = [0,1]
    while len(fibo) < n:
        next_fibo = fibo[-2] + fibo[-1]
        fibo.append(next_fibo)
    return fibo

n = int(input("피보나치 수열(0,1,...) n개 출력, 2이상 정수 입력 >>"))
if n < 2:
    print("2보다 높은 정수 입력")
else:
    result = fibonacci(n)
    print(f'{n}개의 피보나치 수열: {result}')