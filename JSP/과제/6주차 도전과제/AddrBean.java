/**
 * 파일명 : AddBean.java
 * 작성일 : 2025. 10. 5.
 * 설명 :
 */
package jspproject.ch07;

/**
 * @author user
 *
 */
public class AddrBean {
	//멤버변수 선언 --> 입력할 내용
	private String username;
	private String tel;
	private String email;
	private String gender;
	
	//Source --> Generate Getters and Setters로 추가된 코드
	public String getUsername() {
		return username;
	}
	public void setUsername(String username) {
		this.username = username;
	}
	public String getTel() {
		return tel;
	}
	public void setTel(String tel) {
		this.tel = tel;
	}
	public String getEmail() {
		return email;
	}
	public void setEmail(String email) {
		this.email = email;
	}
	public String getGender() {
		return gender;
	}
	public void setGender(String gender) {
		this.gender = gender;
	}

}
