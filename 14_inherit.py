inH = '''
Phython Inheritance 상속
- 부모클래스는 상속시키는 클래스로, 기본클래스라고 함
- 자식클래스는 부모클래스로부터 상속받는 클래스로, 파생클래스라고 함
'''
print(inH)

class Pr:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname
    #1) 클래스 패런츠가 생성자로 성과 이름의 틀을 만듦(유산)
    def printname(self):
        print(self.firstname, self.lastname)

anyOne = Pr("nzi","bbo")
anyOne.printname()

class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname
        
    def talking(self):
    #talking은 그냥 함수명 지은 거임
        print(self.firstname, self.lastname)

class Child(Person):
    pass

q = Child("윤지", "뽀")
q.talking()