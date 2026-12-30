"""챕터 02 — 문자열 비교와 참 거짓 판정 (교재 6.2)

실행: python 06_문자열과참거짓.py
"""

print('"10" > "9"        :', "10" > "9")        # 문자열 — 첫 글자 '1' 과 '9' 부터 비교한다
print('10 > 9            :', 10 > 9)            # 정수 — 수의 크기를 비교한다
print('"100" > "99"      :', "100" > "99")
print('"사과" < "바나나" :', "사과" < "바나나")  # 첫 글자 '사' 와 '바' 의 코드 포인트를 비교한다
print()
print("bool(0)       :", bool(0))
print("bool(0.0)     :", bool(0.0))
print('bool("")      :', bool(""))
print('bool(" ")     :', bool(" "))            # 공백 하나도 문자다
print("bool([])      :", bool([]))
print("bool([0])     :", bool([0]))            # 원소가 하나 있는 리스트
print("bool(None)    :", bool(None))
print('bool("False") :', bool("False"))        # 다섯 글자의 문자열