# 키보드로 입력받은 문자열을 구글 gTTS 라이브러리를 활용하여 음성으로 변환/출력
import os # os 모듈은 파일 경로 확인, 파일 삭제, 시스템 명령어 실행을 위해 사용함
from gtts import gTTS # 구글 Text-To-Speech 라이브러리에서 gTTS 클래스를 불러옴

# 문자열을 스피커로 출력하는 함수 (실습 3의 함수 활용)
def do_TTS(text):
    try:
        # gTTS 객체 생성, text=입력문자열, lang='ko' (한국어)
        tts = gTTS(text=text, lang='ko')
        
        # 'readme.mp3' 파일이 이미 존재하면 제거 (os.path.exists로 확인)
        if os.path.exists('readme.mp3'): 
            os.remove('readme.mp3') # 파일 삭제
        
        # 전달된 글자를 'readme.mp3' 파일로 저장
        tts.save('readme.mp3') 
        
        # mpg321 (mp3 구동기)를 이용하여 스피커로 출력 (os.system으로 명령어 실행)
        os.system('mpg321 readme.mp3')
        
    except Exception as e:
        # 오류가 발생할 경우 예외를 처리하여 프로그램이 멈추지 않게 함
        print(f"음성 변환 또는 재생 중 오류 발생: {e}")

# --- 프로그램의 메인 실행 부분 ---
print("글자 읽어주기 프로그램을 시작합니다.")
print("읽어줄 내용을 입력하고 Enter를 누르세요.")
print("종료하시려면 '종료', '중지', 또는 '그만'을 입력하세요.")

# 사용자가 종료 명령을 입력할 때까지 무한 반복
while True:
    try:
        # 키보드로부터 문자열 입력을 받음 (Enter키를 누를 때까지 대기)
        text_input = input("입력: ")

        # '종료', '중지', 혹은 '그만'을 입력하면, 프로그램 실행 종료 (실습 2, 3과 동일)
        if u'종료' in text_input or u'중지' in text_input or u'그만' in text_input:
            print('프로그램을 종료합니다...')
            do_TTS("프로그램을 종료합니다.") # 종료 안내 음성 출력
            break # while 루프(무한 반복)를 빠져나감
        
        # 입력된 내용이 있는지 확인 (strip()으로 앞뒤 공백 제거 후 확인)
        if text_input.strip(): 
            # do_TTS 함수를 호출하여 음성 출력 실행
            do_TTS(text_input)
        else:
            # 입력 내용이 공백일 경우 메시지 출력
            print("입력된 내용이 없습니다.")

    except KeyboardInterrupt:
        # 사용자가 Ctrl+C 등으로 강제 종료 시 예외 처리
        print("\n강제 종료... 프로그램을 종료합니다.")
        break # while 루프를 빠져나감