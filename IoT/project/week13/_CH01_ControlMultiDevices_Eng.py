# 마이크를 통한 영어 음성 인식을 통해 4개의 장치 On/Off 제어
import os # os 모듈은 운영체제에서 제공하는 기능을 사용하기 위함
from google.cloud import speech # 구글 클라우드 라이브러리에서 speech 클래스를 불러옴
from gtts import gTTS # 음성출력 라이브러리(구글 Text-To-Speech)
from microphoneStream import MicrophoneStream # 지난 주 만든 음성입력 클래스
import RPi.GPIO as GPIO # GPIO 모듈

# 구글 음성 인식 기능을 사용하기 위한 API 인증 키 파일 입력. 각자 받은 입력키 사용할 것
os.environ["GOOGLE_APPLICATION_CREDENTIALS"]="ivory-infinity-407211-df37fa9a613c.json"

RATE = 44100 # 초당 샘플링 비율
CHUNK = int(RATE/10) # 한번에 읽어들일 덩어리, 100ms 분량의 데이터를 한번에 읽어들임

DEV_MAX = 4 #연결된 장치의 최대개수
dev_pins = [24, 23, 18, 12] # 장치들이 연결된 핀번호
dev_names = ['안방등', '거실등', '주방등', '선풍기']

GPIO.setmode(GPIO.BCM) # GPIO 설정
for i in range(0,4) : # 핀모드 설정
    GPIO.setup(dev_pins[i], GPIO.OUT)

# 음성인식자료를 바탕으로 장치와 동작 확인 (영어 버전)
#   dev_id(장치번호) : 0-->main room, 1--> living room, 2--> dining room, 3--> fan
#   dev_act(On/Off 동작) : True --> turn on, False--> turn off
def do_serve(text) :
    dev_id = 5 # 장치 기본값=5, 장치를 찾지 못함
    dev_status = False # 초기 동작은 꺼진 상태
    sText = text.lower() # 입력된 영문을 모두 소문자로 변환 (대소문자 무시를 위해)

    # 장치 이름 확인 (영어)
    if 'main room' in sText : 
        dev_id = 0
    elif 'living room' in sText :
        dev_id = 1
    elif 'dining room' in sText :
        dev_id = 2
    elif 'fan' in sText :
        dev_id = 3
    else :
        dev_id = 100 # 해당 장치를 찾지 못했음

    # 동작 확인 (영어)
    if 'turn on' in sText : 
        dev_status= True
    
    # 결과 처리
    if dev_id < DEV_MAX :
        GPIO.output(dev_pins[dev_id], dev_status) #장치의 On/Off 제어
        if dev_status :
            message = dev_names[dev_id] + ' 켰습니다.'
        else :
            message = dev_names[dev_id] + ' 껐습니다.'
    else :
        message = '장치를 찾지 못했습니다.'

    print(dev_id)
    print(message)
    #do_TTS(message)

# 문자열을 스피커로 출력하는 함수
def do_TTS(text) :
    tts = gTTS(text=text, lang='ko')
    
    if os.path.exists('message.mp3') : 
        os.remove('message.mp3')
        
    tts.save('message.mp3') 
    os.system('mpg321 message.mp3')

# 구글 클라우드에서 얻어온 음성 인식 결과를 문자열로 출력하는 함수
def listen_print_loop(responses) :
    for response in responses :
        if not response.results: 
            continue

        result = response.results[0] 
        if not result.alternatives: 
            continue

        transcript = result.alternatives[0].transcript

        print(transcript) 

        # 종료 명령어 (영어 추가)
        # 'stop', 'exit', 'quit'이 포함되면 종료
        if 'stop' in transcript or 'exit' in transcript or 'quit' in transcript:
            print('프로그램을 종료합니다...')
            break

        do_serve(transcript) 

# 언어 코드 변경: 한국어(ko-KR) -> 영어(en-US)
language_code = 'en-US' #BCP-47 language tag

client = speech.SpeechClient() 
config = speech.RecognitionConfig( 
    encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16, 
    sample_rate_hertz=RATE, 
    language_code=language_code) 
streaming_config = speech.StreamingRecognitionConfig(config=config)

with MicrophoneStream(RATE, CHUNK) as stream :
    audio_generator = stream.generator() 
    requests = (speech.StreamingRecognizeRequest(audio_content=content)
                for content in audio_generator)

    responses = client.streaming_recognize(streaming_config, requests)
    listen_print_loop(responses)