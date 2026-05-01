#라이브러리 불러오기
import cv2
import numpy as np

#전처리(preprocessor) 처리 루틴 정의
def preprocessing(fname):
    img = cv2.imread('images/'+fname, cv2.IMREAD_COLOR)

    if img is None : #이미지 로드 실패
       return None, None

    #cv2.imshow('color image', img)

    # 흑백 이미지로 변환
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    #cv2.imshow('gray image', img_gray)

    #히스토그램 평활화 --> 흑백이미지에서 명암비 향상 기법
    img_gray = cv2.equalizeHist(img_gray)
    #cv2.imshow('histogram image', img_gray)
    return img, img_gray


#기울어진 얼굴의 각도 보정
def correct_image(img, face_center, eye_centers):
    pt0, pt1 = eye_centers #좌우 눈의 중심좌표

    if pt0[0] > pt1[0] : #좌우 눈의 위치를 변경
        pt0, pt1 = pt1, pt0
    dx, dy = np.subtract(pt1, pt0) # 두 눈의 좌표간 차분 계산

    angle = cv2.fastAtan2(float(dy), float(dx)) # 역 탄젠트로 기울어진 각도 계산

    #기울어진 각도로 회전시킬 변환행렬 구함
    #변환행렬은 2X3의 이차원 행렬 --> [[1,0,x축이동],[0,1,y축이동]]
    #cv2.getRotationMatrix2D(center, angle, scale)
    # center: 회전의 중심
    # angle(θ): 회전 각도, 반시계방향 양수, 시계방향 음수
    # scale: 이미지의 스케일링 값(크기 변경)
    rot_matrix = cv2.getRotationMatrix2D(face_center, angle, 1)

    #배열의 행과 열을 바꿈 : h/w --> w/h
    #print(img.shape) --> (225, 400, 3)
    #print(img.shape[1::-1]) --> (400, 225)
    size = img.shape[1::-1]
    #wrapAffine() : 이미지의 위치를 변경하는 변환 --> 보정 이미지 도출
    #cv2.warpAffine(src, M, dsize, [interpolation])
    #src : Image, M : 변환 행렬, dsize(tuple) : output image size(w:columns,h:rows)
    #interpolation : 축소 --> cv2.INTER_AREA, 확대 --> cv2.INTER_CUBIC, cv2.INTER_LINEAR
    img_correction = cv2.warpAffine(img, rot_matrix, size, cv2.INTER_CUBIC)

    #눈의 좌표 변환 : 행렬차원 증가 --> 변환 --> 행렬 차원

#------윗/귀밑머리 및 입술 영역 추출을 위한 메서드------
#원소 튜플 2개용 4원소 튜플 1개로 변환
#np.ravel() : 2차원 배열 --> 1차원 배열, astype() : dtype 변경
def define_roi(pt, size):
    return np.ravel((pt, size)).astype('int')

#얼굴영역, 입술영역, 윗머리 영역, 귀밑머리 영역 구하기
def detect_object(center, face) :
    #face[x, y, w, h] --> w, h 추출
    w, h = np.array(face[2:4])
    #얼굴 중심 좌표를 ndarray 객체로 변경
    center = np.array(center)
    #print(center)

    #얼굴 영역의 비율 구하기, w의 45%, h의 65%
    gap_face = np.multiply((w, h), (0.45, 0.65))
    #머리카락의 시작점 및 끝 지점 좌표 구하기, 중심에서 gap_face만큼 차
    pt_face_start = center - gap_face
    pt_face_end = center + gap_face
    hair = define_roi(pt_face_start, pt_face_end - pt_face_start)
    #print(hair)

    #머리카락 부분 구하기, 윗머리 : face의 위 40%, 귀밑머리 : face의 아래부분
    size = np.multiply(hair[2:4], (1, 0.4))
    hair_upper = define_roi(pt_face_start, size) #윗 머리
    hair_lower = define_roi(pt_face_end - size, size) #귀밑머리

    #입술 영역의 비율 구하기, w의 18%, h의 10%
    gap_lip = np.multiply((w, h), (0.18, 0.10))
    #입술의 중심 좌표 : face center 하단 30% 지점
    lip_center = center + (0, int(h*0.3))
    #입술의 시작점 및 끝 지점 좌표 구하기, 중심에서 gap_lip만큼 차
    pt_lip_start = lip_center - gap_lip
    pt_lip_end = lip_center + gap_lip
    #입술 부분 구하기
    lip = define_roi(pt_lip_start, pt_lip_end - pt_lip_start)
    #결과 리턴
    return [hair_upper, hair_lower, lip, hair]
