from fontTools.ttLib.woff2 import bboxFormat


class MyClass:
    x = 5 #프로퍼티

p1 = MyClass() #p1은 객체
#임의의 변수 p1은 부모인 MyClass를 상속받음
print(p1.x)
#ex) 유산을 물려주지 않고 스킬을 물려줌

class Person:
    def __init__(self, name, age): #파이썬의 함수
        self.name = name
        self.age = age

bbo = Person("BBON-ZI", 23) #객체
print("내 이름은", bbo.name, "이고 나이는", bbo.age, "입니다")

what = '''
파이썬은 객체지향 프로그래밍 언어
- 파이썬의 거의 모든 것은 속성과 메소드를 갖춘 객체
- 클래스는 객체 생성자나 객체를 만드는 청사진과 같음
'''
print(what)