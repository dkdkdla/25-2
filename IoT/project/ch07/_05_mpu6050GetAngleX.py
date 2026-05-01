# AngleX 구하기 --> 측정 이후의 각도 계산
# 라이브러리 추가
import smbus # I2C bus
import mpu6050 # 앞서 작성한 라이브러리
import datetime # 날짜와 시간을 추출할 수 있는 클래스
import time

# i2c 버스를 i2c-1로 설정, i2cdetect -l 결과 참조
# 0 --> /dev/i2c-0, 1 --> /dev/i2c-1
i2c_bus = smbus.SMBus(1)
# i2c 버스를 이용하여 mpu6050 객체 생성
mpu6050 = mpu6050.MPU6050(i2c_bus)

# 전역변수 선언
GyXSum = 0 # 보정값 계산을 위한 측정치 합계
GyXOff = 0.0 # GySum/측정회수로 구한 보정값
nSample = 1024 # 보정값 계산을 위한 샘플 수
t_prev = datetime.datetime.now() # 시간 간격 deltaT를 계산하기 위한 이전 t값
AngleX = 0.0 # X방향 회전각도 누적값

# 무한 루프를 이용하여 GyX 값 읽고, 출력하기
try :
    # 측정값 보정을 위하여 1024번 측정한 평균으로 보정값 구함
    while nSample > 0 :
        GyX, _, _ = mpu6050.read_gyro()
        GyXSum += GyX
        nSample -= 1
    GyXOff = GyXSum / 1024
    print("GyXOff = %d" %GyXOff)

    # 무한루프를 이용하여 보정된 측정값 구함
    while True :
        GyX, _, _ = mpu6050.read_gyro()
        # 보정된 측정값을 이용하여 각속도 계산
        # 250dps : 32767 = 1dps : x
        # ==> x = 32767 / 250 = 131
        GyXR = (GyX - GyXOff) / 131

        # 현재 시간을 측정하고, 이전 시간과의 차에 의해 deltaT를 구함
        t_now = datetime.datetime.now()
        dt = (t_now - t_prev).microseconds/1000000
        t_prev = t_now

        # 회전각도
        # Theta_now = Theta_prev + dps * dt
        AngleX += GyXR * dt

        print("GyXR = %.2f, AngleX = %2f" %(GyXR, AngleX))
        time.sleep(0.01)

except KeyboardInterrupt :
    pass
# i2c 버스 닫기
i2c_bus.close()