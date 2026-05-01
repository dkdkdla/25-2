<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:remove 태그 활용</title>
</head>
<body bgcolor="#FFFFFF">
	<h3>&lt;c:remove&gt; 활용</h3>
	<c:set value="dinfree" var="msg" />
	--msg before remove : ${msg} <BR>
	<c:remove var="msg" />
	--msg after remove : ${msg}
</body>
</html>