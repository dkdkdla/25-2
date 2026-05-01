/**
 * 파일명 : MessageDAO.java
 * 작성일 : 2025. 11. 15.
 * 설명 :
 */
package mysns.sns;

import java.sql.*;
import java.util.*;

import mysns.util.DbMan;

/**
 * @author user
 *
 */
public class MessageDAO {
	Connection conn;
	PreparedStatement pstmt;
	Statement stmt;
	ResultSet rs;
	final int PAGESIZE = 5; //한 화면에 표시할 글의 수
	//메시지 목록의 수를 조회하여 총 페이지 수를 계산하여 반환함 --> 페이징 기능
		//특정 사용자가 지정될 경우 검색 조건 추가
		//메시지 목록 갯수를 조회하고, 이를 PAGESIZE로 나누어 총 페이지 수를 계산
		public int iMsgPages(Object suid)
		{
			//커넥션풀을 이용한 데이터베이스 연결 객체
			conn = DbMan.getConnection();
			String sql; //쿼리문을 저장할 String 변수
			int iTotCnt=0; //게시글의 갯수
			int iTotPage=0; //페이지 갯수
			
			try {
				//게시물 갯수를 추출함
				sql = "select count(*) as iTotCnt from message ";
				if(suid != null) {
					sql += "where uid='" + suid.toString() + "'";
				}
				pstmt = conn.prepareStatement(sql);
				//System.out.println(sql);
				
				//쿼리문 실행하여 ResultSet 가저옴
				ResultSet rs = pstmt.executeQuery();
				rs.next();
				iTotCnt = rs.getInt("iTotCnt");
			} catch (SQLException e) {
				e.printStackTrace();
				System.out.println(e.getErrorCode());
			}
			finally {
				try {
					pstmt.close();
					conn.close();
				} catch (SQLException e) {
					e.printStackTrace();
					System.out.println(e.getErrorCode());
				}
			}
			//나머지가 0이면 몫이 페이지 수이고, 그렇지 않으면 (몫+1)이 페이지수
			if(iTotCnt%PAGESIZE == 0) iTotPage = (iTotCnt%PAGESIZE == 0) ? 1 : iTotCnt/PAGESIZE;
			else iTotPage = (iTotCnt/PAGESIZE) + 1;
			
			return iTotPage;
		}
		
