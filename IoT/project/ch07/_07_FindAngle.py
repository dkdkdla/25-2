# 다운로드한 라이브러리를 활용하여 센서값을 읽는 예제

# 라이브러리 호출
from mpu6050 import mpu6050
import time

# mpu6050 객체 생성
sensor = mpu6050(0x68) # 슬레이브 모드에서는 0x69

"""
민감도 범위, 기본값은 ACCEL_RANGE_2G, GYRO_RANGE_250DEG
가속도센서 : ACCEL_RANGE_2G,ACCEL_RANGE_4G,ACCEL_RANGE_8G,ACCEL_RANGE_16G
자이로센서 : GYRO_RANGE_250DEG,GYRO_RANGE_500DEG,GYRO_RANGE_1000DEG,GYRO_RANGE_2000DEG
"""
#sensor.set_accel_range(sensor.ACCEL_RANGE_2G)
#sensor.set_gyro_range(sensor.GYRO_RANGE_250DEG)

# 자이로 센서를 이용한 각도를 구하기 위한 변수선언
sumGx = 0 # 자이로센서 보정값 도출을 위한 변수
sumGy = 0
sumGz = 0
gyro_angle_x = 0 # 미소시간에 움직인 각도
gyro_angle_y = 0
gyro_angle_z = 0
angle_x_prev = 0 # 직전시간까지 움직인 각도 (상보 필터 적용한 값)
angle_y_prev = 0
angle_z_prev = 0

t_prev = int(time.time()*1000000.0) # 미소시간을 계산하기 위한 이전시간
alpha = 0.96 # 상보필터 가중치 --> 가속도계와 자이로센서의 값을 이용하여 보정된 최종 각도 산출
beta = 5 # 상보필터 적용 기준 --> 자이로 센서로 구한 각도가 5 이상일 경우 상보필터 적용

# 자이로센서 초기 보정값 계산, 10번 시행하여 평균치를 구하여 보정에 사용
for i in range(10):
    gyro_data = sensor.get_gyro_data()
    sumGx = sumGx + gyro_data['x']
    sumGy = sumGy + gyro_data['y']
    sumGz = sumGz + gyro_data['z']

gyro_base_x = sumGx/10
gyro_base_y = sumGy/10
gyro_base_z = sumGz/10

# 무한 루프를 이용하여 가속도센서, 자이로센서, 온도센서의 값을 읽고 출력하기.
try :
    while True :
        # 가속도센서 값
        #accel_data = sensor.get_accel_data()
        #print("accel x : " + str(accel_data['x']))
        #print("accel y : " + str(accel_data['y']))
        #print("accel z : " + str(accel_data['z']))

        # 가속도센서를 이용한 각도, \u00b0은 각도(degree) 표시
        accel_angle = sensor.get_accel_rotation()
        #print("accel rot x : ", round(accel_angle['x'],1), "\u00b0")
        #print("accel rot y : ", round(accel_angle['y'],1), "\u00b0")
        #print("accel rot z : ", round(accel_angle['z'],1), "\u00b0")

        # 자이로센서 : 측정 --> 미소시간 --> 보정값적용 각도 계산 (구분구적법 적용)
        gyro_data = sensor.get_gyro_data()
        #print("gyro x : " + str(gyro_data['x']))
        #print("gyro y : " + str(gyro_data['y']))
        #print("gyro z : " + str(gyro_data['z']))
        # 자이로센서 : 미소시간 dt
        t_now = int(time.time()*1000000.0)
        dt = (t_now - t_prev) / 1000000.0
        t_prev = t_now
        # 자이로센서 : 보정값 적용 이동각도 계산
        gyro_angle_x = (gyro_data['x']