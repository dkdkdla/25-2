#파일로 저장된 음성을 읽어와서 Callback 함수를 이용하여 스피커로 출력
import pyaudio #오디오 입출력을 위한 라이브러리
import wave #wave 모듈--> wave 형식의 파일 취급에 필요함
import sys #sys 모듈 --> sys.argv(명령행 인수)와 sys.exit(종료)
import time #일시정지 처리

CHUNK = 1024 # stream.read() 함수를 통해, 한번에 읽어 올 표본의 갯수

#Callback 함수 정의, 응용 예제에서 호출하여 등록함
#읽은 음성데이터를 스피커로 출력
def callback(in_data, #오디오 입력 데이터
             frame_count, #바이트단위의 데이터크기 (=CHUNK)
             time_info, #입력데이터에 대한 시간 정보
             status): #입력데이터에 대한 상태정보
    out_data = wf.readframes(frame_count)
    #리턴값 1 -> out_data : frame_count만큼의 음성데이터를 출력
    #리턴값 2 -> paContinue : 오디오 입력이 계속됨을 알려줌
    return (out_data, pyaudio.paContinue)

#명령행 인수의 수가 2보다 작으면 실행할 수 없음
#명령은 "실행파일명 wave파일명" 형식
# 	argv[0] --> 실행파일명, argv[1] --> wave 파일명
if len(sys.argv) < 2:
    print("Plays a wave file.\n\nUsage: %s filename.wav" % sys.argv[0])
    sys.exit(-1)

#읽기 전용 모드로 "wave파일"로 부터 읽음--> Wave_read 객체 반환
filename = sys.argv[1]
wf = wave.open(filename, 'rb')

#pyaudio 객체 생성
p = pyaudio.PyAudio()

#pyaudio 객체 dpen
stream = p.open(format=p.get_format_from_width(wf.getsampwidth()), #표본의 데이터 크기
                channels=wf.getnchannels(), #1-->mono, 2-->stereo
                rate=wf.getframerate(), #초당 샘플수
                output=True, #출력스트림 여부
                stream_callback=callback) # 콜백함수 등록

#data = wf.readframes(CHUNK) #CHUNK(한번에 읽어 올 표본의 갯수)만큼의 데이터 읽어옴

#읽어온 데이터가 존재하는 동안 반복 처리
#while data != '':
#    stream.write(data) #출력 스트림에 데이터 기록 --> 스피커로 음성 출력
#    data = wf.readframes(CHUNK) #CHUNK(한번에 읽어 올 표본의 갯수)만큼의 데이터 읽어옴

#pyaudio 객체의 동작 시작
stream.start_stream()

while stream.is_active(): #pyaudio객체 활성화 상태 확인
    time.sleep(0.1) #0.1초 일시정지

stream.stop_stream() #출력 스트림 중지
stream.close() # 출력 스트림 닫기

p.terminate() #pyaudio 객체 해제