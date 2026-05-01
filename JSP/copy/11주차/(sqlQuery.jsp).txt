<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib uri="http://java.sun.com/jsp/jstl/sql" prefix="sql" %>
<%@ taglib uri="http://java.sun.com/jsp/jstl/core" prefix="c" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>dbcp_test</title>
</head>
<body>

<sql:query sql="select * from members" var="rs" dataSource="jdbc/mssql" />
<h2>결과출력</h2>
<HR>
<c:forEach var="row" items="${rs.rows}">
	아이디 : ${row.userid}<br/>
	이름 : ${row.name} / 주소 : ${row.address}
	<HR>
</c:forEach>
</body>
</html>