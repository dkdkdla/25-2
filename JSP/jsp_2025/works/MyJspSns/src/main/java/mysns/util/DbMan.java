/**
 * 파일명 : DbMan.java
 * 작성일 : 2025. 11. 14.
 * 설명 :
 */
package mysns.util;

import java.sql.Connection;

import java.sql.*;
import javax.naming.*;
import javax.sql.*;

/**
 * @author user
 *
 */
public class DbMan {

	/**
	 * 커넥션 풀을 이용하여 Connection 객체 리턴
	 */
	public static Connection getConnection() {
		Connection conn;
		try {
			//커넥션풀 활용
			Context initContext = new InitialContext();
			Context envContext = (Context) initContext.lookup("java:/comp/env");
			DataSource ds = (DataSource) envContext.lookup("jdbc/mssql");
			conn = ds.getConnection();
			
			//커넥션 풀이 동작하지 않는 경우, 데이터베이스와 직접 연결
			//String jdbc_driver = "com.microsoft.sqlserver.jdbc.SQLServerDriver";
			//String jdbc_url = "jdbc:sqlserver://127.0.0.1:1433;DataBaseName=MyJspSns";
			//String jdbc_user = "JspUser";
			//String jdbc_passwd = "pass";
			//JDBC Driver 로딩
			//Class.forName(jdbc_driver);
			//Connection 객체 생성
			//conn = DriverManager.getConnection(jdbc_url, jdbc_user, jdbc_passwd);
		} 
		catch (Exception e) {
			System.out.println(e);
			e.printStackTrace();
			return null;
		}
		return conn;
	}
}