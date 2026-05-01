/**
 * 파일명 : AddrManager.java
 * 작성일 : 2025. 10. 7.
 * 설명 :
 */
package jspproject.wk6;

import java.util.ArrayList;
import java.util.List;

/**
 * @author user
 *
 */
public class AddrManager {
	// 주소록 목록을 관리하기 위한 ArrayList
	List<AddrBean> addrlist = new ArrayList<AddrBean>();
	
	// 주소록 추가 메서드
	public void add(AddrBean ab) {
		addrlist.add(ab);
	}
	
	// 주소록 목록 전달 메서드
	public List<AddrBean> getAddrList() {
		return addrlist;
	}
	
	// 특정 사용자를 주소록 목록에서 검색하는 메서드
	//--> 검색처리 위해 리턴값이 List<AddrBean> 형식이 되도록 수정 필요
	public AddrBean getAddr(String username) {
		for(AddrBean ab : addrlist) {
			if(ab.getUsername().equals(username))
				return ab;
		}
		return null;
	}
}
