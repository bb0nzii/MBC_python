'''
arrays는 단일변수에 여러값을 담을 때 사용
일반적으로 자바스크립트에는 array가 존재하나 파이썬은 array가 없음
그래서 리스트로 대체함
만약 파이썬에서 array를 사용하려면 Numpy를 설치해야 함
'''

cars = ["merecedes", "bmw", "ford"]
print(cars)

#배열의 요소 추가 : append() - 오른쪽에 추가
cars.append("HYEONDAE")
print(cars)

#배열에서 요소 제거 : pop()과 인덱스 번호 사용
cars.pop(1)
print(cars)

#배열의 요소에 접근하기 인덱스 번호로 참조 | 0,1,2
x = cars[0]
y = cars[1]
z = cars[2]
print(x,y,z)

#배열의 길이(사이즈가 아니라 개수임) length => len
q = len(cars)
print(q)

#가로가 아닌 지정된 범위만큼 블럭(=줄바꿈)으로 출력할 때 for문을 사용
for m in cars: #forEach 객체를 출력할 때
    print(m)

'''
배열의 매소드
- append() : 새로 추가(오른쪽 끝으로 감, 배열 제일 마지막인 듯?)
- clear() : 모든 요소를 제거
- copy() : 복사
- count() : 지정된 값을 갖는 개수를 리턴
- extend() : 리스트에 리스트를 추가
- index() : ex) one two one 순서의 배열이면 0번에 인덱싱이 지정되어 있음
- insert() : 인덱스를 지정해서 삽입  ex) cars.insert(3, "sm")이면 네 번째에 추가됨
- pop() : 지정한 인덱스 요소를 제거
- remove() : 동일한 값이 여러 개 있을 때 그 첫 번째 엘리먼트만 제거
- reverse() : 순서를 반대로 바꿈!
- sort() : [f,c,e,b,a,d] 뒤죽박죽인 순서를 건제순, 알파벳순 등 다양한 순서대로 정렬시킴
'''