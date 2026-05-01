/**
 * 파일명 : DBConnection.java
 * 작성일 : 2025. 12. 19.
 * 설명 :
 */
package medical.common;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

/**
 * @author user
 *
 */
public class DBConnection {
    private static final String URL = "jdbc:sqlserver://localhost:1433;databaseName=med_manager;encrypt=true;trustServerCertificate=true;";
    private static final String USER = "medUser";
    private static final String PASS = "pass";

    public static Connection getConnection() {
        Connection conn = null;
        try {
            Class.forName("com.microsoft.sqlserver.jdbc.SQLServerDriver");
            conn = DriverManager.getConnection(URL, USER, PASS);
            System.out.println("DB 연결 성공!");
        } catch (ClassNotFoundException e) {
            System.out.println("드라이버 로드 실패: " + e.getMessage());
        } catch (SQLException e) {
            System.out.println("연결 실패: " + e.getMessage());
        }
        return conn;
    }
}