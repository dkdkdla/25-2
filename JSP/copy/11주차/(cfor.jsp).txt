<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:forEach / c:forToken 태그 활용</title>
</head>
<body>
<body bgcolor="#FFFFFF">
	<h3>&lt;c:forEach&gt; 태그 활용</h3>
	<c:forEach var="member" items="${members}" begin="0"
		varStatus="mstatus" end="5">
		index: ${mstatus.index} /
		count: ${mstatus.count} <BR>
		name: ${member.name}<BR>
		email: ${member.email}<BR>
		<HR>
	</c:forEach>
	
	<c:forTokens items="홍길동,011-211-0090,서울" delims="," var="sel">
		${sel} <BR>
	</c:forTokens>
</body>
</html>