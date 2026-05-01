import RPi.GPIO as GPIO # GPIO 모듈
import time

led_pins = [24, 23, 18, 12] # 출력장치의 핀배열
GPIO.setmode(GPIO.BCM) # GPIO 설정

for i in range(0,4) : # 핀모드 설정
    GPIO.setup(led_pins[i], GPIO.OUT)

# 각 장치를 순회하며 On 시킴
for i in range(0,4) : # 핀모드 설정
    GPIO.output(led_pins[i], True)

time.sleep(3.0)

# 각 장치를 순회하며 On 시킴 (실제 코드는 False로 끄는 동작임)
for i in range(0,4) : # 핀모드 설정
    GPIO.output(led_pins[i], False)

time.sleep(0.5)