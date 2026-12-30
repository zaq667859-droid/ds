"""챕터 02 - 비교와 논리
"""

#힌트 input()과 int() 조합
점수 = int(input("점수 입력 :"))
출석 = int(input("출석 입력 :"))


print(점수 >=60)
print(점수 ==75)
print(점수 !=75)
print(60 <= 점수 < 90)

print()
print(점수 >= 60 and 출석 >= 20) # 둘 다 참일 때만 참
print(점수 >= 60 or 출석 >=20) # 하나만 참이어도 참
print(not (점수>= 60)) # 참-> 거짓, 거짓 -> 참
print()
결과 = 점수 >= 60 #비교 결과를 변수에 대입
print("결과 =", 결과, ". 자료형 =", type(결과).__name__ )