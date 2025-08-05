import matplotlib.pyplot as plt #그래프 그리는 모듈
import numpy as np #숫자에 관련된 파이썬 library

y = np.array([35,25,25,15])
#단일 변수에 여러 값을 사용할 때 쓰는 솔루션은 array(배열)이다.

plt.pie(y) # y변수로 그려라
plt.show()