"""half-step sequence를 이용하여 스테핑모터를 정회전/역회전 하는 예제"""
"""라이브러리"""
import RPi.GPIO as GPIO
import time
"""핀번호 지정"""
IN1 = 17
IN2 = 18
IN3 = 27
IN4 = 22
"""핀모드 설정"""
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(IN1, GPIO.OUT)
GPIO.setup(IN2, GPIO.OUT)
GPIO.setup(IN3, GPIO.OUT)
GPIO.setup(IN4, GPIO.OUT)
"""Half Step Sequence
한 스텝이 주어지면 [] 내부의 값은 각각 IN1, IN2, IN3, IN4의 입력으로 작용
28BYJ-48의 스텝수는 32이며, 기어비가 1:64이므로, Full Step의 경우 한 바퀴
회전에 32*64=2,048스텝이 필요하며, Half Step의 경우 (Full Step)*2=4,096
이 필요함
"""
stepsPerRevolution = 4096

seq = [
    [1,0,0,0],
    [1,1,0,0],
    [0,1,0,0],
    [0,1,1,0],
    [0,0,1,0],
    [0,0,1,1],
    [0,0,0,1],
    [1,0,0,1]
]

def set_step(step):
    """seq []에 정의된 값을 출력하여 모터 회전"""
    GPIO.output(IN1, step[0])
    GPIO.output(IN2, step[1])
    GPIO.output(IN3, step[2])
    GPIO.output(IN4, step[3])

def rotate(steps, delay, direction=1):
    """
    steps --> 회전할 스텝 수
    delay --> 지연시간
    direction --> 회전방향, 1:정회전, -1:역회전
    """
    for i in range(steps):
        """주어진 스텝이 seq[]의 어느 위치에 해당하는지를 구함"""
        step = seq[(i * direction) % len(seq)]
        set_step(step)
        time.sleep(delay)

"""메인 쓰레드에서 실행"""
try:
    while True :
        print("정회전")
        rotate(stepsPerRevolution , 0.002, 1)
        time.sleep(1)
        print("역회전")
        rotate(stepsPerRevolution , 0.002, -1)
        time.sleep(1)

finally:
    GPIO.cleanup()