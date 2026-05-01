# DC 모터 (Geared Motor) A의 방향 제어
# GPIO, Time 라이브러리
import RPi.GPIO as GPIO
import time

# DC Motor 연결
aIaPin = 19 # PWM, 속도 제어
aIbPin = 16 # 방향제어
# 핀모드를 BCM으로 설정 -> GPIO 핀번호로 사용
GPIO.setmode(GPIO.BCM)
# Motor Pin을 출력으로 설정
GPIO.setup(aIaPin, GPIO.OUT)
GPIO.setup(aIbPin, GPIO.OUT)
# 무한루프 이용 DC 모터를 정/역회전 제어
# forward : A_IA = HIGH, A_IB = LOW
# reverse : A_IA = LOW, A_IB = HIGH
try :
    while True :
        # forward turn
        GPIO.output(aIbPin, False)
        GPIO.output(aIaPin, True)
        time.sleep(2.0)
        # Revwerse turn
        GPIO.output(aIbPin, True)
        GPIO.output(aIaPin, False)
        time.sleep(2.0)
        # Stop
        GPIO.output(aIbPin, False)
        GPIO.output(aIaPin, False)
        time.sleep(2.0)

except KeyboardInterrupt :
    # Stop
    GPIO.output(aIbPin, False)
    GPIO.output(aIaPin, False)
# GPIO 초기화
GPIO.cleanup()