<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Insert title here</title>
</head>
<body>
 <div align="center">
  <H2>Hello World!</H2>
  <HR>
  <%-- 이 부분은(Comment)으로 실행에 영향을 주지 않음 --%>
  <%-- JSP 표현식을 이용 현재 날짜와 시간 출력 : java의 Date 클래스 활용 --%>
  현재 날짜와 시간은 : <%=new java.util.Date() %>
 </div>
</body>
</html>