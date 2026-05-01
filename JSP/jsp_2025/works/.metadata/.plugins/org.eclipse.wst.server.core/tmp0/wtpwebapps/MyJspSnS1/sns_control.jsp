<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="mysns.sns.*,mysns.member.*,java.util.*"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>

<jsp:useBean id="msg" class="mysns.sns.Message" />
<jsp:setProperty name="msg" property="*" />
<jsp:useBean id="reply" class="mysns.sns.Reply" />
<jsp:setProperty name="reply" property="*" />

<jsp:useBean id="msgdao" class="mysns.sns.MessageDAO" />

<%
    //SideBar의 새 친구목록을 위한 조치
    ArrayList<String> newusers = new MemberDao().getNewMembers();
    request.setAttribute("newusers", newusers);
    // 기본 파라미터 정리 --> 컨트롤러 요청 action 코드 값
    String action = request.getParameter("action");
    // 특정 사용자의 경우 uid를 읽어 옴(specific user id)
    String suid = request.getParameter("suid");
    // 댓글이 달린 게시물 위치 정보 -> accordion 상태 유지 목적
    request.setAttribute("curmsg", request.getParameter("curmsg"));

    // sns.jsp 페이지를 호출하기 위한 홈 URL
    // 메인메뉴의 "메시지" 메뉴로 들어온 경우의 전체 목록을 보여주는 url을 할당
    String home = "sns_control.jsp?action=getall";

    // 친구목록을 통해 특정 사용자를 지정한 경우, 데이터를 추출할 때 uid 필요
    if((suid !=null)) {
        home += "&suid="+suid;
    }
    //System.out.println("home="+home);
    //System.out.println("action="+action);
    //System.out.println("suid="+suid);
    //System.out.println("curmsg="+request.getParameter("curmsg"));

    // 새로운 메시지 등록
    if (action.equals("newmsg")) {
        if (msgdao.newMsg(msg))
            response.sendRedirect(home);
        else
            throw new Exception("메시지 등록 오류!!");
    }
    // 댓글 등록
    else if (action.equals("newreply")) {
        if (msgdao.newReply(reply))
            pageContext.forward(home);
        else
            throw new Exception("댓글 등록 오류!!");
    }
    // 메시지 삭제
    else if (action.equals("delmsg")) {
        //if(msgdao.delMsg(msg.getMid()))
        if(msgdao.delMsg(Integer.parseInt(request.getParameter("mid"))))
            response.sendRedirect(home);
        else
            throw new Exception("메시지 삭제 오류!!");
    }
    // 댓글 삭제
    else if (action.equals("delreply")) {
        if(msgdao.delReply(reply.getRid())) {
            pageContext.forward(home);
        }
        else
            throw new Exception("댓글 삭제 오류!!");;
    }
    // 좋아요 추가
    else if(action.equals("favorite")) {
        //msgdao.favorite(msg.getMid());
        msgdao.favorite(Integer.parseInt(request.getParameter("mid")));
        pageContext.forward(home);
    }
    // 전체 게시글 가져오기
    else if (action.equals("getall")) {
        //현재 페이지 구하기
        int iPage = request.getParameter("page") == null ? 1 :
            Integer.parseInt(request.getParameter("page"));
        //System.out.println("iPage="+iPage);

        // 게시글 목록
        ArrayList<MessageSet> datas = msgdao.getAll(iPage,suid);
        request.setAttribute("datas", datas);
        // 특정 회원 only 인 경우 회원 uid 를 request scope 에 저장
        request.setAttribute("suid",suid);
        // 현재 페이지 카운트 정보 저장
        pageContext.forward("sns.jsp?page="+iPage);
    }
%>