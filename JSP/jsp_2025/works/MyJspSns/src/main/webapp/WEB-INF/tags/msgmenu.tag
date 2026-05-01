<%@ tag language="java" body-content="scriptless" pageEncoding="UTF-8"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<%@ attribute name="msgid" %> <%@ attribute name="msguid" %> <%@ attribute name="curmsg" %> <c:if test="${uid == msguid}">
	[<a href="sns_control.jsp?action=delmsg&mid=${msgid}&curmsg=${curmsg}">삭제</a>]
</c:if>

[<a href="sns_control.jsp?action=favorite&mid=${msgid}&curmsg=${curmsg}">좋아요</a>]