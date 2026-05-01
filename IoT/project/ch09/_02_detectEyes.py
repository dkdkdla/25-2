#라이브러리 불러오기
import cv2
import numpy as np

#전처리(preprocessor) 처리 루틴 정의
def preprocessing(fname):
    img = cv2.imread('images/'+fname, cv2.IMREAD_COLOR)

    if img is None: #이미지 로드 실패
       return None, None

    #cv2.imshow('color image', img)

    #흑백 이미지로 변환
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    #cv2.imshow('gray image', img_gray)

    #히스토그램 평활화 --> 흑백이미지에서 명암비 향상 기법
    img_gray = cv2.equalizeHist(img_gray)
    #cv2.imshow('histogram image', img_gray)
    return img, img_gray

#cascade classifier 로드
#haarcascade_frontalface_default.xml보다 haarcascade_frontalface_alt2.xml를
#사용할 때, 검색 능력이 향상됨. 9명의 사진으로 비교해 보길 권장
#face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt2.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')


#얼굴을 감지하지 못한 상태에서는 눈 검출 불가능, woman5.jpg는 실습에서 제외
#img, img_gray = preprocessing('man.jpg')
img, img_gray = preprocessing('woman1.jpg')
#img, img_gray = preprocessing('woman2.jpg')
#img, img_gray = preprocessing('woman3.jpg')
#img, img_gray = preprocessing('woman4.jpg')
#img, img_gray = preprocessing('womans.jpg')
#img, img_gray = preprocessing('humans.jpg')

#이미지 로드에 실패할 경우 예외(Exception) 발생시킴
if img is None :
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