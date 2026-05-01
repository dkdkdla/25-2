<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>application 실습 결과</title>
</head>
<body>
<div align="center">
    <H2>application 예제</H2>
    <HR>
    username 에 설정된 값은 : <%= application.getAttribute("username") %> <P>
<%
    Integer count = (Integer)application.getAttribute("count");
    //intValue()는 Integer 객체에서 int 형 값을 뽑아 내는 메서드
    //parseInt()는 String 객체에서 int 형 값을 뽑아 내는 메서드
    int cnt = count.intValue()+1;
    application.setAttribute("count",cnt);
%>
    count : <%= cnt %>
</div>
</body>
</html>