		//메시지와 댓글의 목록을 ArrayList 형식으로 가저옴
		//파라미터 int iPage --> 메시지 목록에 표시할 현재 페이지
		//파라미터 String suid --> 특정 사용자(specific user id), 친구목록을 누를 경우
		public ArrayList<MessageSet> getAll(int iPage, String suid) {
			//최종 조회 결과를 저장할 ArrayList, 결과는 MessageSet DO 클래스
			//MessageSet--> Message + Reply List
			
			ArrayList<MessageSet> datas = new ArrayList<MessageSet>();
			//데이터베이스 연결 객체
			conn = DbMan.getConnection();
			String sql; //쿼리문을 저장할 String 변수
			//System.out.println("cnt="+cnt);
			//System.out.println("suid=["+suid+"]");
			
			// 메시지 목록에 대한 결과를 조회
			try {
				//조회할 레코드 수는 PAGESIZE, 제외하여야 하는 레코드 수는 (iPage-1)*PAGESIZE
				int iSkip = (iPage-1)*PAGESIZE;
				
				// [수정] "from message" -> "from viewmessage"
				sql = "select TOP " + PAGESIZE + " * from viewmessage"
					+ " where mid not in (select TOP " + iSkip
					+ " mid from viewmessage order by mid desc)";
					
				//특정사용자가 지정된 경우에는 검색 조건 추가
				//메인메뉴로 접근 --> 특정 사용자 지정 없음
				//sidebar로 접근 --> 특정 사용자 지정
				if(suid != null)
				{
					sql += " and uid='" + suid + "'";
				}
				//검색조건 추가
				sql += " order by mid desc";
				//System.out.println("sql : " + sql);
				
				//PreparedStatement 작성
				pstmt = conn.prepareStatement(sql);
				//pstmt.setInt(1, PAGESIZE);
				//pstmt.setInt(2, iSkip);
				
				//쿼리문 실행하여 ResultSet 가저옴
				ResultSet mrs = pstmt.executeQuery();
				
				//메시지번호 mid는 댓글 갯수 및 댓글 목록을 조회할 때 필요함
				int mid;
				//메시지 갯수만큼 반복 실행
				while(mrs.next()) {
					MessageSet ms = new MessageSet();
					
					//하나의 메시지 정보 저장
					Message m = new Message();
					//메시지 정보를 Message 클래스 m에 설정
					m.setMid(mid=mrs.getInt("mid"));
					m.setMsg(mrs.getString("msg"));
					m.setUploaddate(mrs.getString("uploaddate"));
					m.setFavoritecnt(mrs.getInt("favoritecnt"));
					m.setUid(mrs.getString("uid"));
					m.setName(mrs.getString("name")); // [추가] name 설정
					
					//DO 클래스인 Message에 추가된 필드인 댓글 갯수 구하기
					String csql = "select count(rid) as rcnt from reply "
						+ "where mid=?";
					pstmt = conn.prepareStatement(csql);
					pstmt.setInt(1, mid);
					ResultSet crs = pstmt.executeQuery();
					int rcnt=0;
					if(crs.next()) {
						rcnt = crs.getInt("rcnt");
					}
					crs.close();
					//System.out.println("r count = "+rcnt);
					m.setReplycnt(rcnt);
					
					//해당 메시지에 달린 댓글 목록 조회
					ArrayList<Reply> rlist = new ArrayList<Reply>();
					
					// [수정] "from reply" -> "from viewreplys"
					String rsql = "select * from viewreplys where mid=? "
						+ "order by rid desc";
						
					pstmt = conn.prepareStatement(rsql);
					pstmt.setInt(1, mid);
					ResultSet rrs = pstmt.executeQuery();
					
					//댓글의 갯수만큼 반복 실행
					while(rrs.next()) {
						Reply r = new Reply();
						r.setRid(rrs.getInt("rid"));
						r.setUid(rrs.getString("uid"));
						r.setReply(rrs.getString("reply"));
						r.setUploaddate(rrs.getString("uploaddate"));
						r.setName(rrs.getString("name")); // [추가] name 설정
						rlist.add(r);
					}
					rrs.close();
					
					//MessageSet DO 클래스에 값을 할당하고, 이를 반환할 datas 객체에 추가
					ms.setMessage(m);
					ms.setRlist(rlist);
					datas.add(ms);
				}
				mrs.close();
				
			} catch (SQLException e) {
				e.printStackTrace();
				System.out.println(e.getErrorCode());
			}
			finally {
				try {
					pstmt.close();
					conn.close();
				} catch (SQLException e) {
					e.printStackTrace();
					System.out.println(e.getErrorCode());
				}
			}
			return datas;
		}

		/**신규 메시지 등록
		 * 파라미터 Message msg --> 등록할 메시지
		 * 반환값 --> 메시지 등록 성공 여부(true/false) */
		public boolean newMsg(Message msg) {
			//반환값
			boolean returnVal = true;
			conn = DbMan.getConnection();
			String sql = "insert into message "
				+ "(uid, msg, favoritecnt, uploaddate) "
				+ "values (?,?,0,GETDATE())";
			try {
				pstmt = conn.prepareStatement(sql);
				pstmt.setString(1, msg.getUid());
				pstmt.setString(2, msg.getMsg());
				pstmt.executeUpdate();
			}
			catch (SQLException e) {
				e.printStackTrace();
				System.out.println(e.getErrorCode());
				returnVal = false;
			}
			finally {
				try {
					pstmt.close();
					conn.close();
				} catch (SQLException e) {
					e.printStackTrace();
				}
			}
			return returnVal;
		}
		
