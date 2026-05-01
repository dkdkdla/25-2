<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>out 내장객체의 활용</title>
</head>
<body>
<div align="center">
    <H2> out 내장객체의 활용 </H2>
    <HR>
    1. 설정된 버퍼크기 : <%= out.getBufferSize() %> <BR>
    2. 남아있는 버퍼크기 : <%= out.getRemaining() %> <BR>
    <% out.flush(); %>
    3. flush 후 남아있는 버퍼크기 : <%= out.getRemaining() %> <BR>
    <% out.clearBuffer(); %>
    4. clear 후 남아있는 버퍼크기 : <%= out.getRemaining() %> <BR>
    <% out.close(); %>
    5. close 후 남아있는 버퍼크기 : <%= out.getRemaining() %> <BR>
</div>
</body>
</html>
