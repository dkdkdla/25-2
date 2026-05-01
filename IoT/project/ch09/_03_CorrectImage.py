#보정된 이미지 구하기
#전처리 함수 및 보정이미지 함수 포함
from haar_utils import *

#cascade classifier 로드
#face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt2.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')


#img, img_gray = preprocessing('man.jpg')
img, img_gray = preprocessing('woman1.jpg')
#img, img_gray = preprocessing('woman2.jpg')
#img, img_gray = preprocessing('woman3.jpg')

#이미지 로드에 실패할 경우 예외(Exception) 발생시킴
if img is None:
    raise Exception('Fail to open image.')

#faces = face_cascade.detectMultiScale(img_gray, 1.1, 2, 0, (150,150))
faces = face_cascade.detectMultiScale(img_gray)
print('찾은 얼굴 수 : %d' %len(faces))

#모든 얼굴을 순회하며 처리
for (x, y, w, h) in faces:
    # 각각의 얼굴에서 (x,y,w,h) 받아와서 사각형을 그리는 코드
    # 색깔은 보라
    cv2.rectangle(img, (x, y, w, h), (255, 0, 255), 2)

    #얼굴의 이미지 영역(roi: region of instrest) 자르기
    roi_gray = img_gray[y:y+h, x:x+w]
    roi_img = img[y:y+h, x:x+w]

    #눈 인식하기
    #eyes = eye_cascade.detectMultiScale(roi_gray)
    #eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 2, 0, (5,5))
    eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 2, 0, (30,30),(80,80))
    print('찾은 눈의 수 : %d' %len(eyes))

    if len(eyes) == 2 : #찾은 눈의 수가 2개일 경우
        #rot_matrix 계산에서 TypeError 발생 시, face_center = (int(x+w//2), int(y+h//2))
        face_center = (x+w//2, y+h//2) # 얼굴의 중심점, // --> 몫을 취함
        #눈의 중심점들 --> 현재 눈은 2개 찾음
        eye_centers = [(x+ex+ew//2, y+ey+eh//2) for ex,ey,ew,eh in eyes]
        #보정된 이미지와 보정된 눈의 중심점 구함
        corr_img, corr_eye_centers = correct_image(img, face_center, eye_centers)
        #눈의 주위에 원그리
        cv2.circle(corr_img, tuple(corr_eye_centers[0]), 20, (0, 255, 0), 2)
        cv2.circle(corr_img, tuple(corr_eye_centers[1]), 20, (0, 255, 0), 2)
    #else : #눈 미검출
        # print('눈을 검출하지 못함')
    #else : #얼굴을 검출하지 못함
        # print('얼굴을 검출하지 못함')
cv2.imshow('original image', img)
cv2.imshow('corrected image', corr_img)
cv2.waitKey(0)
cv2.destroyAllWindows()