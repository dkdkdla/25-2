<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="mysns.member.*, java.util.*"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>

<jsp:useBean id="mdo" class="mysns.member.Member" />
<jsp:setProperty name="mdo" property="*" />

<jsp:useBean id="mdao" class="mysns.member.MemberDao" />

<%
    // 컨트롤러 요청 action 코드값 추출
    // action(newuser, login, logiout) 값에 따라 해야하는 작업에 달라짐
    String action = request.getParameter("action");
    //System.out.println("action : " + action);

    // 신규 회원등록
    if(action.equals("newuser")) {
        if(mdao.addMember(mdo))
            out.println("<script>alert('정상적으로 등록 되었습니다. 로그인 하세요!!');"
            + "opener.window.location.reload();window.close();</script>");
        else
            out.println("<script>alert('같은 아이디가 존재 합니다!!');"
            + "history.go(-1);</script>");
    }
    // 로그인
    else if(action.equals("login")) {
        if(mdao.login(mdo.getUid(),mdo.getPasswd())) {
            // 로그인 성공시 세션에 "uid" 저장
            session.setAttribute("uid",mdo.getUid());
            // 추후 링크 변경 예정
            //response.sendRedirect("default.jsp");
            //로그인에 성공하면 로그인을 호출한 페이지로 이동
            response.sendRedirect(request.getHeader("referer"));
        }
        else {
            out.println("<script>alert('아이디나 비밀번호가 틀렸습니다.!!');"
            + "history.go(-1);</script>");
        }
    }
    // 로그아웃
    else if(action.equals("logout")) {
        // 세션에 저장된 값 초기화
        session.removeAttribute("uid");
        // 추후 링크 변경 예정
        response.sendRedirect("default.jsp");
    }
%>