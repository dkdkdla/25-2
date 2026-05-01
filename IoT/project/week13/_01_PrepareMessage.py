# 음성인식을 통해 수행할 명령어에 대한 메시지를 준비함
import os # os 모듈은 운영체제에서 제공하는 기능을 사용하기 위함
from gtts import gTTS # 음성출력 라이브러리(구글 Text-To-Speech)

led_on = gTTS(text=u'불을 켭니다.', lang='ko')
led_on.save('led_on.mp3')

led_off = gTTS(text=u'불을 끕니다.', lang='ko')
led_off.save('led_off.mp3')

os.system('mpg321 led_on.mp3') # mpg321(mp3 구동기)를 이용하여 스피커로 출력
os.system('mpg321 led_off.mp3') # mpg321(mp3 구동기)를 이용하여 스피커로 출력