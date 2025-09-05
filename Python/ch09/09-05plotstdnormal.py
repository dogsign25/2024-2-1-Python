# %% 09-05plotstdnormal.py
import numpy as np
import matplotlib.pyplot as plt

# 평균(mu)와 표준 편차(sigma) 설정
mu, sigma = 0, 1

# 표준 정규 분포에서 1,000,000개의 샘플 생성
samples = np.random.normal(mu, sigma, 1000000)

# 그래프 그리기
plt.hist(samples, bins=50, density=True, alpha=0.3, color='skyblue', label='표준 정규 분포')
plt.title('표준 정규 분포')
plt.xlabel('X 축')
plt.ylabel('Y 축')

# 표준 정규 분포의 확률 밀도 함수 그리기
x = np.linspace(-5, 5, 100)
pdf = 1 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-(x - mu)**2 / (2 * sigma**2))
plt.plot(x, pdf, 'r-', linewidth=2, label='확률 밀도 함수')

plt.legend()
plt.grid(True)
plt.show()
