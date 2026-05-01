<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ page import="medical.member.MemberDAO" %>
<%
    request.setCharacterEncoding("UTF-8");
    String userId = request.getParameter("userId");
    String userPw = request.getParameter("userPw");

    MemberDAO dao = new MemberDAO();
    int result = dao.loginMember(userId, userPw);

    if (result == 1) {
        // 로그인 성공 시 세션에 아이디 저장
        session.setAttribute("sessionID", userId);
        response.sendRedirect("main.jsp"); // 메인 페이지로 이동
    } else {
        // 로그인 실패 시 알림창 띄우고 이전 페이지로
%>
        <script>
            alert("아이디 또는 비밀번호가 틀립니다.");
            history.back();
        </script>
<%
    }
%>