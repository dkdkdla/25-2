#파일로 저장된 음성을 읽어와서 스피커로 출력
import pyaudio #오디오 입출력을 위한 라이브러리
import wave #wave 모듈--> wave 형식의 파일 취급에 필요함
import sys #sys 모듈 --> sys.argv(명령행 인수)와 sys.exit(종료)

CHUNK = 1024 # stream.read() 함수를 통해, 한번에 읽어 올 표본의 갯수

#명령행 인수의 수가 2보다 작으면 실행할 수 없음
#명령은 "실행파일명 wave파일명" 형식
# 	argv[0] --> 실행파일명, argv[1] --> wave 파일명
if len(sys.argv) < 2:
    print("Plays a wave file.\n\nUsage: %s filename.wav" % sys.argv[0])
    sys.exit(-1)

#읽기 전용 모드로 "wave파일"로 부터 읽음--> Wave_read 객체 반환
wf = wave.open(sys.argv[1], 'rb')

#pyaudio 객체 생성
p = pyaudio.PyAudio()

#pyaudio 객체 dpen
stream = p.open(format=p.get_format_from_width(wf.getsampwidth()), #표본의 데이터 크기
                channels=wf.getnchannels(), #1-->mono, 2-->stereo
                rate=wf.getframerate(), #초당 샘플수
                output=True) #출력스트림 여부

data = wf.readframes(CHUNK) #CHUNK(한번에 읽어 올 표본의 갯수)만큼의 데이터 읽어옴

#읽어온 데이터가 존재하는 동안 반복 처리
while data != '':
    stream.write(data) #출력 스트림에 데이터 기록 --> 스피커로 음성 출력
    data = wf.readframes(CHUNK) #CHUNK(한번에 읽어 올 표본의 갯수)만큼의 데이터 읽어옴

stream.stop_stream() #출력 스트림 중지
stream.close() # 출력 스트림 닫기

p.terminate() #pyaudio 객체 해제