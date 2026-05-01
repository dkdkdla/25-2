/**
 * 파일명 : MemberDAO.java
 * 작성일 : 2025. 12. 19.
 * 설명 :
 */
package medical.member;

import java.sql.*;

/**
 * @author user
 *
 */
public class MemberDAO {
	// MemberDAO.java의 registerMember 메서드 내부
	public int registerMember(String userId, String userPw, String userName, String phone, String gender, String birthday) {
	    String sql = "INSERT INTO members (user_id, user_pw, user_name, phone, gender, birthday) VALUES (?, ?, ?, ?, ?, ?)";
	    
	    try (Connection conn = getConnection();
	         PreparedStatement pstmt = conn.prepareStatement(sql)) {
	        
	        pstmt.setString(1, userId);
	        pstmt.setString(2, userPw);
	        pstmt.setString(3, userName);
	        pstmt.setString(4, phone);
	        pstmt.setString(5, gender);

	        // [핵심 수정 부분] 날짜 데이터 유효성 검사
	        if (birthday != null && !birthday.isEmpty()) {
	            pstmt.setDate(6, java.sql.Date.valueOf(birthday));
	        } else {
	            // 값이 없으면 DB에 NULL로 저장
	            pstmt.setNull(6, java.sql.Types.DATE);
	        }

	        return pstmt.executeUpdate();
	    } catch (Exception e) {
	        e.printStackTrace();
	    }
	    return 0;
	}
	
	private Connection getConnection() throws Exception {
	    // 기존에 작성하신 DBConnection 클래스의 메서드를 호출하거나 
	    // 직접 연결 로직을 작성해야 합니다.
	    // 예시: 
	    // return DBConnection.getConnection(); 
	    
	    // 만약 직접 작성한다면:
	    String url = "jdbc:sqlserver://localhost:1433;databaseName=med_manager";
	    String id = "medUser"; // 본인 설정 ID
	    String pw = "pass"; // 본인 설정 PW
	    Class.forName("com.microsoft.sqlserver.jdbc.SQLServerDriver");
	    return java.sql.DriverManager.getConnection(url, id, pw);
	}
	
	public int loginMember(String userId, String userPw) {
	    String sql = "SELECT COUNT(*) FROM members WHERE user_id = ? AND user_pw = ?";
	    
	    try (Connection conn = getConnection();
	         PreparedStatement pstmt = conn.prepareStatement(sql)) {
	        
	        pstmt.setString(1, userId);
	        pstmt.setString(2, userPw);
	        
	        try (ResultSet rs = pstmt.executeQuery()) {
	            if (rs.next()) {
	                // 결과가 1이면 아이디/비번 일치
	                return rs.getInt(1); 
	            }
	        }
	    } catch (Exception e) {
	        e.printStackTrace();
	    }
	    return 0; // 에러 발생 시 실패 처리
	}
}