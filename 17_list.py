pythonList = '''
<데이터 컬렉션을 저장하는 데 사용되는 4가지 내장 데이터>
- pythonList [] : 파이썬에는 어레이가 없이 때문에 리스트를 대용해서 사용하나, 어레이를 사용하고 싶다면 pip으로 numpy를 설치 후 사용
                  정렬이 가능하고[인덱싱] 변경 가능하며, 중복 값을 허용함
                  목록이 정렬되어 있다는 것은 각 항목에 정해진 순서가 있고, 그 순서가 변하지 않음을 의미
                  새 항목을 추가하면 무조건 오른쪽에 붙음
                  파이썬의 관점에서 List라는 데이터 유형을 가진 객체로 정의됨
- Tuple () : 순서가 있고 변경할 수 없는 컬렉션, 중복된 멤버를 허용
- Set {} : 순서가 없고 변경 불가능하며 인덱싱되지 않은 컬렉션, 중복을 허용하지 않음
- Dictionary {key, value} : 정렬되고(3.7버전부터) 변경가능한 컬렉션, 중복을 허용하지 않음
'''

thisList = ["apple", "apple", "banana", "cherry"]
print(thisList)
#js에서 사이즈와 length를 쓰면 가지고 있는 개수를 카운트
print(len(thisList))
#모든 데이터 유형일 수 있음

list2 = [1, 5, 7, "banana", True, False]
#파이썬의 관점에서 리스트인 객체
print(type(list2)) #<class 'list'> 라고 프린트됨

#생성자를 통해서 리스트를 생성할 수 있음
made = list(("one", "two", "three"))
print(made)