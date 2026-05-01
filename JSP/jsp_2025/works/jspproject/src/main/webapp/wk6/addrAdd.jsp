<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>

<% request.setCharacterEncoding("UTF-8"); %>

<!-- 빈즈 선언 : 개별 주소록 처리를 위함 -->
<!-- HTML 폼에서 전달받은 값을 setProperty를 이용하여 매핑처리 -->
<!-- 매핑된 AddrBean 객체는 AddrManager 클래스의 add()메서드ㅔ 전달 -->
<jsp:useBean id="addr" class="jspproject.wk6.AddrBean" />
<jsp:setProperty name="addr" property="*" />

<!-- 빈즈 선언: AddrManager 클래스의 add()메서드를 활용하기 위함 -->
<!-- 범위(scope)를 application으로 정의, 톰캣 종료시까지 유지 -->
<jsp:useBean id="am" class="jspproject.wk6.AddrManager" scope="application" />
<%
	//매핑된 AddrBean 객체는 AddrManager 클래스의 add()메서드 호출
	am.add(addr);
%>

<html>
<head>
<meta charset="UTF-8">
<title>주소록 등록</title>
</head>
<body>
<div align="center">
	<H2>등록내용</H2>
	<%--getProperty 및 표현식을 이용하여 입력된 내용을 확인 --%>
	이름 : <jsp:getProperty property="username" name="addr"/><P>
	전화번호 :<%=addr.getTel() %><P>
	이메일 : <%=addr.getEmail() %><P>
	성별 : <%=addr.getGender() %>
	<HR>
	<!-- 목록 페이지로 이동 -->
	<a href="addrList.jsp">목록 보기</a>
</div>
</body>
</html>