#성별 분류 작업
#전처리 함수 및 보정이미지 함수 포함
from haar_utils import *
import mycamera #mycamera.py 라이브러리
width = 640 #해상도 지정
height = 480

#cascade classifier 로드
#face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt2.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')

#카메라 객체 생성
camera = mycamera.MyPiCamera(width, height)

print("키보드 입력 'q' --> 실행q 중지")
#카메라 영상은 끝이 없음 --> 실행 중지 요청
while True :
    #'q'를 누르면 종료
    keyin = cv2.waitKey(1)
    if(keyin == ord('q')) :
        print('사용자 요청으로 종료합니다.')
        break

    _, img = camera.read() #영상을 읽어옴

    img = cv2.flip(img, -1) #영상을 180도 뒤집음
    #흑백 이미지로 변환
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    #얼굴 찾기
    faces = face_cascade.detectMultiScale(img_gray)
    print('찾은 얼굴 수 : %d' %len(faces))
    #화면 출력
    cv2.imshow('Detect Gender', img)
    #얼굴을 찾지 못하면 다음과정은 건너 뜀
    if len(faces) == 0 :
        continue

    #모든 얼굴을 순회하며 처리
    for (x, y, w, h) in faces:
        #얼굴의 이미지 영역(roi: region of instrest) 자르기
        face_gray = img_gray[y:y+h, x:x+w]
        face_img = img[y:y+h, x:x+w]
        #눈 인식하기
        #eyes = eye_cascade.detectMultiScale(roi_gray)
        #eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 2, 0, (5,5))
        eyes = eye_cascade.detectMultiScale(face_gray, 1.1, 2, 0, (30,30),(80,80))
        #print('찾은 눈의 수 : %d' %len(eyes))

        if len(eyes) == 2 : #찾은 눈의 수가 2개일 경우 후속 과정 진행
            face_center = (x+w//2, y+h//2) # 얼굴의 중심점, // --> 몫을 취함
            #눈의 중심점들 --> 현재 눈은 2개 찾음
            eye_centers = [ (x+ex+ew//2, y+ey+eh//2) for ex,ey,ew,eh in eyes]
            #보정된 이미지와 보정된 눈의 중심점 구함
            corr_img, corr_eye_centers = correct_image(img, face_center, eye_centers)
            
            #머리카락/입술 영역 추출 --> faces[0]은 첫번째 얼굴
            #rois --> [hair_upper, hair_lower, lip, hair]
            rois = detect_object(face_center, faces[0])
            #네개의 마스크 구하기, 입력은 네개의 영역과 수정된 이미지의 크기
            #4개의 영역 --> 윗머리, 귀밑머리, 입술, 얼굴(머리카락)
            masks = make_masks(rois, corr_img.shape[:2])
            
            #유사도 계산 및 출력
            sims = calc_histo(corr_img, rois, masks)
            #남녀 성별 구분 --> 이미지 및 출력문으로 성별 표시
            gender = classify_gender(img, sims)
            # 각각의 얼굴에서 (x,y,w,h) 받아와서 사각형을 그리는 코드
            cv2.rectangle(img, (x, y, w, h), (255, 0, 255), 2)
            #이미지의 얼굴 위에 성별 출력
            cv2.putText(img, gender, (x, y-20), cv2.FONT_HERSHEY_DUPLEX, 1.0, (255,0,0),3)
    #화면 출력
    cv2.imshow('Detect Gender', img)

camera.release()
cv2.destroyAllWindows()