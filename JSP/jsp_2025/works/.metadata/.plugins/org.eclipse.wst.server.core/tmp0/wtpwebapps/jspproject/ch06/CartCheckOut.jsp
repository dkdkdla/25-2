<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="java.util.*"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>주문목록</title>
</head>
<body>
<div align="center">
    <H2>계산</H2>
    <HR>
    주문자 : <%=session.getAttribute("username") %>님
    <HR>
    선택한 상품 목록
    <HR>
    <%
    ArrayList list
        = (ArrayList<String>)session.getAttribute("productlist");
    if(list == null) {
        out.println("선택한 상품이 없습니다.!!!");
    }
    else {
        for(Object productname:list) {
            out.println(productname+"<BR>");
        }
    }
%>
</div>
</body>
</html>
    
