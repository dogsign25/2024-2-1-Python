# %% 코딩 예제 06-05converttemperature.py
# 온도 변환 함수
def celsius_to_fahrenheit(celsius):
    """섭씨 온도를 화씨 온도로 변환하는 함수입니다.

    매개변수:
        celsius (float): 섭씨 온도입니다.

    반환값:
        float: 화씨 온도입니다.

    예제:
        >>> celsius_to_fahrenheit(0)
        32.0
    """
    return celsius * 1.8 + 32 # 섭씨 온도에 1.8을 곱하고 32를 더하여 화씨 온도를 반환합니다.

def fahrenheit_to_celsius(fahrenheit):
    """화씨 온도를 섭씨 온도로 변환하는 함수입니다.

    매개변수:
        ...
        fahrenheit (float): 화씨 온도입니다.

    반환값:
        float: 섭씨 온도입니다.

    예제:
        >>> fahrenheit_to_celsius(32)
        0.0
    """
    return (fahrenheit - 32) / 1.8 # 화씨 온도에서 32를 빼고 1.8로 나누어 섭씨 온도를 반환합니다.

def convert_temperature(temp, unit="C"):
    """온도와 단위를 받아서 다른 단위로 변환하는 함수입니다.

    매개변수:
        temp (float): 온도입니다.
        unit (str): 단위입니다. "C" 또는 "F" 중 하나여야 합니다. 기본값은 "C"입니다.

    반환값:
        tuple: 변환된 온도와 단위를 튜플로 반환합니다.

    예외:
        "C" 또는 "F" 가 아니면: 'unit이 "C" 또는 "F"가 아닌 경우 발생합니다.'를 반환합니다.

    예제:
        >>> convert_temperature(0)
        (32.0, 'F')
        >>> convert_temperature(32, 'F')
        (0.0, 'C')
    """
    if unit == "C": # unit이 "C"인 경우
        return celsius_to_fahrenheit(temp), "F" 
    elif unit == "F": # unit이 "F"인 경우
        return fahrenheit_to_celsius(temp), "C" 
    else: # unit이 "C"나 "F"가 아닌 경우
        return "unit은 'C' 또는 'F'여야 합니다." 

# 섭씨 0도를 화씨로 변환합니다. 결과: (32.0, 'F')
print(convert_temperature(0)) 
# 화씨 32도를 섭씨로 변환합니다. 결과: (0.0, 'C')
print(convert_temperature(32, 'F')) 
# 켈빈 100도를 변환하려고 합니다. 결과: "unit은 'C' 또는 'F'여야 합니다."
print(convert_temperature(100, 'K'))
