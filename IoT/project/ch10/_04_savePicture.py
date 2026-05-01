#카메라 영상을 불러와서 화면에 출력, 's' 입력시 사진 저장
import cv2 #openCV 라이브러리
#cv2.VideoCapture(0)에서 0은 첫번째 카메라 장치,cv2.CAP_V4L --> 리눅스
cap = cv2.VideoCapture(0, cv2.CAP_V4L)

#사용자에게 입력을 요청하는 안내문
print('키보드 입력 : q --> 중지, s --> 이미지저장')
#카메라 영상은 끝이 없음
while True :
    #영상의 프레임을 읽음, ret==false --> 더 이상 영상이 없음
    ret, frame = cap.read()

    #현재 프레임(영상) 보이기
    cv2.imshow('Movie from camera',frame)

    #사용자 입력에 따른 처리 'q' --> 종료, 's' --> 저장
    keyIn = cv2.waitKey(1)
    if(keyIn == ord('q')) :
        print('사용자가 종료했습니다.')
        break
    elif(keyIn == ord('s')) :
        print('사용자가 이미지 저장을 요청했습니다.')
        cv2.imwrite('images/image.jpg', frame)
        break
#이미지 캡쳐 객체 해제 및 윈도우 종료
cap.release()
cv2.destroyAllWindows()