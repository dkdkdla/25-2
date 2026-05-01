/**
 * 파일명 : Reply.java
 * 작성일 : 2025. 11. 15.
 * 설명 :
 */
package mysns.sns;

/**
 * @author user
 *
 */
public class Reply {

	private int rid; //답글 시퀀스 id
	private int mid; //원본글 id
	private String reply; //답글 내용
	private String uid; //답글 작성자
	private String uploaddate; //답글 작성일자
	private String name; //작성자 이름
	
	// Setters & Getters
	
	public int getRid() {
		return rid;
	}
	public void setRid(int rid) {
		this.rid = rid;
	}
	public int getMid() {
		return mid;
	}
	public void setMid(int mid) {
		this.mid = mid;
	}
	public String getReply() {
		return reply;
	}
	public void setReply(String reply) {
		this.reply = reply;
	}
	public String getUid() {
		return uid;
	}
	public void setUid(String uid) {
		this.uid = uid;
	}
	public String getUploaddate() {
		return uploaddate;
	}
	public void setUploaddate(String uploaddate) {
		this.uploaddate = uploaddate;
	}
	public String getName() {
		return name;
	}
	public void setName(String name) {
		this.name = name;
	}
}
