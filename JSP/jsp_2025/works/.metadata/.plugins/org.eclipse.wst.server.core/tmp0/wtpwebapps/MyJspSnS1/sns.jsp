<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="java.util.*"%>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<%@ taglib tagdir="/WEB-INF/tags" prefix="sns"%>

<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>My SNS</title>

    <link rel="stylesheet" href="css/styles.css" type="text/css" media="screen" />
    <link rel="stylesheet" href="http://code.jquery.com/ui/1.10.3/themes/smoothness/jquery-ui.css" />
    
    <script src="http://code.jquery.com/jquery-1.9.1.js"></script>
    <script src="http://code.jquery.com/ui/1.10.3/jquery-ui.js"></script>
    
    <script>
        // accordion 컴포넌트의 이벤트 동작을 위한 jQuery 구문
        // accordion을 id로 하는 부분에서 accordion 이벤트 함수 요청이 발생할 경우 스타일을 변경시켜 롤링효과
        $(function() {
            $("#accordion").accordion({
                heightStyle: "content",
                active: parseInt("${curmsg == null ? 0:curmsg}")
            });
        });
        
        //친구추가를 위한 새로운 윈도우 생성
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
                <b><내소식 업데이트></b>
                <form class="m_form" method="post" action="sns_control.jsp" >
                    <input type="hidden" name="uid" value="${uid}">
                    <input type="hidden" name="action" value="newmsg">
                    <sns:msgwrite type="message" />
                </form>
                <br>
                <br>
                <h3>친구들의 최신 소식</h3>
                <div id="accordion">
                    <c:forEach var="msgs" items="${datas}" varStatus="mcnt">
                        <c:set var="m" value="${msgs.message}"/>
                        <h3>[${m.uid}]${m.uploaddate} : [좋아요 ${m.favoritecnt} | 댓글수 ${m.replycnt}]</h3>
                        <div>
                            <p>${m.msg}</p>
                            <sns:msgmenu msgid="${m.mid}" msguid="${m.uid}" curmsg="${mcnt.index}"/>
                            
                            <ul class="reply">
                                <c:forEach var="r" items="${msgs.rlist}">
                                    <li>${r.uid } : ${r.reply} - ${r.uploaddate}
                                        <sns:rplmenu rplid="${r.rid}" rpluid="${r.uid}" curmsg="${mcnt.index}" />
                                    </li>
                                </c:forEach>
                            </ul>

                            <form class="r_form" method="post" action="sns_control.jsp">
                                <input type="hidden" name="action" value="newreply">
                                <input type="hidden" name="mid" value="${m.mid}">
                                <input type="hidden" name="uid" value="${uid}">
                                <input type="hidden" name="curmsg" value="${mcnt.index}">
                                <sns:msgwrite type="reply"/>
                            </form>
                        </div>
                    </c:forEach>
                    
                    </div> <jsp:useBean id="msgdao" class="mysns.sns.MessageDAO" />
                <%
                    //페이지에 나타낼 페이지 갯수
                    final int PAGEBLOCK = 5;
                    //MemberDao에서 총페이지 수를 구해옴. 특정사용자가 지정되면 해당 사용자의 메시지 페이지수
                    int iTotalPages = msgdao.iMsgPages(request.getAttribute("suid"));
                    //System.out.println("iTotalPages : "+iTotalPages);
                    //System.out.println("PageBlock : "+PAGEBLOCK);
                    //현재 페이지 읽기
                    int iPage = 1;
                    if(request.getParameter("page") != null)
                        iPage = Integer.parseInt(request.getParameter("page"));
                    //System.out.println("iPage : "+iPage);
                    //페이지 블럭의 시작과 끝
                    int iStartPage = (iPage-2 < 1) ? 1 : iPage-2;
                    int iEndPage = (iPage+2 > iTotalPages) ? iTotalPages : iPage+2;
                    //System.out.println("iPage : "+iPage);
                    //System.out.println("iStartPage : "+iStartPage);
                    //System.out.println("iEndPags : "+iEndPage);

                    //페이지를 제외한 기본 url
                    String url = "sns_control.jsp?action=getall&";
                    //특정 사용자가 지정된 경우 suid 추가
                    if(request.getAttribute("suid") != null){
                        url += "suid=" + request.getAttribute("suid").toString();
                    }
                %>

                <table style="width:700px" border="1">
                    <tr><td style="text-align:center;" width="700px">
                        <%if(iStartPage > 1) {%>
                            <a href="<%=url%>&page=1">&lt;&lt;</a>
                            <a href="<%=url%>&page=<%=iPage-1 %>">&lt;</a>
                        <%} %>
                        <%for(int i = iStartPage; i <= iEndPage; i++ ) { %>
                            <%if(i == iPage) {%>
                                <a href="<%=url%>&page=<%=i %>"><b><%=i %></b></a>
                            <%} else { %>
                                <a href="<%=url%>&page=<%=i %>"><%=i %></a>
                            <% } %>
                        <% } %>
                        <%if(iEndPage < iTotalPages) {%>
                            <a href="<%=url%>&page=<%=iPage+1 %>">&gt;</a>
                            <a href="<%=url%>&page=<%=iTotalPages %>">&gt;&gt;</a>
                        <%} %>
                    </td></tr>
                </table>
                
            </section> <aside id="sidebar2">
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