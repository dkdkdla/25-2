# PWM을 이용한 DC 모터 (Geared Motor) B의 속도 제어
# GPIO, Time 라이브러리
import RPi.GPIO as GPIO
import time

# DC Motor 연결
bIaPin = 18 # pwma -> 정방향 속도제어
bIbPin = 17 # pwmb -> 역방향 속도제어
# GPIO 경고 보이지 않음
GPIO.setwarnings(False)
# 핀모드를 BCM으로 설정 -> GPIO 핀번호로 사용
GPIO.setmode(GPIO.BCM)
# Motor Pin을 출력으로 설정
GPIO.setup(bIaPin, GPIO.OUT)
GPIO.setup(bIbPin, GPIO.OUT)
# PWM 설정
pwma = GPIO.PWM(bIaPin, 1000.0) # 주파수 1kHz pwm
pwma.start(0.0) # duty cycle 0% --> LOW
pwmb = GPIO.PWM(bIbPin, 1000.0) # 주파수 1kHz pwm
pwmb.start(0.0) # duty cycle 0% --> LOW
# forward : b_IA = 0~100, b_IB = LOW
# reverse : b_IA = LOW, b_IB = 0~100
try :
    while True :
        # forward turn aIa : 0~100, aIb : False
        pwmb.ChangeDutyCycle(0.0)
        for duty in range(0,101,5):
            pwma.ChangeDutyCycle(duty)
        time.sleep(0.5)
        # Revwerse turn --> aIa : 100~0, aIb : True
        pwma.ChangeDutyCycle(0.0)
        for duty in range(0,101,5):
            pwmb.ChangeDutyCycle(duty)
            time.sleep(0.5)

except KeyboardInterrupt :
    # Stop
    pwma.ChangeDutyCycle(0.0)
    pwmb.ChangeDutyCycle(0.0)
# GPIO 초기화
pwma.stop()
pwmb.stop()
GPIO.cleanup()