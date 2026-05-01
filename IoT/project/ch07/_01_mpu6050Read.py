#GyX --> x 방향 자이로 센서값 읽기
#라이브러리 추가
import smbus # i2c bus
import mpu6050 # 앞서 작성한 라이브러리
import time

#i2c 버스를 i2c-1로 설정, i2cdetect -l 결과 참조
#0 --> /dev/i2c-0, 1 --> /dev/i2c-1
i2c_bus = smbus.SMBus(1)
#i2c 버스를 이용하여 mpu6050 객체 생성
mpu6050 = mpu6050.MPU6050(i2c_bus)

#무한 루프를 이용하여 GyX 값 읽고, 출력하기
try :
    while True :
        GyX, _, _ = mpu6050.read_gyro()
        print("GyX = %5d" %GyX)
        time.sleep(0.1)

except KeyboardInterrupt :
    pass
#i2c 버스 닫기
i2c_bus.close()