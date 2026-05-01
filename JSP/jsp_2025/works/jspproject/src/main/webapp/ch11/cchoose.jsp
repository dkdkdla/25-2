<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:choose/c:when/c:otherwise 태그 활용</title>
</head>
<body bgcolor="#FFFFFF">
	<h3>&lt;c:choose&gt; 태그 활용</h3>
	<form>
		<select name="sel">
			<option>-</option>
			<option ${param.sel=='a'? 'selected':''}>a</option>
			<option ${param.sel=='b'? 'selected':''}>b</option>
			<option ${param.sel=='c'? 'selected':''}>c</option>
			<option ${param.sel=='d'? 'selected':''}>d</option>
		</select>
		<input type=submit value="선택">
	</form>
	<HR>
	<c:choose>
		<c:when test="${param.sel == 'a'}" > a 를 선택 </c:when>
		<c:when test="${param.sel == 'b'}" > b 를 선택 </c:when>
		<c:when test="${param.sel == 'c'}" > c 를 선택 </c:when>
		<c:otherwise> a,b,c 이외의 것을 선택 </c:otherwise>
	</c:choose>
</body>
</html>