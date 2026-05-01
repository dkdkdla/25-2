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
//getshowurl(no) 스크립트는 필요없어 삭제함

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
                <div style="text-align:left">
                    <H2>게시판 상세보기</H2>
                </div>

                [<a href="bbs_control.jsp?action=list">게시판 목록으로</a>] <P>
                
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
                        <td colspan="5" height="200px" valign="top">
                            ${m_bbs.contents}
                        </td>
                    </tr>

                    <tr>
                        <th>첨부파일</th>
                        <td colspan="5">
                            <c:if test="${m_bbs.filename != null}">
                                <b>파일명: </b>
                                <a href="files/${m_bbs.filename}" download>${m_bbs.filename}</a>
                                <br>
                                
                                <span style="color:gray; font-size:12px;">[미리보기]</span><br>
                                <img src="files/${m_bbs.filename}" style="max-width: 200px; border:1px solid #ccc;">
                            </c:if>
                        </td>
                    </tr>
                </table>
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