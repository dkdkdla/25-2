<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
    
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:set 활용</title>
</head>
<body bgcolor="#FFFFFF">
	<h3>&lt;c:set&gt; 활용</h3>
	<c:set value="Hello World" var="msg"/>
	msg : ${msg} <BR>
	msg : <%= pageContext.getAttribute("msg") %><BR><BR>
	
	-- before &lt;c:set&gt;<BR>
	Member name : ${member.name} <BR>
	Member email : ${member.email}<BR>
	
	<c:set target="${member}" property="email" value="changed@test.net" />
	<BR><BR>-- after &lt;c:set&gt;<BR>
	Member name : ${member.name} <BR>
	Member email : ${member.email}<BR>
</body>
</html>