# MPU6050 라이브러리 --> 응용 프로그램에서 호출하여 사용

# 필요한 레지스터 주소 설정
PWR_MGMT_1 = 0x6B #Power Management

#가속도계(Accelerometer) 출력 레지스터
#상위바이트의 주소만 정의함, 하위바이트 주소는 +1
ACCL_XOUT = 0x3B
ACCL_YOUT = 0x3D
ACCL_ZOUT = 0x3F
#자이로센서(Zyro Sensor) 출력 레지스터
GYRO_XOUT = 0x43
GYRO_YOUT = 0x45
GYRO_ZOUT = 0x47
#ACCL_XOUT_H = 0x3B #가속도계(Accelerometer) 출력
#ACCL_XOUT_L = 0x3C
#ACCL_YOUT_H = 0x3D
#ACCL_YOUT_L = 0x3E
#ACCL_ZOUT_H = 0x3F
#ACCL_ZOUT_L = 0x40
#TEMP_OUT_H = 0x41 #온도센서(Temperature Sensor) 출력
#TEMP_OUT_L = 0x42
#GYRO_XOUT_H = 0x43 #자이로센서(Gyro Sensor) 출력
#GYRO_XOUT_L = 0x44
#GYRO_YOUT_H = 0x45
#GYRO_YOUT_L = 0x46
#GYRO_ZOUT_H = 0x47
#GYRO_ZOUT_L = 0x48


#클래스 정의
class MPU6050 :
    #객체 생성 시의 초기화 함수,
    #self: 객체 자신, bus: I2C 버스, address: I2C 연결주소(기본값 0X68)
    #메서드이름에서 init양단에 밑줄(_) 2개씩 추가하여야 함(약속)
    def __init__(self, bus, address=0x68) :
        self.bus = bus
        self.address = address
        #파워관리 레지스터에 0을 출력 --> sleep mode 해제
        self.writeByte(PWR_MGMT_1, 0x00)

    #레지스터에 1바이트 크기의 값을 기록
    #self: 객체 자신, reg: 레지스터 주소, value: 값(1바이트)
    #self.address: I2C 연결 주소
    def _writeByte(self, reg, value) :
        self.bus.write_byte_data(self.address, reg, value)

    #레지스터로부터 1바이트 크기의 값을 읽음
    #self: 객체 자신, reg: 레지스터 주소
    #self.address: I2C 연결 주소
    def _readByte(self, reg) :
        value = self.bus.read_byte_data(self.address, reg)
        return value

    #레지스터로부터 2바이트 크기의 값을 읽음
    #음수의 경우 2의 보수 방법을 적용하여 구함
    #self: 객체 자신, reg: 레지스터 주소
    #self.address: I2C 연결 주소
    def _readWord(self, reg) :
        high = self.bus.read_byte_data(self.address, reg)
        low = self.bus.read_byte_data(self.address, reg+1)
        #실제값 ==> 상위바이트 출력값과 하위 바이트 출력값을 조합하여 구함
        #상위바이트 8비트 좌로 이동   : 01100011 00000000
        #하위바이트 비트단위 OR 연산 :         01101111
        #결과값                      : 01100011 01101111
        value = (high<<8) | low
        #음수처리
        if(value > 32768) : #최상위비트가 1, 32768 = 10000000(2)
            value = value - 65536 #2의 보수방법에 의한 음수
        #결과 반환
        return value

    #자이로 센서 읽기 --> x, y, z 축의 값을 상위바이트, 하위바이트로 읽음
    #출력은 2의 보수 방법에 의한 이진수로 출력
    def read_gyro(self) :
        #실제값 ==> 상위바이트 출력값과 하위 바이트 출력값을 조합하여 구함
        #상위바이트 8비트 좌로 이동   : 01100011 00000000
        #하위바이트 비트단위 OR 연산 :         01101111
        #결과값                      : 01100011 01101111
        #GyX = self._readByte(GYRO_XOUT_H) << 8
        #GyX |= self._readByte(GYRO_XOUT_L)
        #GyY = self._readByte(GYRO_YOUT_H) << 8
        #GyY |= self._readByte(GYRO_YOUT_L)
        #GyZ = self._readByte(GYRO_ZOUT_H) << 8
        #GyZ |= self._readByte(GYRO_ZOUT_L)
        #양수값과 음수값을 구분하여 표시 --> 최상위 비트가 1이면 음수
        #2의 보수방법 = 1의 보수 + 1
        #if(GyX >= 0x8000) : GyX = -((65535 - GyX) + 1)
        #if(GyY >= 0x8000) : GyY = -((65535 - GyY) + 1)
        #if(GyZ >= 0x8000) : GyZ = -((65535 - GyZ) + 1)
        GyX = self._readWord(GYRO_XOUT)
        GyY = self._readWord(GYRO_YOUT)
        GyZ = self._readWord(GYRO_ZOUT)
        #결과값 리턴
        return GyX, GyY, GyZ

    #가속도계 읽기 --> x, y, z 축의 값을 상위바이트, 하위바이트로 읽음
    #출력은 2의 보수 방법에 의한 이진수로 출력
    def read_accl(self) :
        #처리과정은 Gyro 센서에서와 동일
        #AcX = self._readByte(ACCL_XOUT_H) << 8
        #AcX |= self._readByte(ACCL_XOUT_L)
        #AcY = self._readByte(ACCL_YOUT_H) << 8
        #AcY |= self._readByte(ACCL_YOUT_L)
        #AcZ = self._readByte(ACCL_ZOUT_H) << 8
        #AcZ |= self._readByte(ACCL_ZOUT_L)
        #양수값과 음수값을 구분하여 표시
        #if(AcX >= 0x8000) : AcX = -((65535 - AcX) + 1)
        #if(AcY >= 0x8000) : AcY = -((65535 - AcY) + 1)
        #if(AcZ >= 0x8000) : AcZ = -((65535 - AcZ) + 1)
        AcX = self._readWord(ACCL_XOUT)
        AcY = self._readWord(ACCL_YOUT)
        AcZ = self._readWord(ACCL_ZOUT)
        #결과값 리턴
        return AcX, AcY, AcZ