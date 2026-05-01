# 다운로드한 라이브러리를 활용하여 만보기를 구현한 예제

# 라이브러리 호출
from mpu6050 import mpu6050
import time
import math

# mpu6050 객체 생성
sensor = mpu6050(0x68) # 슬레이브 모드에서는 0x69

# 만보기 동작을 위한 변수선언
# 가속도 벡터의 값차이가 threshold 이상이면서 발걸음 사이가 0.5초 이상일 경우 걸음으로 감지
step_count = 0 # 발걸음 수
magnitude_prev = 0 # 가속도센서 벡터의 이전 크기
threshold = 5 # 걸음감지 민감도, 필요시 조절
time_last = 0 # 이전 발걸음 시간
step_cooldown = 0.5 # 현재/이전 발걸음 debounce 시간

# 무한 루프를 이용하여 가속도 센서 값과 이전 발걸음을 이용하여 걸음 감지
try :
    while True :
        # 가속도센서를 이용한 각도, \u00b0은 각도(degree) 표시
        accel_angle = sensor.get_accel_rotation()
        #print("accel rot x : ", round(accel_angle['x'],1), "\u00b0")
        #print("accel rot y : ", round(accel_angle['y'],1), "\u00b0")
        #print("accel rot z : ", round(accel_angle['z'],1), "\u00b0")

        # 가속도 센서 벡터 계산
        magnitude = math.sqrt(accel_angle['x']**2 + accel_angle['y']**2 + accel_angle['z']**2)
        #print("magnitude : ", magnitude, magnitude_prev)
        magnitude_diff = abs(magnitude - magnitude_prev)

        # 현재시간 및 이전발걸음과의 시간차 계산
        time_current = time.time()
        time_diff = time_current - time_last
        print("diff : ", magnitude_diff, time_diff)

        # 발걸음 감지
        if magnitude_diff > threshold and time_diff > step_cooldown :
            step_count = step_count+1
            time_last = time_current
            print(f"걸음 수 : {step_count}")

        magnitude_prev = magnitude
        time.sleep(0.1) # 샘플링 시간(0.1초)

except KeyboardInterrupt :
    pass