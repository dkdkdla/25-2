#카메라 영상을 불러와서 특정 프레임을 사진으로 저장하기
import cv2 #openCV 라이브러리
#cv2.VideoCapture(0)에서 0은 첫번째 카메라 장치,cv2.CAP_V4L --> 리눅스
cap = cv2.VideoCapture(0, cv2.CAP_V4L)

#해상도 및 초당 프레임 수 확인
if cap.isOpened() :
    w = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    h = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    fps = cap.get(cv2.CAP_PROP_FPS)
    print('', w, 'X', h, '', fps)
    fourcc = cv2.VideoWriter_fourcc(*'DIVX')
    #VideoWriter 객체 생성
    out = cv2.VideoWriter('images/movie.avi', #동영상 파일명
                          fourcc, #4문자 코드, avi 영상의 코덱
                          fps, #초당 프레임 수
                          (int(w),int(h))) #프레임의 크기

#사용자에게 입력을 요청하는 안내문
print('키보드 입력 : q --> 중지')
#카메라 영상은 끝이 없음
while True :
    #영상의 프레임을 읽음, ret==false --> 더 이상 영상이 없음
    ret, frame = cap.read()

    #현재 프레임(영상) 보이기
    cv2.imshow('Movie from camera',frame)
    
    #현재 프레임 영상을 동영상에 기록
    out.write(frame)

    #사용자 입력에 따른 처리
    # 'q' --> 영상 저장 종료, 현재 시간까지 동영상 저장
    keyIn = cv2.waitKey(1)
    if(keyIn == ord('q')) :
        print('사용자가 종료했습니다.')
        break
#이미지 캡쳐 객체 해제 및 윈도우 종료
cap.release()
out.release()
cv2.destroyAllWindows()