regEx = '''
- 정규표현식 : 검색패턴을 형성하는 문자 시퀀스
- 정규표현식을 사용하면 문자열에 지정된 검색패턴이 포함되어 있는지 확인할 수 있음
- 사용하기 위해선 import로 불러와야 함
     import re
'''

import re
txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt) #txt라는 변수가 The로 시작하고 Spain으로 끝남

if x:
    print("Yes! We have a match :)")
else:
    print("No match :(")