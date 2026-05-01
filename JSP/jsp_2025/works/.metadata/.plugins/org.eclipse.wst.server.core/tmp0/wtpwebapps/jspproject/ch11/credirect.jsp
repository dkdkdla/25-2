<%@ page language="java" contentType="text/Mhtml; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:redirect 태그 활용</title>
</head>
<body bgcolor="#FFFFFF">
	<h3>&lt;c:redirect&gt; 태그 활용</h3>
	<c:redirect url="/ch11/cchoose.jsp">
		<c:param name="sel">a</c:param>
	</c:redirect>
</body>
</html>