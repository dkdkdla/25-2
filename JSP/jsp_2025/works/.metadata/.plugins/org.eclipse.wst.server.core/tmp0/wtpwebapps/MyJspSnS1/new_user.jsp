<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>New User</title>
</head>
<body>
<H2>회원가입</H2>
<HR>
<form method="post" action="user_control.jsp?action=newuser">
<table>
<tr><td>이름</td><td><input type="text" name="name" size="20" required></td></tr>
    <tr><td>아이디</td><td><input type="text" name="uid" size="20" required></td></tr>
    <tr><td>비밀번호</td><td><input type="password" name="passwd" size="20" required></td></tr>
    <tr><td>전화번호</td><td><input type="text" name="tel" size="20" maxlength="13" placeholder="010-xxxx-xxxx"></td></tr>
	<tr><td>이메일</td><td><input type="text" name="email" size="20" required></td></tr>
    <tr><td colspan="2" align="center"> <input type="submit" value="회원등록"></td></tr>
</table>
</form>
</body>
</html>