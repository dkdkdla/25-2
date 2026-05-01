<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>실제 출력되는 페이지</title>
</head>
<body>
<div align="center">
    <H2>forward action 및 sendRedirect() 결과</H2>
    <HR>
    지금 보이는 화면은 ResponsePageEnd.jsp 에서 출력한 결과 입니다.
    <HR>
    <%-- forward action을 이용하여 전달받는 경우 첫 페이지의 username 및
         tel의 입력값이 전달되지만,
         response.sendRedirect() 메서드를 이용하는 경우 새로은 request와 response
         객체가 생성되어 첫 페이지의 값 전달 불가능 --%>
    이름 : <%= request.getParameter("username") %> <BR>
    전화번호 : <%= request.getParameter("tel") %>
</div>
</body>
</html>
