<%@ tag language="java" body-content="scriptless" pageEncoding="UTF-8"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<form name="loginform" method="post" action="user_control.jsp">
<c:choose>
	<c:when test="${uid != null}">
		<input type="hidden" name="action" value="logout">
		<input type="submit" value="로그아웃">
	</c:when>
	<c:otherwise>
		<!-- 
		  [수정] 
		  href="#" -> href="javascript:void(0)"로 변경 
		  style="cursor:default;" 를 추가하여 마우스 포인터가 손가락 모양이 아닌 기본 화살표로 보이게 함
		-->
		<li><a href="javascript:void(0)" style="cursor:default;">Login</a></li>
		
		<input type="hidden" name="action" value="login">&nbsp;
		<input type="text" name="uid" size="5">
		<input type="password" name="passwd" size="5">
		<input type="submit" value="로그인">
	</c:otherwise>
</c:choose>
</form>