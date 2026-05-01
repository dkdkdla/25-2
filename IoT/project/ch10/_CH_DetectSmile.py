import cv2
import numpy as np
# haar_utils에서 전처리 함수만 가져오기
from haar_utils import preprocessing

# Cascade Classifier 로드
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt2.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
# 스마일(웃음) 분류기 로드
smile_cascade = cv2.CascadeClassifier('haarcascade_smile.xml')

# 웃고 있는 이미지(woman4.jpg)를 선택
img, img_gray = preprocessing('woman4.jpg')

if img is None:
    raise Exception('Fail to open image.')

# 얼굴 검출
faces = face_cascade.detectMultiScale(img_gray)
print('찾은 얼굴 수 : %d' % len(faces))

for (x, y, w, h) in faces:
    # 1. 얼굴에 사각형 그리기 (보라색)
    cv2.rectangle(img, (x, y, w, h), (255, 0, 255), 2)
    
    # 얼굴 영역(ROI)을 잘라냄 (눈과 웃음은 얼굴 안에서만 찾음)
    roi_gray = img_gray[y:y+h, x:x+w]
    roi_img = img[y:y+h, x:x+w] # 컬러 이미지 ROI

    # 2. 눈 검출 (얼굴 ROI 안에서)
    # minNeighbors 값을 5 정도로 올려서 안정성 확보
    eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 5, 0, (30,30),(80,80))
    # 찾은 눈의 수 출력 (필요시 주석 해제)
    # print('찾은 눈의 수 : %d' % len(eyes)) 
    for (ex, ey, ew, eh) in eyes:
        # 눈에 사각형 그리기 (초록색)
        cv2.rectangle(roi_img, (ex, ey, ew, eh), (0, 255, 0), 2)

    # 3. 웃음(스마일) 검출 (얼굴 ROI 안에서)
    # 스마일 분류기는 잘못 검출(False Positive)이 많아 minNeighbors 값을 높게 설정
    smiles = smile_cascade.detectMultiScale(roi_gray, 
                                            scaleFactor=1.7, 
                                            minNeighbors=22, 
                                            minSize=(40, 40))
    
    # --- 찾은 스마일 개수 출력 (요청한 코드) ---
    print('찾은 스마일 수 : %d' % len(smiles))
    
    for (sx, sy, sw, sh) in smiles:
        # 웃음에 사각형 그리기 (파란색)
        cv2.rectangle(roi_img, (sx, sy, sw, sh), (255, 0, 0), 2)

# 최종 결과 이미지 출력
cv2.imshow('Smile Detection Result', img)
cv2.waitKey(0)
cv2.destroyAllWindows()