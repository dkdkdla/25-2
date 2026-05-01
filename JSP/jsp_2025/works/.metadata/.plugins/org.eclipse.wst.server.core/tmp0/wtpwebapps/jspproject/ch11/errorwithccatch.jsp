<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>c:catch 태그 활용</title>
</head>
<body bgcolor="#FFFFF">
    <h3>&lt;c:catch&gt;</h3>
    <c:catch var="errMsg">
        <% int k = 9/0; %>
    </c:catch>
    error message : ${errMsg}
</body>
</html>