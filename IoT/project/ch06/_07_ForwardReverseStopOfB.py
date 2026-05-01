# DC 모터 (Geared Motor) B의 방향 제어
# GPIO, Time 라이브러리
import RPi.GPIO as GPIO
import time

# DC Motor 연결
bIaPin = 18 # PWM, 속도 제어
bIbPin = 17 # 방향제어
# 핀모드를 BCM으로 설정 -> GPIO 핀번호로 사용
GPIO.setmode(GPIO.BCM)
# Motor Pin을 출력으로 설정
GPIO.setup(bIaPin, GPIO.OUT)
GPIO.setup(bIbPin, GPIO.OUT)
# 무한루프 이용 DC 모터를 정/역회전 제어
# forward : B_IA = HIGH, B_IB = LOW
# reverse : B_IA = LOW, B_IB = HIGH
try :
    while True :
        # forward turn
        GPIO.output(bIbPin, GPIO.LOW)
        GPIO.output(bIaPin, GPIO.HIGH)
        print("forward")
        time.sleep(2.0)
        # Revwerse turn
        GPIO.output(bIbPin, GPIO.HIGH)
        GPIO.output(bIaPin, GPIO.LOW)
        print("reverse")
        time.sleep(2.0)
        # Stop
        GPIO.output(bIbPin, GPIO.LOW)
        GPIO.output(bIaPin, GPIO.LOW)
        print("stop")
        time.sleep(2.0)

except KeyboardInterrupt :
    # Stop
    GPIO.output(bIbPin, GPIO.LOW)
    GPIO.output(bIaPin, GPIO.LOW)
# GPIO 초기화
GPIO.cleanup()