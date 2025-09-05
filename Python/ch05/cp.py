sample_dict = {'a': 100, 'b': 200, 'c': 300}

# 사용자로부터 값을 입력 받음
value_to_check = int(input("확인할 값을 입력하세요: "))

# 사전에 값이 있는지 확인
if value_to_check in sample_dict.values():
    print(f"{value_to_check} (은)는 사전에 포함되어 있습니다.")
else:
    print(f"{value_to_check} (은)는 사전에 포함되어 있지 않습니다.")
