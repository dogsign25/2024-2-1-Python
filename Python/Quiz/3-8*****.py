def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

num = int(input("정수를 입력하시오 >>"))
print()

print(f"2부터 {num}까지의 소수 :")
for i in range(2 , num+1):
    if is_prime(i):
        print(i,end=" ")
