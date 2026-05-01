# 마이크를 통한 한국어 음성 인식을 통해 4개의 장치 On/Off 제어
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

# 음성인식자료를 바탕으로 장치와 동작 확인
#   dev_id(장치번호) : 0-->안방등, 1--> 거실등, 2--> 주방등, 3--> 선풍기
#   dev_act(On/Off 동작) : True --> 켜, False--> 꺼
#   message(스피커로 출력할 문자)
def do_serve(text) :
    dev_id = 5 # 장치 기본값=5, 장치를 찾지 못함
    dev_status = False # 초기 동작은 꺼진 상태
    if u'안방' in text : #dev_id(장치번호)를 찾음
        dev_id = 0
    elif u'거실' in text :
        dev_id = 1
    elif u'주방' in text :
        dev_id = 2
    elif u'선풍기' in text :
        dev_id = 3
    else :
        dev_id = 100 # 해당 장치를 찾지 못했음

    if u'켜' in text : #dev_act(장치의 상태값)을 찾음
        dev_status= True

    if dev_id < DEV_MAX :
        GPIO.output(dev_pins[dev_id], dev_status) #장치의 On/Off 제어
        if dev_status :
            message = '    ' + dev_names[dev_id] + ' 켰습니다.'
        else :
            message = '    ' + dev_names[dev_id] + ' 껐습니다.'
    else :
        message = '장치를 찾지 못했습니다.'

    print(dev_id)
    print(message)
    #do_TTS(message)

# 문자열을 스피커로 출력하는 함수
def do_TTS(text) :
    tts = gTTS(text=text, lang='ko')
    
    if os.path.exists('message.mp3') : #message.mp3 파일이 존재하면 제거
        os.remove('message.mp3')
        
    tts.save('message.mp3') # 전달된 글자를 readme.mp3 파일로 저장
    os.system('mpg321 message.mp3') # mpg321(mp3 구동기)를 이용하여 스피커로 출력

# 구글 클라우드에서 얻어온 음성 인식 결과를 문자열로 출력하는 함수
def listen_print_loop(responses) :
    # 응답들을 순회하면서 반복처리
    for response in responses :
        if not response.results: #전달된 결과가 없으면 리턴함
            continue
        #print(response)

        result = response.results[0] #response 내의 0번 results, 즉 첫 번째 결과를 택함
        if not result.alternatives: #결과 내에 번역 대안이 없으면 리턴함
            continue

        # result 내의 첫 alternatives에서 필사본을 취함
        transcript = result.alternatives[0].transcript

        print(transcript) # 필사된 결과를 화면에 출력

        # '종료', '중지' 혹은 '그만'을 입력하면, 프로그램 실행 종료
        if u'종료' in transcript or u'중지' in transcript or u'그만' in transcript:
            print('프로그램을 종료합니다...')
            break

        #do_TTS(transcript) #음성 출력 프로그램 호출
        do_serve(transcript) #음성 출력으로 LED 제어 함수 호출

# 영문 인식을 위한 글자코드 지정, 영문--> en-US, 한글 --> ko-KR
# ko--> korean, KR --> KOREA
language_code = 'ko-KR' #BCP-47 language tag

client = speech.SpeechClient() # SpeechClient의 객체 생성
config = speech.RecognitionConfig( # SpeechClient의 객체의 설정
    encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16, #음성추출방식, 비압축 16비트정수
    sample_rate_hertz=RATE, # 초당 샘플링 비율
    language_code=language_code) # 추출 언어 코드 --> 현재는 en-US(미국식 영어)
# 설정값을 이용하여 stremig_config 설정
streaming_config = speech.StreamingRecognitionConfig(config=config)

# MicrophoneStream 클래스의 객체 생성
with MicrophoneStream(RATE, CHUNK) as stream :
    audio_generator = stream.generator() # buffer(queue)에 쌓인 음성을 받아 들이는 함수
    # 음성으로 입력된 내용을 순회하며, 구글 클라우드 음성인식 요청 객체로 변환
    requests = (speech.StreamingRecognizeRequest(audio_content=content)
                for content in audio_generator)

    # 설정값과 음성인식 요청 객체를 전달하여, 음성 인식결과를 구해 옴
    responses = client.streaming_recognize(streaming_config, requests)

    # 음성인식결과를 화면 출력 함수에 전달하여 결과를 출력하게 함
    listen_print_loop(responses)