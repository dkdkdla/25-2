<%@ page language="java" contentType="text/html;charset=UTF-8"
    pageEncoding="UTF-8" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!-- 시작페이지의 역할 수행
< % response.sendRedirect("sns.jsp") %> -->
<!-- 차후 링크를 sns 컨트롤러 페이지로 변경하여야 함 
< % response.sendRedirect("sns_control.jsp?action=getall"); %> -->
<% response.sendRedirect("welcome.jsp"); %>