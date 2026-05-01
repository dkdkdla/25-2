// 파일명 : LogTest.java
package jspproject.ch14;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * @author HRKim
 *
 */
public class LogTest {

	/**
	 * @param args
	 */
	public static void main(String[] args) {
		// 로그로 출력할 메시지
		String msg = "Hello Log!";
		Logger logger = LoggerFactory.getLogger(LogTest.class);
		logger.info("test.log");
		logger.warn("test log : {}", msg);
	}

}