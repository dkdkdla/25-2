"""
picamera2 라이브러리를 활용하여 opencv에서 사용가능한 형식으로 변경하는 프로그램
향후 이 라이브러리를 이용하여 실습을 진행함
"""
from picamera2 import Picamera2 #카메라의 하드웨어 제어 라이브러리
import numpy as np #넘파이, 카메라 이미지 데이터를 배열형태로 처리

#클래스 정의
class MyPiCamera :
    def __init__(self, width, height) : #생성자(인수는 해상도)
        self.picam2 = Picamera2() #카메라 객체, 카메라와의 상호작용
        self.width = width
        self.height = height
        self.is_open = True

        try :
            self.config = self.picam2.create_video_configuration(
                main={"format":"RGB888", "size":(width,height)})
            #self.cap.align_coniguration(self.config)
            self.picam2.configure(self.config)
            self.picam2.start() #카메라 캡쳐 시작
        except Exception as e : #카메라 초기화에 실패한 경우 호출
            print("카메라 초기화 실패!", e)
            self.is_open = False
        
        return

    #카메라의 이미지를 읽어 numpy 배열로 반환, 반환값은 카메라 활성화 여부 및 이미지
    def read(self, dst=None) :
        #"None" 상태로 반환되는 것을 방지하기 위해 빈 이미지를 생성
        if dst is None :
            dst = np.empty((self.height, self.width, 3), dtype=np.uint8)

        if self.is_open : #이미지를 캡쳐하고 dst(destination, 목적지)에 저장
            dst = self.picam2.capture_array()
        #이 시점에서의 dst는 비어 있거나 캡쳐한 이미지
        return self.is_open, dst

    def isOpened(self) : # 카메라 활성화 상태 확인
        return self.is_open

    def release(self) : #카메라 리소스 정리
        if self.is_open is True :
            self.picam2.close()
            self.is_open = False
        return

#동작 테스트
if __name__ == "__main__" : #현재 스크립트가 직접 실행되는지 확인
    import cv2 #OpenCV 라이브러리
    camera = MyPiCamera(640, 480) #640x480 해상도로 카메라 인스턴스 생성

    while camera.isOpened() : #카메라가 활성화되어 있는동안 실행
        _, image = camera.read() #카메라로부터 이미지를 가져옴
        cv2.imshow("mycamera", image) #화면에 이미지(한 프레임) 출력

        if cv2.waitKey(1) == ord('q') : # 키보드 입력을 기다리며, 'q'가 입력되면 종료
            break
    cv2.destroyAllWindows()