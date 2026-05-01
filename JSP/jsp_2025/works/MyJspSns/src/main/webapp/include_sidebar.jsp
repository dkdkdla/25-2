<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>

<h2>새로운 친구들!!</h2>

<!-- UI 테스트를 위한 용도로 만든 샘플이며,
차후 JSTL과 표현언어로 데이터베이스에서 읽어온 자료를 표현하도록 수정해야 함 
<ul>
	<li><a href="#">user1</a></li>
	<li><a href="#">user2</a></li>
</ul> -->

<!-- DAO 클래스를 이용하여 새로운 사용자 표시 - 추후 재수정 예정
<jsp:useBean id="mdao" class="mysns.member.MemberDao" />
< % for(String newMember : mdao.getNewMembers()) {%>
	<ul>
		<li>< %=newMember%></li>
	</ul>
< %}%>-->

<!-- 데이터베이스로부터 읽어온 새로운 회원 7명의 목록을 표시 -->
<!-- nusers는 MemberDao의 결과를 받아 snscontrol.jsp에서 지정 -->
<c:forEach items="${newusers}" var="n">
	<ul>
		<li><a href="sns_control.jsp?action=getall&suid=${n}">${n}</a></li>
	</ul>
</c:forEach>
<br> <br>
<h3>We're Social Too!!</h3>
<a href="https://www.facebook.com" target="_blank">
    <img src="images/facebook.png">
</a>
<a href="https://www.x.com" target="_blank">
    <img src="images/x.png">
</a>
<a href="https://www.youtube.com" target="_blank">
    <img src="images/youtube.png">
</a>
<br> <br>
<br> <br>

<h3>Links</h3>
<ul>
	<li><a href="https://www.hanbit.co.kr" target="_blank">한빛미디어</a></li>
	
	<li><a href="https://www.doowon.ac.kr" target="_blank">두원공과대학교</a></li>
</ul>