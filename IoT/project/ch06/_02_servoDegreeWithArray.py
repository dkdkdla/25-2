# Servo Motor 제어 : 0도 --> 90 --> 180도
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
#배열을 이용하여 0도, 90도, 180도의 각도 듀티사이클을 지정
duty = [12.5, 7.5, 2.5]

#for 문을 이용하여 각도 변경
for i in range (0,3) :
	# Servo의 각을 duty 배열을 이용하여 변경
	pwm.ChangeDutyCycle(duty[i])
	time.sleep(1.0)

# Servo 각도를 0도로 변경
pwm.ChangeDutyCycle(12.5)
time.sleep(1.0)
# PWM 중지 및 GPIO 상태 초기화
pwm.stop()
GPIO.cleanup()