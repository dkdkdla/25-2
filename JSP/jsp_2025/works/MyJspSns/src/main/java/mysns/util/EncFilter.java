package mysns.util;

import java.io.IOException;
import javax.servlet.Filter;
import javax.servlet.FilterChain;
import javax.servlet.FilterConfig;
import javax.servlet.ServletException;
import javax.servlet.ServletRequest;
import javax.servlet.ServletResponse;
import javax.servlet.annotation.WebFilter;

/**
 * Servlet Filter implementation class EncFilter
 */
@WebFilter("*.jsp")
public class EncFilter implements Filter {

	//인코딩 방식을 위한 멤버변수 선언
	private String encoding = null;
	
    /**
     * Default constructor. 
     */
    public EncFilter() {
        // TODO Auto-generated method stub
    }

	/**
	 * @see Filter#destroy()
	 */
	public void destroy() {
		// TODO Auto-generated method stub
	}

	/**
	 * @see Filter#doFilter(ServletRequest, ServletResponse, FilterChain)
	 */
	public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain) throws IOException, ServletException {
		// TODO Auto-generated method stub
		// place your code here

		//캐릭터 인코딩 방식이 지정되어 있지 않으면 init()에서 구한 인코딩 방식으로 설정
		if(request.getCharacterEncoding() == null) {
			request.setCharacterEncoding(encoding);
		}
		
		// pass the request along the filter chain
		chain.doFilter(request, response);
	}

	/**
	 * @see Filter#init(FilterConfig)
	 */
	public void init(FilterConfig fConfig) throws ServletException {
		// TODO Auto-generated method stub
		//web.xml에서 ServletContext 초기화 매개변수로 지정한 인코딩 방식을 읽어옴
		this.encoding = fConfig.getServletContext().getInitParameter("encoding");
	}

}