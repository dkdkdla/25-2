<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>session 활용</title>
</head>
<body>
<div align="center">
    <H2>session 예제</H2>
    <HR>
    <!-- 초기의 제대로 된 동작이 이루어지지 않으면 14번 줄의 주석을 해제하여
         세션을 초기화한 후 실행해 보시오. 오류가 발생해도 중지했다가 다시 주석을 처리하고
         실행하면 됨 -->
    <%--session.invalidate();--%> 
    <%--session.isNew()--%>
    <%
    // isNew() 메서드를 이용해 최초세션설정을 확인하고 있다.
    if(session.isNew()) {
        out.println("<script> alert('세션이 해제되어 다시 설정합니다.') </script>");
        //session에 Attribute를 설정 -> 키/값 쌍으로 지정
        session.setAttribute("login","홍길동");
    }
	%>
<%-- session의 키를 이용하여 지정된 값을 찾아옴 --%>
# <%= session.getAttribute("login") %> 님 환영 합니다.!!!!<BR>
<%-- 각 클라이언트의 접속에 대한 고유의 id 값을 문자열 형식으로 읽어옴 --%>
1. 세션 ID : <%= session.getId() %> <BR>
<%-- 각 세션의 유지시간초(sec) 단위로 읽어 옴. 기본 값으로 1,800초로 지정 --%>
2. 세션 유지시간 : <%= session.getMaxInactiveInterval() %> <BR>
</div>
</body>
</html>