		/** 메시지 삭제
		 * 파라미터 int mid --> 삭제할 메시지 번호
		 * 리턴값 --> 메시지 삭제 성공 여부*/
		public boolean delMsg(int mid) {
			boolean returnVal = true;
			conn = DbMan.getConnection();
			//외래키 제약조건으로 인해 댓글이 있으면 메시지 삭제 불가능
			//댓글 모두 삭제
			String sqldelreply = "delete from reply where mid = ?";
			//해당 메시지 삭제
			String sqldelmessage = "delete from message where mid = ?";
			try {
				//댓글 삭제
				pstmt = conn.prepareStatement(sqldelreply);
				pstmt.setInt(1, mid);
				pstmt.executeUpdate();
				//메시지 삭제
				pstmt = conn.prepareStatement(sqldelmessage);
				pstmt.setInt(1, mid);
				pstmt.executeUpdate();
			}
			catch (SQLException e) {
				e.printStackTrace();
				System.out.println(e.getErrorCode());
				returnVal = false;
			}
			finally {
				try {
					pstmt.close();
					conn.close();
				} catch (SQLException e) {
					e.printStackTrace();
				}
			}
			return returnVal;
		}
		
		/**게시글에 대한 답글 등록, 원 게시물에 대한 mid 필요
		 * 파라미터 Reply reply --> 등록할 댓글 내용
		 * 리턴값 --> 댓글 추가 성공 여부*/
		public boolean newReply(Reply reply) {
			boolean returnVal=true;
			conn = DbMan.getConnection();
			
			String sql = "insert into reply(mid,uid,reply,uploaddate)"
				+ "values(?,?,?,GETDATE())";
			//System.out.println("test1");
			//System.out.println("mid="+reply.getMid());
			//System.out.println("uid="+reply.getUid());
			//System.out.println("reply="+reply.getReply());
			try {
				pstmt = conn.prepareStatement(sql);
				pstmt.setInt(1, reply.getMid());
				pstmt.setString(2, reply.getUid());
				pstmt.setString(3, reply.getReply());
				pstmt.executeUpdate();
			}
			catch (SQLException e) {
				e.printStackTrace();
				System.out.println(e.getErrorCode());
				returnVal = false;
			}
			finally {
				try {
					pstmt.close();
					conn.close();
				} catch (SQLException e) {
					e.printStackTrace();
				}
			}
			System.out.println("returnValue="+returnVal);
			return returnVal;
		}

		/**댓글 삭제, 삭제할 댓글번호(rid) 필요
		 * 파라미터 int rid --> 삭제할 댓글 번호
		 * 리턴값 --> 댓글 삭제 성공 여부*/
		public boolean delReply(int rid) {
			boolean returnVal = true;
			conn = DbMan.getConnection();
			String sql = "delete from reply where rid = ?";
			try {
				pstmt = conn.prepareStatement(sql);
				pstmt.setInt(1, rid);
				pstmt.executeUpdate();
			}
			catch (SQLException e) {
				e.printStackTrace();
				System.out.println(e.getErrorCode());
				returnVal = false;
			}
			finally {
				try {
					pstmt.close();
					conn.close();
				} catch (SQLException e) {
					e.printStackTrace();
				}
			}
			return returnVal;
		}
		
		/**좋아요 추가, 메시지 번호(mid) 필요
		 * 파라미터 int mid --> 좋아요 추가할 메시지 번호
		 * 리턴값 --> 좋아요 추가 성공 여부*/
		public void favorite(int mid) {
			conn = DbMan.getConnection();
			// 좋아요 추가를 위해 favcount 를 +1 해서 update 함
			String sql = "update message set favoritecnt=favoritecnt+1 "
				+ "where mid=?";
			try {
				pstmt = conn.prepareStatement(sql);
				pstmt.setInt(1, mid);
				pstmt.executeUpdate();
			}
			catch (SQLException e) {
				e.printStackTrace();
				System.out.println(e.getErrorCode());
			}
			finally {
				try {
					pstmt.close();
					conn.close();
				} catch (SQLException e) {
					e.printStackTrace();
				}
			}
		}	
}