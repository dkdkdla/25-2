<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:url 태그 활용</title>
</head>
<body bgcolor="#FFFFFF">
	<h3>&lt;c:url&gt; 태그 활용</h3>
	<c:url value="/ch11/cchoose.jsp" var="target">
		<c:param name="sel">a</c:param>
	</c:url>
	<HR>
	단순출력 : ${target}<BR>
	링크연동 : <a href="${target}">cchoose.jsp-a선택</a>
</body>
</html>