import random
import statistics

def generate_random_data(size, min_value, max_value):
    data = [random.uniform(min_value, max_value) for _ in range(size)]
    return data

def calculate_statistics(data):
    mean = statistics.mean(data)  # 평균 계산
    median = statistics.median(data)  # 중앙값 계산
    stdev = statistics.stdev(data)  # 표준편차 계산
    return mean, median, stdev

if __name__ == "__main__":
    size = int(input("난수 데이터 크기를 입력하세요: "))
    min_value = float(input("난수의 최소값을 입력하세요: "))
    max_value = float(input("난수의 최대값을 입력하세요: "))

    if size < 2:
        print("적어도 두 개 이상의 데이터가 필요합니다.")
    else:
        random_data = generate_random_data(size, min_value, max_value)
        mean, median, stdev = calculate_statistics(random_data)
        print(f"생성된 난수 데이터: {random_data}")
        print(f"평균: {mean:.2f}")
        print(f"중앙값: {median:.2f}")
        print(f"표준편차: {stdev:.2f}")