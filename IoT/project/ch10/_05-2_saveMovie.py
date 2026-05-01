"""
작성한 mycamera.py 라이브러리 활용, 영상을 저장
"""
import mycamera #mycamera.py 라이브러리
import cv2 #OpenCV 라이브러리
width = 640 #해상도 지정
height = 480
fps = 30
fourcc = cv2.VideoWriter_fourcc(*'DIVX')

camera = mycamera.MyPiCamera(width, height) #카메라 객체 생성

#VideoWriter 객체 생성
if camera.isOpened() :
    out = cv2.VideoWriter('./images/movie.avi', #동영상 파일명
                          fourcc, #4문자 코드, 코덱설정
                          fps, #초당 프레임수
                          (int(width), int(height))) #해상도

print("키보드 입력 'q' --> 실행 중지")
#카메라 영상은 끝이 없음 --> 실행 중지 요청
while True :
    _, frame = camera.read() #영상을 읽어옴

    frame = cv2.flip(frame, -1) #영상을 180도 뒤집음
    cv2.imshow('Movie from Camera', frame) #OpenCV 이용, 화면 출력

    #동영상 파일에 현재 프레임을 기록
    out.write(frame)

    #'q'를 누르면 종료
    keyin = cv2.waitKey(1)
    if(keyin == ord('q')) :
        print('사용자 요청으로 종료합니다.')
        break

camera.release()
out.release()
cv2.destroyAllWindows()