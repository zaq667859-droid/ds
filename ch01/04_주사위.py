"""챕터 01 실습 2 - 무작위와 시드(교재 6.3)
"""

import random # 난수를 생성하는 표쥰 라이브러리 모듈

random.seed(1) #시드를 고정 - 실행할 때마다 같은 난수열이 생성

결과 = [random.randint(1,6) for _ in range(10)]
# 1 ~ 6 의 정수를 10번 생성해 리스트로 만든다.
print("10번 굴림:",결과)
print("6이 나온 횟수:", 결과.count(6))
