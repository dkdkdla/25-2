<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%
    // 현재 세션을 무효화(삭제)함
    session.invalidate();
    
    // 로그아웃 후 로그인 페이지로 이동
    response.sendRedirect("login.jsp");
%>