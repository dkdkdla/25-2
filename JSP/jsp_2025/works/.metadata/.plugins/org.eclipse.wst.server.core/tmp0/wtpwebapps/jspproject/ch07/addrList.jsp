<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="jspproject.ch07.*, java.util.List" %>

<!-- import 문장은 jsppoject.ch07 내부에 정의된 클래스를 포함함을 지정 -->

<!DOCTYPE html>

<!-- 빈즈 선언 : 저장된 게시글을 가져오기 위함 -->
<!-- 범위(scope)를 application으로 정의, 톰캣 종료시까지 유지 -->
<jsp:useBean id="am" class="jspproject.ch07.AddrManager" scope="application"/>

<html>
<head>
<meta charset="UTF-8">
<title>주소록 관리</title>
</head>
<body>
<div align=center>
    <H2>주소록</H2>
    <HR>
    <p><a href="addrForm.html">주소추가</a></p>

    <form method="post" action="addrList.jsp" style="margin-bottom: 10px;">
        검색 : <input type="text" name="search_name">
        <input type="submit" value="검색">
    </form>

    <table border="1" style="width:500px; text-align:center">
        <tr>
            <th>이름</th><th>전화번호</th><th>이메일</th><th>성별</th><th>메뉴</th>
        </tr>
        <%
            String searchName = request.getParameter("search_name");

            List<AddrBean> listToShow;

            if (searchName != null && !searchName.trim().isEmpty()) {
                // 검색어가 있으면 search() 메서드 호출
                listToShow = am.search(searchName);
            } else {
                // 검색어가 없으면 전체 목록 가져오기
                listToShow = am.getAddrList();
            }

            for (AddrBean ab : listToShow) {
        %>
        <tr>
            <%-- 표현식을 이용하여 각 속성값을 출력 --%>
            <td><%=ab.getUsername() %></td>
            <td><%=ab.getTel() %></td>
            <td><%=ab.getEmail() %></td>
            <td><%=ab.getGender() %></td>

            <td>
			    [수정]
   				 <a href="addrDel.jsp?username=<%= ab.getUsername() %>" onclick="return confirm('정말로 삭제하시겠습니까?');">
    			    [삭제]
   				 </a>
			</td>
        </tr>
        <%
            }
        %>
    </table>
</div>
</body>
</html>