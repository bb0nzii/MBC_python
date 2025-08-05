'''
Python Conditions and statements => if else elif (자바스크립트에서는 else if인데 파이썬에서만 elif)
파이썬의 조건문과 문

연산자
같음 : a == b
같지 않음 : a != b
보다 작음 : a < b
이하 : a <= b
보다 큼 a >b
보다 크거나 같음 a>= b (선택지가 두 개라는 의미)
'''

#if else는 논리적인 조건을 지원하여 개발자에게 상황에 맞게 실행할 수 있는 방법을 제공

a = 33
b = 33
if b > a:
    print("학원에 갈까")
elif b == a:
    print("비가 오는데? what?")
else:
    print("할게 많거든 학원가야 돼")