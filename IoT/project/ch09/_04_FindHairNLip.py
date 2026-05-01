# 영역 추출하기 --> 성별판단 기준
#전처리 함수 및 보정이미지 함수 포함
from haar_utils import *

#cascade classifier 로드
#face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt2.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')


#img, img_gray = preprocessing('man.jpg')
img, img_gray = preprocessing('woman1.jpg')
#img, img_gray = preprocessing('woman2.jpg')

#이미지 로드에 실패할 경우 예외(Exception) 발생시킴
if img is None :
    raise Exception('Fail to open image.')

#faces = face_cascade.detectMultiScale(img_gray, 1.1, 2, 0, (150,150))
faces = face_cascade.detectMultiScale(img_gray)
print('찾은 얼굴 수 : %d' %len(faces))

#모든 얼굴을 순회하며 처리
for (x, y, w, h) in faces:
    #얼굴의 이미지 영역(roi: region of instrest) 자르기
    roi_gray = img_gray[y:y+h, x:x+w]
    roi_img = img[y:y+h, x:x+w]

    #눈 인식하기
    #eyes = eye_cascade.detectMultiScale(roi_gray)
    #eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 2, 0, (5,5))
    eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 2, 0, (30,30),(80,80))
    print('찾은 눈의 수 : %d' %len(eyes))

    if len(eyes) == 2: #찾은 눈의 수가 2개일 경우
        face_center = (x+w//2, y+h//2) # 얼굴의 중심점, // --> 몫을 취함
        #눈의 중심점들 --> 현재 눈은 2개 찾음
        eye_centers = [(x+ex+ew//2, y+ey+eh//2) for ex,ey,ew,eh in eyes]
        #보정된 이미지와 보정된 눈의 중심점 구함
        corr_img, corr_eye_centers = correct_image(img, face_center, eye_centers)
        #머리카락/입술 영역 추출 --> faces[0]은 첫번째 얼굴
        #rois --> [hair_upper, hair_lower, lip, hair]
        rois = detect_object(face_center, faces[0])
        #윗머리, 귀밑머리, 입술 주위에 사각형 그리기
        #print(rois[2])
        cv2.rectangle(corr_img, rois[0], (255,0,255), 2) #윗머리
        cv2.rectangle(corr_img, rois[1], (255,0,255), 2) #귀밑머리
        cv2.rectangle(corr_img, rois[2], (255,0,0), 2) #입술
        cv2.rectangle(corr_img, rois[3], (0,255,0), 1) #hair
        #얼굴 중심에 원 그리기
        #cv2.circle(corr_img, face_center, 2, (0, 0, 255), 2)
        #머리카락 영역 주위에 타원 그리기
        #x, y, w, h = rois[3]
        #cv2.ellipse(corr_img, face_center, (w//2,h//2), 0, 0, 360, (0,0,255), 2)
    #else : #눈 미검출
        # print('눈을 검출하지 못함')
#else : #얼굴을 검출하지 못함
    # print('얼굴을 검출하지 못함')
cv2.imshow('detection result', corr_img)
cv2.waitKey(0)
cv2.destroyAllWindows()