#----히스토그램 비교를 위한 메서드----
#마스크 제작을 위한 타원 그리기
def draw_ellipse(img, roi, ratio, color, thickness=cv2.FILLED):
    x, y, w, h = roi #roi로부터 좌표와 크기를 읽어옴
    center = (x+w//2, y+h//2) #타원의 중심
    size = (int(w*ratio), int(h*ratio)) #타원의 크기, scaling factor 적용
    cv2.ellipse(img, center, size, 0, 0, 360, color, thickness)
    return img

#히스토그램을 생성하기 위한 4개의 마스크 만들기
def make_masks(rois, shape):
    #베이스 마스크 --> 주어진 영역(shape)에 255(흰색)를 채우는 행렬
    base_mask = np.full(shape, 255, np.uint8)
    #얼굴 영역에 검은 색(0) 타원을 그림 --> 머리카락 부분은 흰색
    #rois[3] --> face, 0.45 --> 크기를 약간 줄임(절반(50%) --> 45%)
    hair_mask = draw_ellipse(base_mask, rois[3], 0.45, 0)
    #cv2.imshow('hair_mask', hair_mask)
    #hair_mask를 복사한 후, 입술 영역에 흰색(255) 타원을 그림
    #rois[2] --> lip, 0.40 --> 크기를 약간 줄임(절반(50%) --> 40%)
    lip_mask = draw_ellipse(np.copy(hair_mask), rois[2], 0.40, 255)
    #cv2.imshow('lip_mask', lip_mask)
    #4개의 마스크 생성
    #masks[0] --> 윗머리, masks[1] --> 귀밑머리, masks[2] --> 입술, masks[4] --> 얼굴
    masks = [hair_mask, hair_mask, lip_mask, ~lip_mask]
    #형성된 마스크에서 필요한 부분만 추출
    #zip() --> 두 배열을 tuple 형식으로 합침
    #ex) zip([1,2,3],['a','b','c'] --> (1,'a'),(2,'b'),(3,'c')
    masks = [mask[y:y+h,x:x+w] for mask,(x,y,w,h) in zip(masks, rois)]

    return masks

#남녀 판단
#sims[0](입술-얼굴 유사도)가 크면(>0.2) 여자일 가능성 높음
#--> sims[1] 판단기준 강화 0.25, 아니면 0.1
def classify_gender(img, sims):
    #sim[0](입술-얼굴 유사도)에 따라 제2 판단기준 결정
    criteria = 0.25 if sims[0] > 0.2 else 0.1
    #sims[1](윗-귀밑머리 유사도)에 따라 성별 구분 완료
    gender = 'Woman' if sims[1] > criteria else 'Man'
    #유사도 화면 출력
    print(gender+' : 입술-얼굴 유사도 %.4f, 윗-귀밑머리 유사도 %.4f' %(sims))
    return gender

#화면에 영역별 구분을 위한 도형 출력
def display(img, face_center, eye_centers, rois, gender):
    #얼굴 중심에 원 그리기
    cv2.circle(img, face_center, 2, (0, 0, 255), 2)
    #눈의 주위에 원그리기
    cv2.circle(img, tuple(eye_centers[0]), 20, (0, 255, 0), 2)
    cv2.circle(img, tuple(eye_centers[1]), 20, (0, 255, 0), 2)
    #입술과 얼굴에 타원 그리기
    draw_ellipse(img, rois[2], 0.45, (0,0,255), 2)
    draw_ellipse(img, rois[3], 0.45, (0,0,255), 2)
    #이미지에 성별 출력
    cv2.putText(img, gender, (10,30), cv2.FONT_HERSHEY_DUPLEX, 1.0, (255,0,0), 3)
    #이미지 출력하기
    cv2.imshow('final result', img)