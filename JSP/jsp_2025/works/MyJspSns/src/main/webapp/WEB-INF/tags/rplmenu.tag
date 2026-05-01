<%@ tag language="java" body-content="scriptless" pageEncoding="UTF-8"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<%@ attribute name="rplid" %> <%@ attribute name="rpluid" %> <%@ attribute name="curmsg" %> <c:if test="${uid == rpluid}">
	[<a href="sns_control.jsp?action=delreply&rid=${rplid}&curmsg=${curmsg}">삭제</a>]
</c:if>