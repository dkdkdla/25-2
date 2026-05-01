#마이크로부터 입력받은 음성을 MicrophoneStream 클래스를 통해 파일로 저장
import pyaudio #오디오 입출력을 위한 라이브러리
import wave #wave 모듈 불러옴, wave 모듈은 wave 형식의 파일 취급에필요함
#작성한 음MicrophoneStream 클래스를 불러
from microphoneStream import MicrophoneStream

FORMAT = pyaudio.paInt16 #추출된 표본 1개의 크기를 저장할 데이터, 현재는 16비트 정수
CHANNELS = 1 #소리나 음성의 흐름 갯수, 1 --> Mono, 2 --> Stereo, 현재는 모노
RATE = 44100 #초당 표본 추출 횟수, 현재는 1초당 44100번 추출
CHUNK = int(RATE/10) # stream.read() 함수를 통해, 한번에 읽어 올 표본의 갯수
WAVE_OUTPUT_FILENAME = "output3.wav" # 출력할 파일 이름

p = pyaudio.PyAudio() #pyaudio 객체 생성

#frames[]에 받은 데이터를 파일로 기록
#wave 파일 열기, WAVE_FORMAT_PCM 방식만 지원
#옵션 : wb --> 쓰기전용(Wave_write객체 반환), rb --> 읽기 전용(Wave_read객체 반환)
wf = wave.open(WAVE_OUTPUT_FILENAME, 'wb')
wf.setnchannels(CHANNELS) # 1--> mono, 2-->stereo
wf.setsampwidth(p.get_sample_size(FORMAT)) #오디오 데이터 하나의 크기, 현재는 2바이트
wf.setframerate(RATE) #1초당 표본 추출된 오디오 데이터의 갯수

#MicrophoneStream 클래스를 이용하여 값을 읽어옴, 종료는 ^C
try :
	#stream 이름을 객체 생성, with문을 이용한 객체는 __enter__(), __exit__() 자동수행
	with MicrophoneStream(RATE, CHUNK) as stream :
		audio_generator = stream.generator()
		for content in audio_generator :
			wf.writeframes(content)
except : pass

wf.close() #wave 녹음 파일 닫기
p.terminate() #pyaudio 객체 종료