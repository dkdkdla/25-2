#마이크로부터 입력받은 음성을 Callback함수를 통해 파일로 저장
import pyaudio #오디오 입출력을 위한 라이브러리
import wave #wave 모듈 불러옴, wave 모듈은 wave 형식의 파일 취급에필요함
import time #일시정지 처리

CHUNK = 1024 # stream.read() 함수를 통해, 한번에 읽어 올 표본의 갯수
FORMAT = pyaudio.paInt16 #추출된 표본 1개의 크기를 저장할 데이터, 현재는 16비트 정수
CHANNELS = 1 #소리나 음성의 흐름 갯수, 1 --> Mono, 2 --> Stereo, 현재는 모노
RATE = 44100 #초당 표본 추출 횟수, 현재는 1초당 44100번 추출
RECORD_SECONDS = 5 #음성 녹음 시간, 현재는 5초
WAVE_OUTPUT_FILENAME = "output2.wav" # 출력할 파일 이름

#Callback 함수 정의, 응용 예제에서 호출하여 등록함
#기능은 마이크로부터 입력된 음성을 frames[] 배열에 추가
def callback(in_data, #오디오 입력 데이터
             frame_count, #데이터의 갯수(=CHUNK)
             time_info, #입력데이터에 대한 시간 정보
             status): #입력데이터에 대한 상태정보
    frames.append(in_data) #프레임에 입력 데이터 추가(append)
    #리턴값 1 -> None : 시스템에 보낼 데이터가 없음
    #리턴값 2 -> paContinue : 오디오 입력이 계속됨을 알려줌
    return (None, pyaudio.paContinue)

p = pyaudio.PyAudio() #pyaudio 객체 생성
frames = [] #음성을 입력할 빈 목록 생성

#pyaudio 객체를 open
stream = p.open(format=FORMAT, #표본의 데이터 크기
                channels=CHANNELS, #1-->mono, 2-->stereo
                rate=RATE, #초당 샘플수
                input=True, #입력스트림 여부
                frames_per_buffer=CHUNK, #한번에 읽을 표본 수
                stream_callback=callback) # 콜백함수 등록

print("Start to record the audio.")
#for 반복문을 통해 데이터를 읽고, 이를 음성 목록에 추가함
#반복횟수는 rate * time / chunk
#for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
#    data = stream.read(CHUNK)
#    frames.append(data)

#pyaudio 객체의 동작 시작
stream.start_stream()

icnt = 0 #오디오 입력 카운터
while stream.is_active(): #pyaudio객체 활성화 상태 확인
    time.sleep(0.1) #0.1초 일시정지
    icnt += 1 #카운터 값 1 증가
    if icnt > RECORD_SECONDS*10 : break #지정된 시간 초과시 녹음 종료
print("Recording is finished.")

stream.stop_stream() #오디오 입력 스트림 중지
stream.close() #오디오 입력 스트림 닫기
p.terminate() #pyaudio 객체 종료

#frames[]에 받은 데이터를 파일로 기록
#wave 파일 열기, WAVE_FORMAT_PCM 방식만 지원
#옵션 : wb --> 쓰기전용(Wave_write객체 반환), rb --> 읽기 전용(Wave_read객체 반환)
wf = wave.open(WAVE_OUTPUT_FILENAME, 'wb')
wf.setnchannels(CHANNELS) # 1--> mono, 2-->stereo
wf.setsampwidth(p.get_sample_size(FORMAT)) #오디오 데이터 하나의 크기, 현재는 2바이트
wf.setframerate(RATE) #1초당 표본 추출된 오디오 데이터의 갯수
wf.writeframes(b''.join(frames)) #음성 데이터 기록
wf.close() #wave 녹음 파일 닫기