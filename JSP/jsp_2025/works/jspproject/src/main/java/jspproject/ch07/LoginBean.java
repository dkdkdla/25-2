/**
 * 파일명 : LoginBean.java
 * 작성일 : 2025. 10. 5.
 * 설명 :
 */
package jspproject.ch07;

/**
 * @author user
 *
 */
public class LoginBean {
	// 사용자로 부터 입력받은 아이디와 비밀번호 저장
	private String userid;
	private String passwd;
	
	// DB로 부터 가져온 아이디와 비밀번호로 가정함.
	// 수정을 할 수 없도록 final(상수)로 선언
	final String _userid="myuser";
	final String _passwd="1234";
	
	//로그인 계정 정보가 맞는지 확인하는 메서드
	//Source-Generate Getters and Setters 이용 자동 생성
	public String getUserid() {
		return userid;
	}
	public void setUserid(String userid) {
		this.userid = userid;
	}
	public String getPasswd() {
		return passwd;
	}
	public void setPasswd(String passwd) {
		this.passwd = passwd;
	}
	
	//사용자 정의 메서드
	//로그인 계정 정보가 맞는지 확인하는 메서드
	//DAO 패턴의 경우, DO/DAO 분리 --> DAO 클래스에 위치
	public boolean checkUser() {
		if(userid.equals(_userid)&&passwd.equals(_passwd)) {
			return true;
		}
		else
			return false;
	}
}
