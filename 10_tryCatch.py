#개발자는 개발자가 정하는 조건이 발생할 때 사용자 정의 오류를 만듦
x = 1
if not type(x) is int: #만약 변수 x의 타입이 숫자가 아니라면
    raise TypeError("숫자가 아닌 문자열을 적으셨어용")

print("-----------------------------------------------------------------")

try:
    print("헬로월드" + "Hello World")
except:
    print("뭔지 모르겠지만 잘못됨")
else:
    print("난 오류가 안 났을 때만 실행돼")

print("-----------------------------------------------------------------")

try:
    f = open("demofile.txt")
    try:
        f.write("메모장에 글을 써보아요")
    except:
        print("글을 쓸 수 없습니당")
    finally:
        f.close()
except:
    print("파일을 여는 중 오류가 발생했습니다")

test = '''
1) try => 코드블럭에 오류가 있는지 없는지를 테스트
2) except => 사용하면 오류를 처리할 수 있음 (다른 개발에선 excption)
3) else => 오류가 없을 때 코드를 실행할 수 있음
4) finally => 코드블럭의 결과와 상관없이 코드를 실행
'''