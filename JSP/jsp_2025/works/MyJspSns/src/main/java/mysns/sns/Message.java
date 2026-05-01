/**
 * 파일명 : Message.java
 * 작성일 : 2025. 11. 15.
 * 설명 :
 */
package mysns.sns;

/**
 * @author user
 *
 */
public class Message {

	private int mid; //게시글 시퀀스 id
	private String uid; //게시글 작성자
	private String msg; //게시글 내용
	private String uploaddate; //게시글 작성일, 시간
	private int favoritecnt; //좋아요 횟수
	private int replycnt; //댓글 갯수
	private String name; //작성자 이름
	
	// *Generate Setters & Getters
	
	public int getMid() {
		return mid;
	}
	public void setMid(int mid) {
		this.mid = mid;
	}
	public String getUid() {
		return uid;
	}
	public void setUid(String uid) {
		this.uid = uid;
	}
	public String getMsg() {
		return msg;
	}
	public void setMsg(String msg) {
		this.msg = msg;
	}
	public String getUploaddate() {
		return uploaddate;
	}
	public void setUploaddate(String uploaddate) {
		this.uploaddate = uploaddate;
	}
	public int getFavoritecnt() {
		return favoritecnt;
	}
	public void setFavoritecnt(int favoritecnt) {
		this.favoritecnt = favoritecnt;
	}
	public int getReplycnt() {
		return replycnt;
	}
	public void setReplycnt(int replycnt) {
		this.replycnt = replycnt;
	}
	public String getName() {
		return name;
	}
	public void setName(String name) {
		this.name = name;
	};
}
