<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="javax.sql.*,java.sql.*, javax.naming.*" %>
<!DOCTYPE html>
<%--입력으로 전달 받는 내용에 대한 한글 인코딩 지정 --%>
<% request.setCharacterEncoding("utf-8"); %>

<%
	//데이터베이스 연결관련 변수선언
	Connection conn = null;
	PreparedStatement pstmt = null;

	//데이터베이스 연결관련 정보 --> 커넥션풀이 안되는 경우
	//String jdbc_driver = "com.microsoft.sqlserver.jdbc.SQLServerDriver";
	//String jdbc_url = "jdbc:sqlserver://127.0.0.1;DatabaseName=JspDb";
	//String jdbc_user = "JspUser";
	//String jdbc_passwd = "pass";
	///JDBC Driver 로딩
	//Class.forName(jdbc_driver);
	//Connection 객체 생성
	//conn = DriverManager.getConnection(jdbc_url, jdbc_user, jdbc_passwd);

	//DBCP를 활용한 커넥션 얻기
	Context initContext = new InitialContext();
	Context envContext = (Context)initContext.lookup("java:/comp/env");
	DataSource ds = (DataSource)envContext.lookup("jdbc/mssql");
	conn = ds.getConnection();
%>
<html>
<head>
<meta charset="UTF-8">
<title>Insert title here</title>
</head>
<body>
	<div align="CENTER">
		<%
		//결과를 저장하기 위한 객체
		ResultSet rs = null;

		try {
			//PreparedStatement 작성
			String sql = "select * from members";
			pstmt = conn.prepareStatement(sql);
			//결과를 ResultSet클래스의 객체로 받음
			rs = pstmt.executeQuery();
			//루프를 이용하여 모든 요소를 순회
			while(rs.next()){
				out.println(rs.getString("uid") + ", " + rs.getString("name") + ", "
					+ rs.getString("email") + ", " + rs.getString("joindate") + "<BR>");
			}
			//사용한 자원의 반납
			rs.close();
			pstmt.close();
			conn.close();
		}
		catch(Exception e) {
			System.out.println(e);
		}
		%>
	</div>
</body>
</html>