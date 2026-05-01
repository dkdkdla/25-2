<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>forward 및 sendRedirect에 따른 페이지 컨트롤</title>
</head>
<body>
<div align="center">
    <H2>forward, sendRedirect 테스트</H2>
    <form method=post action=ResponseForwardAction.jsp>
        forward action : <input type=text name=username>
        <input type=submit value="확인">
    </form>
    <form method=post action=ResponseSendRedirect.jsp>
        response.sendRedirect : <input type=text name=username>
        <input type=submit value="확인">
    </form>
</div>
</body>
</html>
