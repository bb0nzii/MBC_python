jsonWhat = '''
Java Script Object Notation 의 약자
- 가벼운 데이터 교환형식
- 언어에 독립적
- 자체 설명적으로 이해하기 쉬움
- 데이터를 읽고 생성하는 코드는 어떤 것도 json 사용이 가능
- java, php, react, vue, 등 웬만한 개발에서 모두 사용
- js에서는 그냥 사용하지만 파이썬에서는 import로 불러옴
'''

import json

#데이터적인 요소들 즉 API
some = '{"name":"뽄지", "age":"23", "city":"chuncheon"}'
#some은 json 데이터. json인데 java 개발하면 java로, 파이썬이면 파이썬으로 얘를 바꿔줘야 함. (= 형식에 맞게 바꾸는 것을 파싱한다고 함)

parseStr = json.loads(some)
print(parseStr["age"])

print("---------------------------------------------------------------")

#파이썬을 json으로 보내야 할 때
x = {
    "name":"뽄지", "age":23, "city":"minecraft"
}
y = json.dumps(x) #파이썬 사전을 json으로 변환
print(y)