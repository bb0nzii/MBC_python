'''파이썬 수학'''

#최대값과 최소값
x = min(5, 10, 25)
y = max(5, 10, 25)
print(x, y)

#abs()함수는 지정된 숫자의 절대값(양수) | 앱솔루트
x = abs(-7.325)
print(x)

#pow(파워) : 제곱근 | 4, 3 = 4^3
e = pow(4, 3)
print(e)

#수학함수를 사용할 때는 import math를 해야 함
import math
x = math.sqrt(64)
print(x) #8

#올림(무조건 올리는 것)과 내림(무조건 내리는 것)
x = math.ceil(1.4) #2
y = math.floor(1.9) #1
print(x, y)

#파이
t = math.pi
print(t)