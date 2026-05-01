<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="jspproject.ch11.*"%>
    
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:out 실습</title>
</head>
<body>
<h3>&lt;c:out&gt; 실습</h3>
<table border="1" style="cellpadding:5;cellspacing:0">
	<c:forEach var="mb" items="${members}">
		<tr>
			<td>
				<%=( (Member)pageContext.getAttribute("mb") ).getName() %>
			</td>
			<td>${mb.name}</td>
			<td>
				<c:out value="${mb.email}" escapeXml="false">
					<font color=red>email 없음</font>
				</c:out>
			</td>
		</tr>
	</c:forEach>
</table>
</body>
</html>