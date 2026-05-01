<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<%@ taglib tagdir="/WEB-INF/tags" prefix="sns"%>

<div class="menu">
	<ul>
		<li><a href="welcome.jsp">Home</a></li>
		<li><a href="javascript:newuser()">New User</a></li>
		<li><a href="sns_control.jsp?action=getall">메시지</a></li>
		<li><a href="bbs_control.jsp?action=list">게시판</a></li>
		<li><sns:login /></li>
	</ul>
</div>