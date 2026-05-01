<%-- addrDel.jsp --%>
<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" %>
<%@ page import="jspproject.ch07.*" %>

<%-- application scope에 저장된 AddrManager 객체 가져오기 --%>
<jsp:useBean id="am" class="jspproject.ch07.AddrManager" scope="application"/>

<%
    String usernameToDelete = request.getParameter("username");

    if (usernameToDelete != null) {
        am.delete(usernameToDelete);
    }

    response.sendRedirect("addrList.jsp");
%>