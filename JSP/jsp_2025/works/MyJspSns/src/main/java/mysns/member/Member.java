/**
 * 파일명 : Member.java
 * 작성일 : 2025. 11. 14.
 * 설명 :
 */
package mysns.member;

import java.util.Date;

/**
 * @author user
 *
 */
public class Member {
	private String name;   // 회원 이름
	private String uid;    // 회원 아이디(로그인용)
	private String passwd; // 로그인 비밀번호
	private String email;  // 이메일 주소
	private Date joindate; // 가입일
	
	// --- Source - Generate Getters & Setters ---
	
	public String getName() {
		return name;
	}
	
	public void setName(String name) {
		this.name = name;
	}
	
	public String getUid() {
		return uid;
	}
	
	public void setUid(String uid) {
		this.uid = uid;
	}
	
	public String getPasswd() {
		return passwd;
	}
	
	public void setPasswd(String passwd) {
		this.passwd = passwd;
	}
	
	public String getEmail() {
		return email;
	}
	
	public void setEmail(String email) {
		this.email = email;
	}
	
	public Date getJoindate() {
		return joindate;
	}
	
	public void setJoindate(Date joindate) {
		this.joindate = joindate;
	}
}