#카메라 영상을 불러와서 화면에 출력하기
import cv2 #openCV 라이브러리
#cv2.CAP_V4L 사용
cap = cv2.VideoCapture(0, cv2.CAP_V4L)

#해상도 확인 및 변경
if cap.isOpened() :
    w = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    h = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    fps = cap.get(cv2.CAP_PROP_FPS)
    print('', w, 'X', h, '', fps)

    #허용된 값이 아닐 경우 영상이 깨어지기로 함
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1600)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 900)
    cap.set(cv2.CAP_PROP_FPS, 30)

    w = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    h = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    fps = cap.get(cv2.CAP_PROP_FPS)
    print('', w, 'X', h, '', fps)

while cap.isOpened() :
    #영상의 프레임을 읽음, ret==false --> 더 이상 영상이 없음
    ret, frame = cap.read()

    if ret :
        cv2.imshow('Movie from camera',frame)
        #사용자가 'q'를 누르면 영상 재생 종료
        if(cv2.waitKey(1) == ord('q')) :
            print('사용자가 종료했습니다.')
            break
#이미지 캡쳐 객체 해제 및 윈도우 종료
cap.release()
cv2.destroyAllWindows()