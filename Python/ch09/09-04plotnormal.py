# %% 09-04plotnormal.py
import numpy as np
import matplotlib.pyplot as plt

# 한글 처리
plt.rcParams['font.family'] ='Malgun Gothic'
plt.rcParams['axes.unicode_minus'] =False

# 정규분포 함수
def normal_pdf(x, mu, sigma):
    return 1 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-(x - mu)**2 / (2 * sigma**2))

# x 값 범위 설정
x = np.linspace(-5, 5, 1000)  

# 4개의 정규분포의 평균과 표준편차 설정
parameters = [(0, 1, "평균: 0, 표준편차: 1"),
              (0, 2, "평균: 0, 표준편차: 2"),
              (0, 0.5, "평균: 0, 표준편차: 0.5"),
              (-1, 1, "평균: -1, 표준편차: 1")]

# 4개의 정규분포의 그림 색상 설정
colors = ['r', 'g', 'b', 'y']

# 전체 그림 크기 지정
plt.figure(figsize=(10, 6))

# 4개의 정규분포 그리기
for i, (mu, sigma, label) in enumerate(parameters):
    pdf = normal_pdf(x, mu, sigma)
    plt.plot(x, pdf, color=colors[i], label=label)

# 제목과 축 레이블 쓰기
plt.title('다양한 정규 분포')
plt.xlabel('X 축')
plt.ylabel('Y 축')
plt.legend()
plt.grid(True)
plt.show()
