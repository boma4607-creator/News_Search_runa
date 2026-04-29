import streamlit as st
import pandas as pd
import json
import os
import re
from google import genai
from google.genai import types

# ----------------------------------------------------------------
# 1. 환경 설정 및 API 키 확인
# ----------------------------------------------------------------
def get_api_key():
    """GitHub Secrets에서 GEMINI_API_KEY를 가져옵니다."""
    api_key = os.environ.get("GEMINI_API_KEY")
    return api_key

# ----------------------------------------------------------------
# 2. Gemini를 이용한 뉴스 검색 및 요약 함수
# ----------------------------------------------------------------
def search_news_with_gemini(keyword):
    """
    Gemini의 Google Search Grounding 기능을 사용하여 실시간 뉴스를 검색하고 
    결과를 JSON 형식으로 반환합니다.
    """
    api_key = get_api_key()
    if not api_key:
        st.error("⚠️ GEMINI_API_KEY가 설정되지 않았습니다. README의 4단계를 확인해주세요.")
        st.stop()

    # 최신 SDK 클라이언트 생성
    client = genai.Client(api_key=api_key)
    
    # 모델명 설정 (사용자 요청에 따라 gemini-2.0-flash 또는 이후 버전 사용)
    # 현재 안정화 버전인 gemini-2.0-flash를 기본으로 합니다.
    model_id = "gemini-2.0-flash" 

    # 프롬프트 구성 (AI에게 시키는 명령서)
    prompt = f"""
    "{keyword}"에 대한 가장 최신의 뉴스 기사 5건을 검색해서 다음 정보를 추출해줘.
    반드시 한국어로 응답해줘.

    [요구사항]
    1. 제목 (title)
    2. 언론사 (publisher)
    3. 발행일 (date, 형식: YYYY-MM-DD)
    4. 원본 URL (url)
    5. 3~4문장의 한국어 요약 (summary)

    [응답 형식]
    반드시 아래와 같은 JSON 배열 형식으로만 대답해. 다른 설명은 하지 마.
    [
      {{"title": "...", "publisher": "...", "date": "...", "url": "...", "summary": "..."}},
      ...
    ]
    """

    try:
        # 구글 검색 도구 활성화하여 결과 생성
        response = client.models.generate_content(
            model=model_id,
            contents=prompt,
            config=types.GenerateContentConfig(
                tools=[types.Tool(google_search=types.GoogleSearchRetrieval())]
            )
        )

        # 응답 텍스트 추출
        raw_text = response.text
        
        # JSON 파싱 안전장치: 마크다운 코드 펜스(```json) 제거
        clean_json = re.sub(r'```json|```', '', raw_text).strip()
        
        # 만약 그래도 파싱이 안 된다면 [...] 패턴만 추출
        if not (clean_json.startswith('[') and clean_json.endswith(']')):
            match = re.search(r'\[.*\]', clean_json, re.DOTALL)
            if match:
                clean_json = match.group(0)

        return json.loads(clean_json)

    except Exception as e:
        st.error(f"❌ 뉴스 검색 중 오류가 발생했습니다: {str(e)}")
        return None

# ----------------------------------------------------------------
# 3. 화면 UI 렌더링 함수
# ----------------------------------------------------------------
def render_article_card(idx, article):
    """뉴스 기사 하나를 카드 형태로 예쁘게 보여줍니다."""
    with st.container():
        st.markdown(f"### [{article.get('title')}]({article.get('url')})")
        col1, col2 = st.columns([1, 1])
        with col1:
            st.caption(f"🏢 언론사: {article.get('publisher')}")
        with col2:
            st.caption(f"📅 발행일: {article.get('date')}")
        
        st.write(article.get('summary'))
        st.divider()

# ----------------------------------------------------------------
# 4. 메인 실행부
# ----------------------------------------------------------------
def main():
    st.set_page_config(page_title="Gemini 뉴스 검색기", page_icon="📰")
    
    st.title("🚀 Gemini 뉴스 검색기")
    st.info("키워드를 입력하면 AI가 실시간 뉴스를 검색하고 요약해 드립니다.")

    # 세션 상태 초기화 (검색 결과 유지용)
    if 'search_results' not in st.session_state:
        st.session_state.search_results = None

    # 사이드바 혹은 상단 입력창
    keyword = st.text_input("검색하고 싶은 키워드를 입력하세요", placeholder="예: 삼성전자 반도체 전망, 생성형 AI 트렌드")
    
    if st.button("검색 시작"):
        if keyword:
            with st.spinner("🔍 구글 검색 엔진에서 최신 뉴스를 찾는 중..."):
                results = search_news_with_gemini(keyword)
                if results:
                    st.session_state.search_results = results
        else:
            st.warning("검색어를 입력해주세요!")

    # 결과 표시
    if st.session_state.search_results:
        st.subheader(f"✅ '{keyword}' 검색 결과")
        
        for idx, article in enumerate(st.session_state.search_results):
            render_article_card(idx, article)

        # CSV 다운로드 기능
        df = pd.DataFrame(st.session_state.search_results)
        csv_data = df.to_csv(index=False, encoding='utf-8-sig') # 한글 깨짐 방지용 utf-8-sig
        
        st.download_button(
            label="📊 검색 결과 CSV로 다운로드",
            data=csv_data,
            file_name=f"news_{keyword}.csv",
            mime="text/csv"
        )

if __name__ == "__main__":
    main()
    