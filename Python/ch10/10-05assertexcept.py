# %% 코딩 예제 10-05assertexcept.py
def check_age(age):
    """
    나이가 18세 이상인지 확인하고, 18세 미만인 경우 예외를 발생시킵니다.

    Args:
        age (int): 나이

    Returns:
        str: "성인" 또는 "미성년자"
    """
    assert age >= 18, "나이는 18세 이상이어야 합니다."
    
    return "성인"

def main():
    try:
        user_age = int(input("나이를 입력하세요: "))
        result = check_age(user_age)
        print(f"당신은 {result}입니다.")

    except ValueError:
        print("유효한 나이를 입력해주세요.")

    except AssertionError as e:
        print(e)

if __name__ == "__main__":
    main()
