<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="java.util.*"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>장바구니에 상품추가</title>
</head>
<body>
<%
    request.setCharacterEncoding("UTF-8");
    String productname = request.getParameter("product");
    ArrayList<String> list;
    if(session.getAttribute("productlist")==null)
    {
        list = new ArrayList<String>();
        session.setAttribute("productlist",list);
    }
    else
    {
        list = (ArrayList<String>)session.getAttribute("productlist");
    }
    //= (ArrayList<String>)session.getAttribute("productlist");
    //if(list == null) {
    //}
    //
    list.add(productname);
%>
<script>
    alert("<%=productname %> 이(가)추가 되었습니다.!!");
    //상품선택 페이지로 이동
    history.go(-1);
</script>
</body>
</html>
