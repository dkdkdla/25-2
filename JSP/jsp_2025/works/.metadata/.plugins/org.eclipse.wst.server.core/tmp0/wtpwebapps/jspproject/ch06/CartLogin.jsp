<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>로그인 페이지</title>
</head>
<body>
<%
    //로그인 하기 이전에 설정되었을 수 있는 모든 세션을 종료
    session.invalidate();
%>
<div align="center">
    <H2>로그인</H2>
    <%--로그인에 성공하고나면 상품선택 페이지로 이동. 이 때 사용자 이름을 전달함 --%>
    <form name="form1" method="POST" action="CartSelectProduct.jsp">
        <input type="text" name="username"/>
        <input type="submit" value="로그인"/>
    </form>
</div>
</body>
</html>
