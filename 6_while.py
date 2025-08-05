i = 1 #start index(1부터 시작)
while i <= 6: #i가 6보다 작거나 같을 때까지 i는 개별증가
    print(i)
    i += 1 #지정된 범위까지 1씩 증가해라

#break 조건이 참이더라도 루프를 중지해라

q = 0
while q < 7:
    print(q)
    if (q == 3): #만약 개별 중에 3과 같다면 루프를 중지해라
        break
    q += 1

#continu : 지정한 엘리먼트를 건너뛰고 다음 엘리먼트로 넘어가라
print("===================================")
w = 0
while w < 5:
    w += 1
    if w == 2:
        continue
    print(w)

#else : else문을 사용하면 조건이 더 이상 참이 아닐 때 코드블럭을 한 번 더 실행할 수 있음

i = 3
while i < 7:
    print(i)
    i += 1
else:
    print("seven")

'''
파이썬루프(javascript, react, vue, java ...)
- 파이썬에는 두 개의 기본 루프 명령어가 있음
- for루프
- while루프
루프를 실행하면 조건이 참인 동안 일련의 명령문을 수행할 수 있음
'''