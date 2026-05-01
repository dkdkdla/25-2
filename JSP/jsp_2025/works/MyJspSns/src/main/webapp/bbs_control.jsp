<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8" import="mysns.bbs.*, mysns.member.*,java.util.*"%>

<%-- [추가] 파일 업로드를 위한 cos.jar 라이브러리 임포트 --%>
<%@ page import="com.oreilly.servlet.MultipartRequest" %>
<%@ page import="com.oreilly.servlet.multipart.DefaultFileRenamePolicy" %>

<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>

<%-- 
  'bbs' 빈은 multipart 요청에서는 <jsp:setProperty>로 자동 채워지지 않지만,
  먼저 생성해두고 scriptlet 안에서 수동으로 값을 채웁니다.
--%>
<jsp:useBean id="bbs" class="mysns.bbs.Bbs" />

<jsp:useBean id="bbsdao" class="mysns.bbs.BbsDao" />

<%
	// 기본 파라미터 정리
	String action = request.getParameter("action");
	ArrayList<String> newusers = new MemberDao().getNewMembers();
	request.setAttribute("newusers", newusers);
	String home = "bbs_control.jsp?action=list";
	
	// 'action'이 null이 아닌 일반 요청(list, write, details) 처리
	if (action != null) {
		// 게시판 목록
		if (action.equals("list")) {
			//페이지 번호가 지정되었는 지 확인
			int iPage = (request.getParameter("page") == null)?
					1 : Integer.parseInt(request.getParameter("page"));
			//System.out.println("iPage : "+iPage);
			
			//메서드호출결과를 ArrayList<Bbs> 형식으로 받은 후, request의 attribute로 등록
			ArrayList<Bbs> bbslists = bbsdao.getBbsList(iPage);
			request.setAttribute("bbslists", bbslists);
			//bbs_list.jsp 화면에 띄움
			pageContext.forward("bbs_list.jsp?page="+iPage);
		}
		// 게시글 입력 페이지로 이동
		else if (action.equals("write")) {
			pageContext.forward("bbs_write.jsp");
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
	}
	else {
        String savePath = application.getRealPath("/upload");
        
        int maxSize = 10 * 1024 * 1024;
        String encoding = "UTF-8";

        try {
            MultipartRequest multi = new MultipartRequest(
                request,
                savePath,
                maxSize,
                encoding,
                new DefaultFileRenamePolicy()
            );

			String multiAction = multi.getParameter("action"); // "new"
			
			if (multiAction != null && multiAction.equals("new")) {
				bbs.setUid(multi.getParameter("uid"));
				bbs.setTitle(multi.getParameter("title"));
				bbs.setContents(multi.getParameter("contents"));
				bbs.setFilename(multi.getFilesystemName("fileName")); // 저장된 파일명
				
				if (bbsdao.newArticle(bbs))
					pageContext.forward(home);
				else
					throw new Exception("게시글 등록 오류!!");
			}
        } catch (Exception e) {
            e.printStackTrace();
            throw new Exception("파일 업로드 또는 게시글 등록 중 오류가 발생했습니다: " + e.getMessage());
        }
	}
	// 게시글 수정
	// 게시글 삭제
%>