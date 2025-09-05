# %% 코딩 예제 09-03lottosimulation.py
import random

def generate_lotto_numbers():
    # 1에서 45까지의 숫자 중 6개를 무작위로 선택하여 반환
    return random.sample(range(1, 46), 6)

def check_lotto_numbers(user_numbers, winning_numbers):
    # 사용자 번호와 당첨 번호를 비교하여 일치하는 번호 개수를 반환
    return len(set(user_numbers) & set(winning_numbers))

def lotto_simulation():
    # 사용자로부터 로또 번호 입력 받기
    user_input = input("로또 번호 6개를 띄어쓰기로 구분해서 입력하세요: ")
    user_numbers = [int(num) for num in user_input.split()]

    if len(user_numbers) != 6 or any(num < 1 or num > 45 for num in user_numbers):
        print("올바른 번호를 입력하세요 (1에서 45까지의 숫자, 6개 입력).")
        return

    # 당첨 번호 생성
    winning_numbers = generate_lotto_numbers()

    # 당첨 여부 확인
    matched_numbers = check_lotto_numbers(user_numbers, winning_numbers)

    # 결과 출력
    if matched_numbers == 6:
        print("로또 1등에 당첨되었습니다! 축하합니다!")
    elif matched_numbers >= 3:
        print(f"{matched_numbers}개의 번호를 맞추셨습니다. 당첨금을 수령하세요!")
    else:
        print("아쉽지만 아무 번호도 맞추지 못했습니다. 다음 기회에 다시 도전해보세요.")

    print(f'로또 당첨번호: {sorted(winning_numbers)}')
    print(f'로또 당신번호: {sorted(user_numbers)}')

if __name__ == "__main__":
    print("로또 복권 당첨 시뮬레이션을 시작합니다.")
    lotto_simulation()
