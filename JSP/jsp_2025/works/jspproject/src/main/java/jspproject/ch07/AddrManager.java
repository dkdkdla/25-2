/**
 * 파일명 : AddManager.java
 * 작성일 : 2025. 10. 5.
 * 설명 :
 */
package jspproject.ch07;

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
		// --> 검색처리 위해 리턴값이 List<AddrBean> 형식이 되도록 수정 필요
		public AddrBean getAddr(String username) {
			for(AddrBean ab : addrlist) {
				if(ab.getUsername().equals(username))
					return ab;
			}
			return null;
		}
		public List<AddrBean> search(String searchName) {
		    // 검색 결과를 담을 새로운 리스트 생성
		    List<AddrBean> searchList = new ArrayList<>();

		    // 전체 주소록(addrlist)을 순회하면서
		    for (AddrBean ab : addrlist) {
		        // 만약 주소록의 이름(ab.getUsername())에 검색어(searchName)가 포함되어 있다면
		        if (ab.getUsername().contains(searchName)) {
		            // 검색 결과 리스트에 추가
		            searchList.add(ab);
		        }
		    }
		    return searchList; // 결과 리스트를 반환
		}
		public void delete(String delName) {
		    // addrlist에서 delName과 이름이 같은 AddrBean 객체를 찾아 제거
		    addrlist.removeIf(ab -> ab.getUsername().equals(delName));
		}
}
