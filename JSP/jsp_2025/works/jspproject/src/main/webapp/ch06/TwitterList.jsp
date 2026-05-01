<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="java.util.*"%>
<!DOCTYPE html>
<%
    // 한글 캐릭터셋 변환
    request.setCharacterEncoding("UTF-8");
    // HTML 폼에서 username으로 전달된 값을 가지고 옴
    String username = request.getParameter("username");

    // username이 null 이 아닌 경우 세션에 값 저장
    // 다른 페이지에서도 이용할 수 있음
    if(username != null) {
        session.setAttribute("user",username);
    }
%>
<html>
<head>
<meta charset="UTF-8">
<title>트위트 목록</title>
</head>
<body>
<div align="center">
<H3>My Simple Twitter!!</H3>
<HR>
<%-- 트위트 입력을 위한 곳 --%>
<form action="Tweet.jsp" method="POST">
    <!-- 세션에 저장된 이름 출력 -->
    <%=session.getAttribute("user") %>
    <input type="text" name="msg">
    <input type="submit" value="Tweet">
</form>
<HR>
<%-- 트위트 목록을 구현하는 곳 --%>
<div align="left">
    <UL> <%-- 순서 없는 목록 구현 --%>
<%
    // application 내장객체를 통해 msgs 이름으로 저장된 ArrayList를 가지고 옴
    ArrayList<String> msgs 
        = (ArrayList<String>)application.getAttribute("msgs");
    //msgs가 null 이 아닌 경우에만 목록 출력
    if(msgs != null) {
        for(String msg : msgs) {
            //순서 없는 목록의 항목 구현
            out.println("<LI>"+msg+"</LI>");
        }
    }
%>
    </UL>
</div>
</div>
</body>
</html>

