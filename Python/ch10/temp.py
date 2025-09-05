try:
    index = int(input('1에서 5까지 번호를 선택하세요 > '))

    if 0 <= index <= 5:
        print(f"번호 '{index}': 할 일이 완료되었습니다.")
    else:
        print("유효하지 않은 할 일 번호입니다.")

except ValueError:
    print("올바른 숫자를 입력하세요.")

else:
    print('잘 실행되었습니다.')

finally:
    print('예외처리가 잘 되는군요!')
