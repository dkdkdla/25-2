<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="mysns.bbs.*, mysns.member.*,java.util.*,com.oreilly.servlet.*,com.oreilly.servlet.multipart.*"%>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>

<jsp:useBean id="bbs" class="mysns.bbs.Bbs" />
<jsp:setProperty name="bbs" property="*" />

<jsp:useBean id="bbsdao" class="mysns.bbs.BbsDao" />

<%
    // 기본 파라미터 정리
    // 컨트롤러 요청 action 코드 값
    String action = request.getParameter("action");
    //새로운 친구목록을 전달 --> <sidebar> 태그 내부의 친구목록에 사용
    ArrayList<String> newusers = new MemberDao().getNewMembers();
    // 신규 회원 목록
    request.setAttribute("newusers", newusers);
    // 작업 종료 후 이동할 홈 URL
    String home = "bbs_control.jsp?action=list";

    // 게시판 목록
    if (action.equals("list")) {
        //페이지 번호가 지정되었는 지 확인
        int iPage = (request.getParameter("page") == null)?
                1 : Integer.parseInt(request.getParameter("page"));
        //System.out.println("iPage : "+iPage);

        //메서드 호출결과를 ArrayList<Bbs> 형식으로 받은 후, request의 attribute로 등록
        ArrayList<Bbs> bbslists = bbsdao.getBbsList(iPage);
        request.setAttribute("bbslists", bbslists);
        //bbs_list.jsp를 화면에 띄움
        pageContext.forward("bbs_list.jsp?page="+iPage);
    }
    // 게시글 입력 페이지로 이동
    else if (action.equals("write")) {
        pageContext.forward("bbs_write.jsp");
    }
    // 게시글 입력
    else if (action.equals("new")) {
        //System.out.println("bbs.author="+ bbs.getAuthor());
        //System.out.println("bbs.title="+ bbs.getTitle());
        //System.out.println("bbs.contents="+ bbs.getContents());
        
        String savePath = application.getRealPath("files");
        int sizeLimit = 10 * 1024 * 1024;
        MultipartRequest multi = new MultipartRequest(request, savePath, sizeLimit, "UTF-8", new DefaultFileRenamePolicy());

        bbs.setUid(multi.getParameter("uid"));
        bbs.setTitle(multi.getParameter("title"));
        bbs.setContents(multi.getParameter("contents"));
        bbs.setFilename(multi.getFilesystemName("filename"));

        if (bbsdao.newArticle(bbs))
            pageContext.forward(home);
        else
            throw new Exception("게시글 등록 오류!!");
    }
    // 게시글 상세보기
    else if (action.equals("details")) {
        //bid 값을 이용하여 해당 게시글의 상세정보를 Bbs에 불러옴
        Bbs m_bbs = bbsdao.getDetails(
                Integer.parseInt(request.getParameter("bid")));
        //System.out.println("bid="
        //+Integer.parseInt(request.getParameter("bid")));
        //데이터베이스로부터 읽은 정보를 수정 폼에 전달
        request.setAttribute("m_bbs", m_bbs);
        pageContext.forward("bbs_show.jsp");
    }
    // 게시글 수정
    // 게시글 삭제
%>