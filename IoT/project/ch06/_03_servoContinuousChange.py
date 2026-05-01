# Servo Motor 제어
# 0도 -> 90 -> 180도 -> 90도 -> 0도 무한 반복
import RPi.GPIO as GPIO # GPIO, Time 라이브러리
import time
# Servo를 PWM 핀에 연결 (GPIO18)
srvPin = 18
#핀모드를 BCM으로 설정 -> GPIO 핀번호로 사용
GPIO.setmode(GPIO.BCM)
# srvPin을 출력으로 설정
GPIO.setup(srvPin, GPIO.OUT)
# PWM 설정 --> 서보모터는 50Hz에서 동작함
pwm = GPIO.PWM(srvPin, 50.0) #펄스주파수 50Hz
pwm.start(12.5) #PWM Duty Cycle은 12.5% -> 0도

try :
    while True :
        #for 문을 이용하여 각도 변경 : 0도--> 180도
        for duty in range(125, 24, -5):
            pwm.ChangeDutyCycle(duty/10)
            time.sleep(0.1)
        #for 문을 이용하여 각도 변경 : 180도--> 0도
        for duty in range(25, 126, 5):
            pwm.ChangeDutyCycle(duty/10)
            time.sleep(0.1)
except KeyboardInterrupt :
    pass
# Servo 각도를 0도로 변경
pwm.ChangeDutyCycle(12.5)
time.sleep(1.0)
# PWM 중지 및 GPIO 상태 초기화
pwm.stop()
GPIO.cleanup()