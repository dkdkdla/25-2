# Servo Motor 제어 : 0도 --> 90 --> 180도 3회 반복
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
pwm.start(12.5) #PWM Duty Cycle은 12.5% -> 2.5ms--> 0도

#for 문을 이용하여 3회 반복
for i in range (0,3) :
	# Servo의 각을 0도로 변경
	pwm.ChangeDutyCycle(12.5)
	time.sleep(1.0)
	# Servo의 각을 90도로 변경
	pwm.ChangeDutyCycle(7.5)
	time.sleep(1.0)
	# Servo의 각을 180도로 변경
	pwm.ChangeDutyCycle(2.5)
	time.sleep(1.0)
# Servo 각도를 0도로 변경
pwm.ChangeDutyCycle(12.5)
time.sleep(1.0)
# PWM 중지 및 GPIO 상태 초기화
pwm.stop()
GPIO.cleanup()