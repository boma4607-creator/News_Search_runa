# 📰 Gemini 실시간 뉴스 요약기 만들기

이 프로젝트는 Google의 최신 AI인 Gemini를 사용하여 실시간 뉴스를 검색하고 요약해 주는 웹 애플리케이션입니다.

---

### [1단계] AI Studio에서 Gemini API 키 발급받기
1. [Google AI Studio](https://aistudio.google.com/apikey)에 접속합니다.
2. Google 계정으로 로그인합니다.
3. 좌측 상단의 **"Create API key"** 버튼을 클릭합니다.
4. **"Create API key in new project"**를 선택합니다.
5. `AIza...`로 시작하는 긴 문자열이 나옵니다. 옆의 **Copy** 아이콘을 눌러 복사해두세요.
   - ⚠️ 주의: 이 키는 비밀번호와 같습니다. 코드에 직접 적거나 공개하지 마세요!
   - 💡 팁: 메모장에 잠시 붙여넣어 두면 편합니다.

### [2단계] GitHub에 코드 올리기
1. [GitHub](https://github.com)에서 로그인을 합니다.
2. 오른쪽 상단 `+` 버튼 클릭 -> **New repository** 선택.
3. 이름(예: `my-news-app`)을 정하고 **Create repository**를 누릅니다.
4. `app.py`, `requirements.txt`, `README.md` 파일을 업로드하거나 직접 작성하여 저장합니다.

### [3단계] GitHub Codespaces 열기
1. 본인의 저장소 화면에서 초록색 **"<> Code"** 버튼을 누릅니다.
2. **Codespaces** 탭을 클릭하고 **"Create codespace on main"**을 누릅니다.
3. 잠시 기다리면 브라우저 안에 코딩 화면(VS Code)이 나타납니다.

### [4단계] 환경변수(Secrets) 설정 (매우 중요!)
이 앱은 보안을 위해 API 키를 '비밀 금고'에서 꺼내 씁니다.
1. [GitHub Codespaces Secrets 설정 페이지](https://github.com/settings/codespaces)로 이동합니다.
2. **"New secret"** 버튼을 클릭합니다.
3. **Name**에 정확히 `GEMINI_API_KEY`라고 적습니다.
4. **Value**에 아까 복사한 `AIza...` 키를 붙여넣습니다.
5. **Repository access**에서 이 프로젝트 저장소를 선택한 후 **Add secret**을 누릅니다.
6. **[필수]** Codespace 화면으로 돌아와서 `Ctrl + Shift + P`를 누르고 `Codespaces: Rebuild Container`를 검색해 실행합니다. (금고를 새로고침하는 과정입니다.)

### [5단계] 앱 실행하기
1. 화면 아래쪽 **Terminal** 창에 다음을 입력하고 Enter를 누릅니다:
   ```bash
   pip install -r requirements.txt
   # News_Search_runa
   