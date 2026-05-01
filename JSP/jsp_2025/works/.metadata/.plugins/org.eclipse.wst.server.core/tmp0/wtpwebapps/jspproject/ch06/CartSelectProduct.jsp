<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>상품 선택</title>
</head>
<body>
<%
    //한글 인코딩방식을 지정
    request.setCharacterEncoding("UTF-8"); // euc-kr
    //Parameter로 전달되어온 사용자 이름을, Session의 속성에 저장
    session.setAttribute("username",request.getParameter("username"));
%>
<div align="center">
    <H2>상품선택</H2>
    <HR>
    <%--Session의 속성에 저장된 사용자 이름을 읽어와서 출력함 --%>
    <%=session.getAttribute("username") %>님 환영합니다!!!!
    <HR>
    <%--상품을 추가하면, CartAdd.jsp 페이지로 이동 --%>
    <form name="form1" method="POST" action="CartAdd.jsp">
        <SELECT name="product">
            <option>사과</option>
            <option>귤</option>
            <option>파인애플</option>
            <option>자몽</option>
            <option>레몬</option>
        </SELECT>
        <input type="submit" value="추가"/>
    </form>
    <%--모든 상품의 선택이 끝나면 주문 페이지로 이동 --%>
    <a href="CartCheckOut.jsp">계산</a>
</div>
</body>
</html>
