"""
작성한 mycamera.py 라이브러리 활용, 스틸컷 영상을 저장
"""
import mycamera #mycamera.py 라이브러리
import cv2 #OpenCV 라이브러리

camera = mycamera.MyPiCamera(640,480) #카메라 객체 생성

#카메라가 열려있는 동안 반복 실행
while(camera.isOpened()) :
    _, frame = camera.read() #영상을 읽어옴

    frame = cv2.flip(frame, -1) #영상을 180도 뒤집음
    cv2.imshow('Camera test !', frame) #OpenCV 이용, 화면 출력

    #'q'를 누르면 종료, 's'를 누르면 스틸컷 저장
    keyin = cv2.waitKey(1)
    if(keyin == ord('q')) :
        print('사용자 요청으로 종료합니다.')
        break
    elif(keyin == ord('s')) :
        print('사용자가 저장을 요청했습니다.')
        cv2.imwrite('images/image.jpg', frame)
        break

camera.release()
cv2.destroyAllWindows()