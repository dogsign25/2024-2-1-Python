# %% 코딩 예제 07-14cumsumscatter.py
import numpy as np
import matplotlib.pyplot as plt

data1 = np.random.randn(100).cumsum() # 누적 값
data2 = np.random.randn(100)

plt.plot(figsize=(5, 2.7))
plt.plot(data1 + 40, color='blue', linewidth=3, linestyle=':')
plt.plot(np.cumsum(data2), 'm:', linewidth=2) # 누적 값
plt.scatter(data1*10, data2*10, c='cyan') # 산점도 그리기
