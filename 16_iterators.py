'''
파이썬 반복자
- 반복자 : 셀 수 있는 개수의 값을 담고 있는 객체
        → 반복이 가능한 객체로 모든 값을 탐색할 수 있음
- 메소드 : __iter__() , __next__() 구현
- 리스트, 튜플, 딕셔너리, 셋은 모두 반복 가능한 객체
'''

mytuple = ("a", "b", "c")
myit = iter(mytuple)
#개별반복↑
print(next(myit))
print(next(myit))
print(next(myit))

print("---------------------------------------------------")

myAE = "winter"
myit = iter(myAE)
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))

print("---------------------------------------------------")

#편리한 반복은 forEach
#예를 들어 내가 검색하는 데 지정한 만큼은 검색이 되어야 하기 때문에 반복문을 사용함
mystr = "karina"
for x in mystr:
    print(x)

print("---------------------------------------------------")

class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self
    def __next__(self):
        #반복을 중지하고 싶을 때 가정법을 사용
        if self.a <=20:
            x = self.a
            self.a += 1 #다음은 1씩 증가
            return x #지정이 안 되어 있어서
        else:
            raise StopIteration

myChild = MyNumbers()
myiter = iter(myChild)

for x in myiter:
    print(x)

'''
print(next(myiter))
print(next(myiter))
print(next(myiter))
'''