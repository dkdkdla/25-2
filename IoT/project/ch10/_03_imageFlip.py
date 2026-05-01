"""
작성한 mycamera.py 라이브러리 활용, 영상을 보여줌
"""
import mycamera #mycamera.py 라이브러리
import cv2 #OpenCV 라이브러리

camera = mycamera.MyPiCamera(640,480) #카메라 객체 생성

#카메라가 열려있는 동안 반복 실행
while(camera.isOpened()) :
    _, frame = camera.read() #영상을 읽어옴

    frame = cv2.flip(frame, -1) #영상을 180도 뒤집음
    cv2.imshow('Camera test !', frame) #OpenCV 이용, 화면 출력

    #ord( )는 글자의 ASCII 코드값을 반환
    #'q'를 누르면 종료
    if(cv2.waitKey(1) == ord('q')) :
        break

cv2.destroyAllWindows()