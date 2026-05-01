#히스토그램을 이용하여 얼굴-입술, 윗머리-귀밑머리간 유사도 계산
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
if img is None:
    raise Exception('Fail to open image.')

#faces = face_cascade.detectMultiScale(img_gray, 1.1, 2, 0, (150,150))
faces = face_cascade.detectMultiScale(img_gray)
print('찾은 얼굴 수 : %d' %len(faces))

#모든 얼굴을 순회하며 처리
for (x, y, w, h) in faces:
    #얼굴의 이미지 영역(roi: region of instrest) 자르기
    face_gray = img_gray[y:y+h, x:x+w]
    face_img = img[y:y+h, x:x+w]

    #눈 인식하기
    #eyes = eye_cascade.detectMultiScale(roi_gray)
    #eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 2, 0, (5,5))
    eyes = eye_cascade.detectMultiScale(face_gray, 1.1, 2, 0, (30,30),(80,80))
    print('찾은 눈의 수 : %d' %len(eyes))

    if len(eyes) == 2: #찾은 눈의 수가 2개일 경우
        #얼굴의 중심점, // --> 몫을 취함
        face_center = (x+w//2, y+h//2)
        #눈의 중심점들 --> 현재 눈은 2개 찾음
        eye_centers = [(x+ex+ew//2, y+ey+eh//2) for ex,ey,ew,eh in eyes]
        #보정된 이미지와 보정된 눈의 중심점 구함
        corr_img, corr_eye_centers = correct_image(img, face_center, eye_centers)

        #머리카락/입술 영역 추출 --> faces[0]은 첫번째 얼굴
        #rois --> [hair_upper, hair_lower, lip, hair]
        rois = detect_object(face_center, faces[0])
        #네개의 마스크 구하기, 입력은 네개의 영역과 수정된 이미지의 크기
        #4개의 영역 --> 윗머리, 귀밑머리, 입술, 얼굴(머리카락)
        masks = make_masks(rois, corr_img.shape[:2])
        #for i in range(4):
            #cv2.imshow(str(i), masks[i])

        #유사도 계산 및 출력
        sim = calc_histo(corr_img, rois, masks)
        print('입술-얼굴 유사도 : %.4f' %sim[0])
        print('위-귀밑머리 유사도 : %.4f' %sim[1])
    #else : #눈 미검출
        # print('눈을 검출하지 못함')
#else : #얼굴을 검출하지 못함
    # print('얼굴을 검출하지 못함')
cv2.waitKey(0)
cv2.destroyAllWindows()