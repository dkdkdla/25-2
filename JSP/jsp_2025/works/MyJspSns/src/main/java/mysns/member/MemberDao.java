/**
 * 파일명 : MemberDao.java
 * 작성일 : 2025. 11. 14.
 * 설명 :
 */
package mysns.member;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;

import mysns.util.DbMan;

/**
 * @author user
 *
 */
public class MemberDao {
	//데이터베이스 작업 관련 모듈변수 선언
	Connection conn;
	PreparedStatement pstmt;
	ResultSet rs;
	
	/**
	 * 신규 회원 등록
	 * 입력 --> Member 클래스의 객체 --> 사용자 입력 정보 전달받음
	 * 출력 --> boolean --> 회원입력 성공 여부
	 */
	public boolean addMember(Member m) {
		//Connection 객체 구함
		conn = DbMan.getConnection();
		//입력쿼리문을 작성하고, 이를 실행함
		String sql
		= "insert into members(name, uid, passwd, email, joindate) "
		+ "values(?,?,?,?,GETDATE())";
		try {
			pstmt = conn.prepareStatement(sql);
			pstmt.setString(1, m.getName());
			pstmt.setString(2, m.getUid());
			pstmt.setString(3, m.getPasswd());
			pstmt.setString(4, m.getEmail());
			pstmt.executeUpdate();
		}
		catch (SQLException e) {
			//오류가 발생하면 회원가입 실패
			e.printStackTrace();
			return false;
		}
		finally {
			//Connection 객체 반환
			try {
				pstmt.close();
				conn.close();
			} catch (SQLException e) {
				e.printStackTrace();
			}
		}
		//여기에 도달하면 회원가입 성공
		return true;
	}
	
	/**
	 * 메인화면 우측 <sidebar>에 필요한 신규회원 목록
	 * @return
	 */
	public ArrayList<String> getNewMembers() {
		ArrayList<String> newmembers = new ArrayList<String>();
		conn = DbMan.getConnection();
		// 신규 회원 7명의 목록을 갖고오는 쿼리문 작성 및 실행
		String sql = "select TOP 7 * from members order by joindate desc";
		try {
			pstmt = conn.prepareStatement(sql);
			rs = pstmt.executeQuery();
			while(rs.next()) {
				newmembers.add(rs.getString("uid"));
			}
		} catch (SQLException e) {
			e.printStackTrace();
		}
		finally {
			try {
				pstmt.close();
				conn.close();
			} catch (SQLException e) {
				e.printStackTrace();
			}
		}
		return newmembers;
	}
	
	/**
	 * 회원 로그인
	 * 입력 --> uid, passwd
	 * 출력 --> boolean --> 로그인 성공여부
	 * @return
	 */
	public boolean login(String uid, String pwd) {
		conn = DbMan.getConnection();
		//String sql = "select passwd from members where uid = ?";
		String sql = "select * from members where uid = ? and passwd = ?";
		boolean result = false;
		
		try {
			//pstmt = conn.prepareStatement(sql);
			//pstmt.setString(1, uid);
			//rs = pstmt.executeQuery();
			//rs.next();
			//if(rs.getString("passwd").equals(passwd))
			// result=true;
			pstmt = conn.prepareStatement(sql);
			pstmt.setString(1, uid);
			pstmt.setString(2, pwd);
			rs = pstmt.executeQuery();
			//조회된 값이 존재하면 로그인 성공
			if(rs.next()) result=true;
		}
		catch (SQLException e) {
			e.printStackTrace();
			return false;
		}
		finally {
			try {
				pstmt.close();
				conn.close();
			} catch (SQLException e) {
				e.printStackTrace();
			}
		}
		return result;
	}
}