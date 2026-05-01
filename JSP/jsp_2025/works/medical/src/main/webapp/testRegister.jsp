<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ page import="medical.member.MemberDAO" %>
<%
    request.setCharacterEncoding("UTF-8"); // 한글 깨짐 방지
    String userId = request.getParameter("userId");
    int result = 0;
    
    if (userId != null) {
        String userPw = request.getParameter("userPw");
        String userName = request.getParameter("userName");
        String phoneNumber = request.getParameter("phoneNumber");
        // HTML name과 일치하게 소문자로 수정
        String gender = request.getParameter("gender"); 
        String birthday = request.getParameter("birthday");
        
        MemberDAO dao = new MemberDAO();
        // DAO 내부에서 Birthday가 빈 값("")인 경우 처리가 되어 있어야 합니다.
        result = dao.registerMember(userId, userPw, userName, phoneNumber, gender, birthday);
    }
%>
<!DOCTYPE html>
<html>
<head>
    <title>DB 연결 테스트</title>
</head>
<body>
    <h2>회원가입 테스트</h2>
    <form method="post">
        ID : <input type="text" name="userId" required><br>
        PW : <input type="password" name="userPw" required><br>
        Name : <input type="text" name="userName" required><br>
        Phone : <input type="tel" name="phoneNumber"><br>
        
        성별 : 
        <input type="radio" name="gender" value="F"> 여성
        <input type="radio" name="gender" value="M"> 남성<br>
        
        Birthday : <input type="date" name="birthday"><br>
        
        <button type="submit">등록</button>
    </form>

    <% if (userId != null) { %>
        <p>결과: <%= (result == 1) ? "성공! DB를 확인하세요." : "실패 (콘솔 로그 확인)" %></p>
    <% } %>
</body>
</html>