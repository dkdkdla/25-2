<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<!-- 한국 캐릭터셋 변환은 HTML 폼에서 POST 방식으로 전달된 한글 데이터의 처리를 위해 필요-->
<% request.setCharacterEncoding("UTF-8"); %>
<html>
<head>
<meta charset="UTF-8">
<title>Request Result</title>
</head>
<body>
<div align="center">
<H2>request 테스트 결과 - 1</H2>
<HR>
<table border=1 style="cellspacing:1; cellpadding:5">
<tr>
    <td width="100">이름</td>
    <td width="150"><%=request.getParameter("username")%></td>
</tr>
<tr>
    <td>직업</td>
    <td><%=request.getParameter("job")%></td>
</tr>
<tr>
    <td>관심분야</td>
    <td>
    <%
        // getParameterValues()를 이용 "favorite" 로 설정된 form 의 체크박스 값을 모두 읽어옴.
        // 체크박스의 경우 동일 이름으로 여러 데이터가 선택되기 때문에 선택된 값들을 배열 형태로 가져와야 함.
        // 복수개의 데이터의 문자열 배열을 가지고 오며, 이를 for 문을 이용하여 모든 요소를 순회/출력함
        String favorites[] = request.getParameterValues("favorite");

        /* 배열의 크기만큼 루프를 돌면서 값을 출력함.
        for(int i=0; i<favorites.length; i++) {
            out.println(favorites[i]+"<BR>");
        }
        */

        // java 5.0 스타일
        for(String favorite: favorites) {
            out.println(favorite+"<BR>");
        }
    %>
    </td>
</tr>
</table>
<HR>
<H2>request 테스트 결과 - 2</H2>
<table border=1 style="width:250">
<tr>
    <td>
    1. 클라이언트 IP 주소 : <%= request.getRemoteAddr() %> <BR>
    2. 요청 메서드 : <%= request.getMethod() %> <BR>
    <!-- Cookie는 서버의 요청에 따라 웹 브라우저가 클라이언트에 저장하는 작은 데이터
         비 연결성 프로토콜인 HTTP의 문제점 해결을 위해 고안된 방법
         getCookies(), cookie[].getName(), cookie[].getValue() 등의 메서드로
         쿠키 정보에 접근
         ※ 보안 및 사용성 문제로 인해 쿠키보다는 session 사용을 권장 -->
    <%
    Cookie cookie[] = request.getCookies();
    %>
    3. <%= cookie[0].getName() %> 에 설정된 쿠키값 : <%= cookie[0].getValue() %><BR>
    4. 프로토콜 : <%= request.getProtocol() %>
    </td>
</tr>
</table>
</div>
</body>
</html>
