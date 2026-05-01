# DC 모터(Geared Motor)를 이용한 가상 자동차
# 입력키의 정의
# A --> 전진(duty=15), Z --> 후진(duty=15)
# I --> 가속(duty+=2), K --> 정지(duty=0), M --> 감속(duty-=2)
# J --> 좌회전(MotorA 정지), L --> 우회전(MotorB 정지)

# GPIO, Time 라이브러리
import RPi.GPIO as GPIO
import time
import threading

# 전역변수
speed = 0 #속도
bForward = True #전진/후진
bTurnLeft = False # 좌회전
bTurnRight = False # 우회전
flagExit = False #쓰레드 탈출조건

#스레드로 처리할 메서드
def carMotion() :
    while True :
        # 모터 회전 동작
        global speed, bForward, bTurnLeft, bTurnRight
        #print("speed: %d" %speed)
        #print("bForward: ", bForward)
        #print("bTurnLeft: ", bTurnLeft)
        #print("bTurnRight: ", bTurnRight)
        if bForward: #전진
            apwmb.ChangeDutyCycle(0)
            bpwmb.ChangeDutyCycle(0)
            # 좌회전은 좌측바퀴 일시 정지
            if bTurnLeft :
                apwma.ChangeDutyCycle(0)
            else :
                apwma.ChangeDutyCycle(speed)
            # 우회전은 우측바퀴 일시 정지
            if bTurnRight :
                bpwma.ChangeDutyCycle(0)
            else :
                bpwma.ChangeDutyCycle(speed)
        else : #후진
            apwma.ChangeDutyCycle(0)
            bpwma.ChangeDutyCycle(0)
            # 좌회전은 좌측바퀴 일시 정지
            if bTurnLeft :
                apwmb.ChangeDutyCycle(0)
            else :
                apwmb.ChangeDutyCycle(speed)
            # 우회전은 우측바퀴 일시 정지
            if bTurnRight :
                bpwmb.ChangeDutyCycle(0)
            else :
                bpwmb.ChangeDutyCycle(speed)
        #print("before : {}, {}".format(bTurnLeft, bTurnRight))
        time.sleep(0.1) #0.1초 지연
        if flagExit : break #탈출조건

# DC Motor 연결
aIaPin = 19 # PWM, 속도 제어
aIbPin = 16 # 방향제어
bIaPin = 18
bIbPin = 17
#GPIO 경고 보이지 않음
GPIO.setwarnings(False)
#핀모드를 BCM으로 설정 -> GPIO 핀번호로 사용
GPIO.setmode(GPIO.BCM)
# Motor Pin을 출력으로 설정
GPIO.setup(aIaPin, GPIO.OUT)
GPIO.setup(aIbPin, GPIO.OUT)
GPIO.setup(bIaPin, GPIO.OUT)
GPIO.setup(bIbPin, GPIO.OUT)

# PWM 설정
apwma = GPIO.PWM(aIaPin, 1000.0) #펄스주파수 1kHz
apwma.start(0.0) #PWM Duty Cycle은 0% --> 정지
apwmb = GPIO.PWM(aIbPin, 1000.0) #펄스주파수 1kHz
apwmb.start(0.0) #PWM Duty Cycle은 0% --> 정지
bpwma = GPIO.PWM(bIaPin, 1000.0) #펄스주파수 1kHz
bpwma.start(0.0) #PWM Duty Cycle은 0% --> 정지
bpwmb = GPIO.PWM(bIbPin, 1000.0) #펄스주파수 1kHz
bpwmb.start(0.0) #PWM Duty Cycle은 0% --> 정지

#쓰레드 생성
tCar = threading.Thread(target = carMotion)
tCar.start()

# 무한루프 이용 키보드 입력 처리
try :
    while True :
        sInput = input()
        print("입력 : %s" %sInput)
        if sInput.lower() == "a" :
            print("Forward")
            bForward = True
        elif sInput.lower() == "z" :
            print("Backward")
            bForward = False
        elif sInput.lower() == "i" :
            print("Accelerate")
            speed += 5
            if(speed > 100) : speed = 100
        elif sInput.lower() == "m" :
            print("Decelerate")
            speed -= 5
            if(speed < 0) : speed = 0
        elif sInput.lower() == "k" :
            print("Stop")
            speed = 0
        elif sInput.lower() == "j" :
            print("Turn Left")
            bTurnLeft = True
            time.sleep(0.5)
            bTurnLeft = False
        elif sInput.lower() == "l" :
            print("Turn Right")
            bTurnRight = True
            time.sleep(0.5)
            bTurnRight = False
        else :
            print("잘못된 입력입니다.")
        print("speed : ", speed)
except KeyboardInterrupt : pass
#쓰레드 종료
flagExit = True
# DC Motor 정지
apwma.ChangeDutyCycle(0.0)
apwmb.ChangeDutyCycle(0.0)
bpwma.ChangeDutyCycle(0.0)
bpwmb.ChangeDutyCycle(0.0)

# PWM 중지 및 GPIO 상태 초기화
apwma.stop()
apwmb.stop()
bpwma.stop()
bpwmb.stop()
tCar.join()
GPIO.cleanup()