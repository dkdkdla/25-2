<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>application 실습</title>
</head>
<body>
<div align="center">
    <H2>application 테스트</H2>
    <HR>
    1. 서버정보 : <%=application.getServerInfo()%> <BR>
    2. 서블릿 API 버전정보 : <%=application.getMajorVersion() + "."
                          + application.getMinorVersion()%> <BR>
    3. ApplicationApp.jsp 파일의 실제경로 : 
       <%=application.getRealPath("ApplicationApp.jsp")%>
    <BR>
    <HR>
setAttribute 로 username 변수에 "홍길동" 설정
<P>
<%
    //application 내장 객체에 username이란 이름에 홍길동을 저장
    application.setAttribute("username", "홍길동");
    //application을 이용하여 로그 기록
    application.log("username=홍길동");
    //application 내장객체를 이용하여 count 값에 1을 지정 --> 초기화
    //application은 톰캣의 시작/종료와 유효범위가 같음
    application.setAttribute("count", 1);
%>
<a href="ApplicationResult.jsp">확인하기</a>
    