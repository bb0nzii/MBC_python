'''match : 매치 명령문은 다양한 조건에 따라 다양한 작업을 수행하는 데 사용됨'''

month = 5
day = 4
match day:
    case 1|2|3 if month == 4:
        print("MONDAY")
    case 4|6|7 if month == 5:
        print("SUNDAY")
    case _: #파이썬에서는 _이게 defalt, |이건 or임!
        print("JUST MEOWWWWW!!")