<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="java.util.*"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<%@ taglib tagdir="/WEB-INF/tags" prefix="sns"%>

<!DOCTYPE html>
<html>
<head>
	<meta charset="UTF-8">
	<title>My SNS</title>

	<link rel="stylesheet" href="css/style.css" type="text/css" media="screen" />
	<link rel="stylesheet" href="http://code.jquery.com/ui/1.10.3/themes/smoothness/jquery-ui.css" />
	
	<script src="http://code.jquery.com/jquery-1.9.1.js"></script>
	<script src="http://code.jquery.com/ui/1.10.3/jquery-ui.js"></script>
	
	<script>
		// 이 페이지는 accordion이 없으므로 관련 스크립트 제거
		
		//친구추가를 위한 새로운 윈도우 생성
		function newuser() {
			window.open("new_user.jsp", "newuser",
				"titlebar=no,location=no,scrollbars=no,resizeable=no,menubar=no,"
				+ "toolbar=no,width=300,height=240");
		}
	</script>
</head>
<body>
	<header>
		<%-- Header 영역의 기술내용을 include함 --%>
		<%@include file="include_header.jsp" %>
	</header>
	<nav>
		<%-- Navigation 영역의 기술내용을 include함 --%>
		<%@include file="include_nav.jsp" %>
	</nav>
	
	<div id="wrapper">
		<section id="main">
			
			<section id="content">
				<h2>MyJspSns에 오신 것을 환영합니다!</h2>
				<hr>
				<p>이곳은 JSP/Servlet 및 MVC 1 패턴으로 제작된 간단한 소셜 네트워크 서비스입니다.</p>
				<p>상단 메뉴를 통해 다양한 기능을 이용해 보세요.</p>
				<br>
				<h3>주요 기능</h3>
				<ul>
					<li><b>메시지:</b> 친구들의 최신 소식을 확인하고 댓글을 남깁니다.</li>
					<li><b>게시판:</b> 자유롭게 글을 쓰고 파일을 공유합니다.</li>
					<li><b>New User:</b> 새 계정을 등록합니다.</li>
				</ul>
				<br>
				<p>
					* 이 프로젝트는 JSP, JSTL, 커스텀 태그, JDBC(커넥션 풀), SQL 뷰, 파일 업로드 등<br>
					  웹 개발의 핵심 요소를 학습하기 위해 제작되었습니다.
				</p>
			</section>
			
			<aside id="sidebar2">
				<jsp:useBean id="mdao_welcome" class="mysns.member.MemberDao" />
				<c:set var="newusers" value="${mdao_welcome.getNewMembers()}" />

				<%-- Sidebar 영역의 기술내용을 include함 --%>
				<%@include file="include_sidebar.jsp" %>
			</aside>
			
		</section>
	</div>
	
	<footer>
		<%-- Footer 영역의 기술내용을 include함 --%>
		<%@include file="include_footer.jsp" %>
	</footer>
</body>
</html>