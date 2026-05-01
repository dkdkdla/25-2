<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:import 태그 활용</title>
</head>
<body bgcolor="#FFFFFF">
	<h3>&lt;c:import&gt; 태그 활용</h3>
	다음은 import 를 이용해 포함한 것입니다.<HR>
	escapeXml=false 속성은 HTML 태그를 해석하여 보여 줌
	<c:import url="cset.jsp" var="myurl1" />
	<c:out value="${myurl1}" escapeXml="false"/>
	<HR>
	<c:import url="https://www.naver.com" var="myurl2" />
	<c:out value="${myurl2}" escapeXml="false"/>
</body>
</html>