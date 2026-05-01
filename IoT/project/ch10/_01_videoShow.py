#카메라 영상을 불러와서 화면에 출력하기
import cv2 #openCV 라이브러리
#cv2.VideoCapture(0)에서 0은 첫번째 카메라 장치
#cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture('/dev/video0')
#cat_movie = cv2.VideoCapture('cat.mp4')

#해상도 확인 및 변경
if cap.isOpened() :
    w = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    h = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    fps = cap.get(cv2.CAP_PROP_FPS)
    print('', w, 'X', h, '', fps)

while cap.isOpened() :
    #영상의 프레임을 읽음, ret==false --> 더 이상 영상이 없음
    ret, frame = cap.read()

    if ret : #영상의 프레임을 읽었음, 너무 커서 크기 조절 함
        #resize_frame = cv2.resize(frame, dsize=(0, 0), 
        # fx=0.2, fy=0.2, interpolation=cv2.INTER_AREA)
        resize_frame = cv2.resize(frame, dsize=(640, 480))
        cv2.imshow('Movie from camera', resize_frame)
        #사용자가 'q'를 누르면 영상 재생 종료
        if(cv2.waitKey(1) == ord('q')) :
            print('사용자가 종료했습니다.')
            break
#이미지 캡쳐 객체 해제 및 윈도우 종료
cap.release()
cv2.destroyAllWindows()