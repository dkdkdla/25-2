/**
 * 파일명 : MessageSet.java
 * 작성일 : 2025. 11. 15.
 * 설명 :
 */
package mysns.sns;

import java.util.ArrayList;

/**
 * @author user
 *
 */
public class MessageSet {
	//메시지
	private Message Message;
	//해당 메시지에 대한 댓글 목록
	private ArrayList<Reply> rlist = new ArrayList<Reply>();
	
	//Generate Getters and Setters
	
	public Message getMessage() {
		return Message;
	}
	public void setMessage(Message message) {
		Message = message;
	}
	public ArrayList<Reply> getRlist() {
		return rlist;
	}
	public void setRlist(ArrayList<Reply> rlist) {
		this.rlist = rlist;
	}
}
