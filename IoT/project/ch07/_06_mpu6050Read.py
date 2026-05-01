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

# 무한 루프를 이용하여 가속도센서, 자이로센서, 온도센서의 값을 읽고 출력하기.
try :
    while True :
        # 가속도센서 값
        accel_data = sensor.get_accel_data()
        print("accel x : " + str(accel_data['x']))
        print("accel y : " + str(accel_data['y']))
        print("accel z : " + str(accel_data['z']))

        # 가속도센서를 이용한 각도, \u00b0은 각도(degree) 표시
        accel_angle = sensor.get_accel_rotation()
        print("accel rot x : "+str(round(accel_angle['x'],1))+"\u00b0")
        print("accel rot y : ", round(accel_angle['y'],1), "\u00b0")
        print("accel rot z : ", round(accel_angle['z'],1), "\u00b0")

        # 자이로센서
        gyro_data = sensor.get_gyro_data()
        print("gyro x : " + str(gyro_data['x']))
        print("gyro y : " + str(gyro_data['y']))
        print("gyro z : " + str(gyro_data['z']))

        # 온도센서
        temp = sensor.get_temp()
        print("temp : ", round(temp,1), "\u00b0")

        time.sleep(0.1)

except KeyboardInterrupt :
    pass