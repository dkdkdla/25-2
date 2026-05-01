# 파이썬에는 Switch~Case~문이 없으며, 이를 대신하여 사용할 수 있는 구문
def getDevice(devId) :
    return {
        u'적색등' : 0,
        u'녹색등' : 1,
        u'청색등' : 2,
        u'선풍기' : 3,
        u'두이야' : 4
        }.get(devId, 5) # 5는 기본 값, 0~4에 해당되지 않을 때 갖는 값

def getAction(status) : # 장치를 켤건지, 끌건지 판단
    return {
        u'켜' : True,
        u'꺼' : False,
        }.get(status, False)

#sInput = '두이야'
#sInput = '에어컨 켜'
#sInput = '적색등 켜'
sInput = '선풍기 꺼'

inpArray = sInput.split(' ') # 문자열을 ' ' 기준으로 분리
print(inpArray)

gpio = getDevice(inpArray[0]) # 장치의 id를 구함

if gpio == 4 :
    message = '네, 명령을 내려 주십시오.'
elif gpio == 5 :
    message = '장치를 찾지 못했습니다.'
else :
    status = getAction(inpArray[1])
    if status :
        message = inpArray[0] + '을(를) 켰습니다.'
    else :
        message = inpArray[0] + '을(를) 껐습니다.'
print(gpio)
#print(status)
print(message)