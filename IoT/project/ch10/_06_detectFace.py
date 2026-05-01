"""
카메라 영상에서 얼굴 찾기
"""

#라이브러리 불러오기
import cv2
import numpy as np
import mycamera #mycamera.py 라이브러리
width = 640 #해상도 지정
height = 480

#cascade classifier 로드
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt2.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')

#카메라 객체 생성
camera = mycamera.MyPiCamera(width, height)
print("키보드 입력 'q' --> 실행q 중지")

#카메라 영상은 끝이 없음 --> 실행 중지 요청
while True :
    _, img = camera.read() #영상을 읽어옴

    img = cv2.flip(img, -1) #영상을 180도 뒤집음
    #흑백 이미지로 변환
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    #얼굴 찾기
    faces = face_cascade.detectMultiScale(img_gray)
    print('찾은 얼굴 수 : %d' %len(faces))

    #모든 얼굴을 순회하며 처리
    for (x, y, w, h) in faces:
        # 각각의 얼굴에서 (x,y,w,h) 받아와서 사각형을 그리는 코드
        cv2.rectangle(img, (x, y, w, h), (255, 0, 255), 2)
    #현재 영상 보이기
    cv2.imshow("Detection Result", img)
    #'q'를 누르면 종료
    keyin = cv2.waitKey(1)
    if(keyin == ord('q')) :
        print('사용자 요청으로 종료합니다.')
        break
camera.release()
cv2.destroyAllWindows()