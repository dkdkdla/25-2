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
    //getshowurl(bid) 스크립트는 필요없어 삭제함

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
                    <H2>게시판 글 쓰기</H2>
                </div>
                [<a href="bbs_control.jsp?action=list">게시판 목록으로</a>] <br>
                
                <form name="form1" method="post" action="bbs_control.jsp?action=new" enctype="multipart/form-data">
                    <input type="hidden" name="action" value="new">
                    <table border="1">
                        <tr>
                            <th>아이디</th>
                            <td width="500px">
                                <input type="text" name="uid" readonly="readonly"
                                value="${uid }" style="width:500px" maxlength="15">
                            </td>
                        </tr>
                        <tr>
                            <th>제목</th>
                            <td>
                                <input type="text" name="title" style="width:500px"
                                maxlength="30">
                            </td>
                        </tr>
                        <tr>
                            <th>파일첨부</th>
                            <td>
                                <input type="file" name="filename" style="width:500px">
                            </td>
                        </tr>
                        
                        <tr>
                            <th>내용</th>
                            <td height="300px">
                                <textarea name="contents" style="width:500px; height:100px;"
                                maxlength="500"></textarea>
                            </td>
                        </tr>
                        <tr>
                            <td colspan="2" align="center">
                                <input type="submit" value="저장">
                                <input type="reset" value="취소">
                            </td>
                        </tr>
                    </table>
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