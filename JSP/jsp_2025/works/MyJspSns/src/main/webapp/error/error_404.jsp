<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" isErrorPage="true"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Insert title here</title>
<jsp:useBean id="now" class="java.util.Date" />
</head>
<body>
	<div align="center">
		<H2>ch14:404-error.jsp[web.xml 지정]</H2>
		<HR>
		<table>
			<tr>
				<td width=100% bgcolor="pink">
					요청하신 파일을 찾을수 없습니다.<BR>
					URL 주소를 다시한번 확인해 주세요!!.
				</td>
			</tr>
			<tr>
				<td>
					${now}<p>
					요청 실패 URI : ${pageContext.errorData.requestURI}<BR>
					상태코드 : ${pageContext.errorData.statusCode}<BR>
				</td>
			</tr>
		</table>
	</div>
</body>
</html>