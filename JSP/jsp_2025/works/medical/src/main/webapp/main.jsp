<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%
    // 세션에서 로그인 정보 가져오기
    String sessionId = (String) session.getAttribute("sessionID");

    // 로그인하지 않은 사용자가 접속했을 경우 처리
    if (sessionId == null) {
        response.sendRedirect("login.jsp");
        return; // 아래 HTML 코드가 실행되지 않도록 종료
    }
%>
<!DOCTYPE html>
<html>
<head>
    <title>메인 페이지</title>
</head>
<body>
    <h2>의료 관리 시스템 메인</h2>
    <p><strong><%= sessionId %></strong>님, 환영합니다!</p>
    
    <hr>
    <ul>
        <li><a href="memberList.jsp">회원 목록 보기 (관리자용)</a></li>
        <li><a href="logout.jsp">로그아웃</a></li>
    </ul>
</body>
</html>