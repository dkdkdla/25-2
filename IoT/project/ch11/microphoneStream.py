#마이크로부터 입력받는 과정을 MicrophoneStream 클래스로 구현
import pyaudio #오디오 입출력을 위한 라이브러리
#six 패키지는 python2와 python3의 호환성 문제를 해결하기 위해 도입
#queue는 FIFO구조이며, 버퍼(buffer)로 활용
from six.moves import queue

class MicrophoneStream(object): #마이크 입력 클래스
	#초기 설정
	def __init__(self, rate, chunk):
		self._rate = rate
		self._chunk = chunk
		#print('init')
		# 마이크 입력 버퍼 생성
		self._buff = queue.Queue()
		#print('queue')
		self.closed = True #객체 생성시 열리지 않은 상태

	# 클래스 열면 호출함.
	def __enter__(self):
		print('__음성 녹음 시작__')
		# pyaudio 인터페이스 생성
		self._audio_interface = pyaudio.PyAudio()
		# 실제 버퍼가 쌓이면 이곳이 호출됨
		self._audio_stream = self._audio_interface.open(
			format=pyaudio.paInt16, # 16비트
			channels=1, # 모노
			rate=self._rate, #초당 샘플수
			input=True, #입력모드
			frames_per_buffer=self._chunk, # stream.read()로 한번에 읽을 표본수
			stream_callback=self._fill_buffer, #콜백함수 등록, _fill_buffer 콜백함수
		)
		self.closed = False #이 때 객체를 열어 둠
		return self

	# 클래스 종료 시 호출함.
	def __exit__(self, type, value, traceback):
		print('__음성 녹음 종료__')
		# 클래스 종료시 발생
		# pyaudio 종료
		self._audio_stream.stop_stream()
		self._audio_stream.close()
		self.closed = True
		# Signal the generator to terminate so that the client's
		# streaming_recognize method will not block the process termination.
		self._buff.put(None)
		self._audio_interface.terminate()

	# 마이크 버퍼가 쌓이면(CHUNK = 1024) 이 함수 호출 됨.
	def _fill_buffer(self, in_data, frame_count, time_info, status_flags):
		# 마이크 입력 받으면 큐에 넣고 리턴
		self._buff.put(in_data)#버퍼(queue)에 입력 데이터 추가(append)
		#리턴값 1 -> None : 시스템에 보낼 데이터가 없음
		#리턴값 2 -> paContinue : 오디오 입력이 계속됨을 알려줌
		return None, pyaudio.paContinue

	# 제너레이터 함수
	def generator(self):
		# 클래스 종료될 때까지 무한 루프 돌림
		while not self.closed:
			# 큐에 데이터를 기다림.
			# block 상태임.
			chunk = self._buff.get()
			# 데이터가 없다면 문제 있음
			if chunk is None:
				return
			
			# data에 마이크 입력 받기
			data = [chunk]

			# 추가로 받을 마이크 데이터가 있는지 체크
			while True:
				try:
					# 데이터가 더 있는지 체크
					chunk = self._buff.get(block=False)
					if chunk is None:
						return
					# 데이터 추가
					data.append(chunk)
				except queue.Empty:
					# 큐에 데이터가 더이상 없다면 break
					break
			
			#마이크 데이터를 리턴해줌
			yield b''.join(data)
# [MicrophoneStream 클래스 정의 끝]