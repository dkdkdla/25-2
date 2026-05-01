<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<%@ taglib tagdir="/WEB-INF/tags" prefix="sns"%>

<!DOCTYPE html>
<html>
<head>
	<meta charset="UTF-8">
	<title>My SNS</title>

	<link rel="stylesheet" href="css/style.css" type="text/css" media="screen" />
	<link rel="stylesheet" 
	      href="http://code.jquery.com/ui/1.10.3/themes/smoothness/jquery-ui.css" />
	
	<script src="http://code.jquery.com/jquery-1.9.1.js"></script>
	<script src="http://code.jquery.com/ui/1.10.3/jquery-ui.js"></script>

	<script type="text/javascript">
		function newuser() {
			window.open("new_user.jsp", "newuser",
				"titlebar=no,location=no,scrollbars=no,resizeable=no,menubar=no,"
				+ "toolbar=no,width=300,height=240");
		}
	</script>
</head>

<body>
	<header>
		<%@include file="include_header.jsp" %>
	</header>

	<nav>
		<%@include file="include_nav.jsp" %>
	</nav>

	<div id="wrapper">
	<section id="main">
	<section id="content">
		
		<div style="text-align:left">
			<h2>게시판 상세보기</h2>
		</div>
		
		[ <a href="bbs_control.jsp?action=list">게시판 목록으로</a> ]
		<br/><br/>

		<table border="1">
			<tr>
				<th width="100px">번호</th>
				<td width="100px">${m_bbs.bid}</td>

				<th width="100px">작성자</th>
				<td width="100px">${m_bbs.name}(${m_bbs.uid})</td>

				<th width="100px">조회수</th>
				<td width="100px">${m_bbs.hits}</td>
			</tr>

			<tr>
				<th>제목</th>
				<td colspan="5">${m_bbs.title}</td>
			</tr>

			<tr>
				<th>내용</th>
				<td colspan="5" style="white-space:pre-line;">
					${m_bbs.contents}
				</td>
			</tr>

			<!-- 첨부파일 (이미지 미리보기 + 다운로드) -->
			<c:if test="${not empty m_bbs.filename}">
				<c:set var="fileUrl" value="${pageContext.request.contextPath}/upload/${m_bbs.filename}" />

				<tr>
					<th>첨부파일</th>
					<td colspan="5">

						<c:choose>
							<c:when test="${m_bbs.filename.endsWith('.png') 
							               or m_bbs.filename.endsWith('.jpg') 
							               or m_bbs.filename.endsWith('.jpeg')
							               or m_bbs.filename.endsWith('.gif')
							               or m_bbs.filename.endsWith('.webp')}">

								<div style="margin-bottom:10px;">
									<img src="${fileUrl}" 
									     alt="첨부 이미지"
									     style="max-width:250px; border:1px solid #ccc; padding:5px; cursor:pointer;"
									     onclick="window.open('${fileUrl}','_blank');"/>
								</div>

								<a href="${fileUrl}" download>${m_bbs.filename} 다운로드</a>
							</c:when>

							<c:otherwise>
								<a href="${fileUrl}" download>${m_bbs.filename}</a>
							</c:otherwise>
						</c:choose>

					</td>
				</tr>
			</c:if>

		</table>

	</section>

	<aside id="sidebar2">
		<%@include file="include_sidebar.jsp" %>
	</aside>

	</section>
	</div>

	<footer>
		<%@include file="include_footer.jsp" %>
	</footer>
</body>
</html>
