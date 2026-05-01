/**
 * 파일명 : Bbs.java
 * 작성일 : 2025. 11. 14.
 * 설명 :
 */
package mysns.bbs;

/**
 * @author user
 *
 */
public class Bbs {
	//viewbbs의 필드명와 동일하게 설정
	private int bid; //글번호
	private String title; //글제목
	private String contents; //글 내용
	private String uid; //작성자 userid
	private String uploaddate; //작성일
	private int hits; //조회수
	private String name; //작성자 성명
	private String filename; //파일 이름
	
	//Generate Getters and Setters
	public int getBid() {
		return bid;
	}
	public void setBid(int bid) {
		this.bid = bid;
	}
	public String getTitle() {
		return title;
	}
	public void setTitle(String title) {
		this.title = title;
	}
	public String getContents() {
		return contents;
	}
	public void setContents(String contents) {
		this.contents = contents;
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
	public int getHits() {
		return hits;
	}
	public void setHits(int hits) {
		this.hits = hits;
	}
	public String getName() {
		return name;
	}
	public void setName(String name) {
		this.name = name;
	}
	public String getFilename() {
		return filename;
	}
	public void setFilename(String filename) {
		this.filename = filename;
	}
	
}
