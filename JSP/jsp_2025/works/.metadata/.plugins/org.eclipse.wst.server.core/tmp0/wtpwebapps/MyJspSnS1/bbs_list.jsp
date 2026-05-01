<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<%@ taglib tagdir="/WEB-INF/tags" prefix="sns"%>

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>My SNS</title>

<link rel="stylesheet" href="css/styles.css" type="text/css" media="screen" />
<link rel="stylesheet"
    href="http://code.jquery.com/ui/1.10.3/themes/smoothness/jquery-ui.css" />

<script src="http://code.jquery.com/jquery-1.9.1.js" ></script>
<script src="http://code.jquery.com/ui/1.10.3/jquery-ui.js"></script>

<script type="text/javascript">
    <%-- 상세보기 화면으로 이동하기 위한 URL 구성. JavaScript는 <HEAD> </HEAD> 태그 사이에 위치 --%>
    <%-- 입력으로 bid를 가져와서 bbs_control.jsp페이지로 이동 --%>
    function getshowurl(bid) {
        document.location.href
        = "bbs_control.jsp?action=details&bid="+bid;
    }

    //친구추가를 위한 새로운 윈도우 생성시킴
    //메뉴바 등의 장식이 없는 윈도우 생성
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
                <H2>게시판 목록</H2>
                
                <table style="width:100%" border="1">
                    <tr>
                        <th width="50px">번호</th>
                        <th width="300px">제목</th>
                        <th width="120px">작성자</th>
                        <th width="80px">작성일</th>
                        <th width="50px">조회수</th>
                    </tr>
                    <c:forEach var="bbs" items="${bbslists}">
                        <tr>
                            <td align="center">${bbs.bid}</td>
                            <td align="center">
                            <a href="javascript:getshowurl(${bbs.bid})">
                            ${bbs.title} </a></td>
                            <td align="center">${bbs.name}</td>
                            <td align="center">${bbs.uploaddate}</td>
                            <td align="center">${bbs.hits}</td>
                        </tr>
                    </c:forEach>
                </table>
                
                <jsp:useBean id="bdao" class="mysns.bbs.BbsDao" />
                <%
                    //페이지에 나타낼 페이지 갯수
                    final int PAGEBLOCK = 5;
                    //현재 페이지 읽기
                    int iPage = Integer.parseInt(request.getParameter("page"));
                    //MemberDao에서 총페이지 수를 구해옴 (이미지 오타: BbsDao가 맞음, 변수명 bdao 사용중)
                    int iTotalPages = bdao.iBbsPages();
                    //페이지 블럭의 시작과 끝
                    int iStartPage = (iPage-2 < 1) ? 1 : iPage-2;
                    int iEndPage = (iPage+2 > iTotalPages) ? iTotalPages : iPage+2;
                    //System.out.println("iPage : "+iPage);
                    //System.out.println("iTotalPages : "+iTotalPages);
                    //System.out.println("iStartPage : "+iStartPage);
                    //System.out.println("iEndPags : "+iEndPage);
                %>
                
                <table style="width:700px" border="1">
                <tr><td style="text-align:center;" width="700px">
                <%if (iStartPage > 1) { %>
                    <a href="bbs_control.jsp?action=list&page=1">&lt;&lt;</a>
                    <a href="bbs_control.jsp?action=list&page=<%=iPage-1%>">&lt;</a>
                <% } %>
                <%for(int i=iStartPage; i<=iEndPage; i++) {
                    if(i == iPage) {%>
                        <a href="#"><b><%=i %></b></a>
                    <%} else { %>
                        <a href="bbs_control.jsp?action=list&page=<%=i%>"><%=i %></a>
                    <% } %>
                <% } %>
                <%if (iEndPage < iTotalPages) { %>
                    <a href="bbs_control.jsp?action=list&page=<%=iPage+1%>">&gt;</a>
                    <a href="bbs_control.jsp?action=list&page=<%=iTotalPages%>">&gt;&gt;</a>
                <% } %>
                </td></tr>
                </table>
                
                <form name="form1" method="post" action="bbs_control.jsp">
                    <input type="hidden" name="action" value="write" />
                    <sns:bbswrite></sns:bbswrite>
                </form>
            </section> <aside id="sidebar2">
                <%-- SideBar 영역의 기술내용을 include함 --%>
                <%@include file="include_sidebar.jsp" %>
            </aside> </section> </div>

    <footer>
        <%-- Footer 영역의 기술내용을 include함 --%>
        <%@include file="include_footer.jsp" %>
    </footer>
</body>
</html>