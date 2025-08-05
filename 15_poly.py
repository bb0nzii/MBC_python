'''
Polymorphism : 다형성
- 다형성이라는 단어는 "여러 형태"를 의미
- 프로그래밍에서는 "여러 객체나 클래스에서 실행될 수 있는 동일한 이름의 매소드/함수/연산자"를 의미

oop에 속하는 것
오브젝트 오리엔티드 프로그램 = 객체지향

ex) 돼지는 꿀꿀 강아지는 멍멍 고양이는 냐옹
    공통점 : 동물의 소리
    이 공통점을 여러 개로 파생시켜서 사용할 수 있게끔 하는 것
'''

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    #생성하는 기능

    def move(self):
        print("Let's Drive!!!!!")
    #말하는(프린트하는) 기능


class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Let's GOOOO!!!!!!")


class AirPlane:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Let's Fly!!!!!")


#클래스는 객체를 만들기 위한 금형
#클래스에 생성자를 기반으로 객체 생성
myCar = Car("Ford", "Mustang")
myBoat = Boat("Ibiza", "Touring 20")
myAirPlane = AirPlane("Boeing", "747")

for x in (myCar, myBoat, myAirPlane):
    x.move()