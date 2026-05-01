<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head><title>로그인</title></head>
<body>
    <h2>로그인</h2>
    <form action="loginProcess.jsp" method="post">
        ID: <input type="text" name="userId" required><br>
        PW: <input type="password" name="userPw" required><br>
        <button type="submit">로그인</button>
    </form>
    <br>
    <a href="testRegister.jsp">회원가입 하러가기</a>
</body>
</html>