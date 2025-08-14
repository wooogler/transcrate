# Transcrate - 인터뷰 전사본 번역기

Transcrate는 OpenAI GPT를 활용하여 CSV 형태의 인터뷰 전사본을 다양한 언어로 번역하는 Streamlit 웹 애플리케이션입니다.

## 주요 기능

- **다중 언어 지원**: 영어, 한국어, 일본어, 중국어, 스페인어, 프랑스어, 독일어, 러시아어
- **컨텍스트 기반 번역**: 이전 대화 내용을 고려한 맥락적 번역
- **화자 정보 활용**: Speaker 컬럼이 있는 경우 화자별 말투와 스타일 고려
- **주제 기반 번역**: 대화 주제를 설정하여 번역 정확도 향상
- **실시간 진행률 표시**: 번역 과정을 실시간으로 모니터링
- **CSV 다운로드**: 번역된 결과를 CSV 파일로 다운로드

## 설치 방법

### 1. 저장소 클론
```bash
git clone <repository-url>
cd transcrate
```

### 2. 가상환경 생성 및 활성화
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 의존성 설치
```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정
`.env` 파일을 생성하고 OpenAI API 키를 설정합니다:
```bash
cp .env.example .env
```

`.env` 파일을 편집하여 API 키를 추가합니다:
```
OPENAI_API_KEY=your_openai_api_key_here
```

## 사용 방법

### 1. 애플리케이션 실행
```bash
streamlit run app.py
```

### 2. CSV 파일 업로드
- 웹 브라우저에서 `http://localhost:8501`에 접속
- CSV 파일을 업로드 (Speaker, Transcript 등의 컬럼을 포함)

### 3. 번역 설정
- **Source Language**: 원본 언어 선택
- **Target Language**: 번역 대상 언어 선택
- **Topic**: 대화 주제 입력 (번역 정확도 향상을 위해)
- **Columns**: 번역할 컬럼 선택

### 4. 번역 실행 및 다운로드
- "Translate" 버튼 클릭
- 번역 진행 상황 확인
- 완료 후 "Download translated CSV" 버튼으로 결과 다운로드

## CSV 파일 형식

권장 CSV 파일 형식:
```csv
Speaker,Transcript
John,Hello, how are you today?
Mary,I'm doing well, thank you for asking.
John,That's great to hear!
```

## 기술 스택

- **Streamlit**: 웹 애플리케이션 프레임워크
- **OpenAI GPT-4**: AI 번역 엔진
- **Pandas**: 데이터 처리
- **Python-dotenv**: 환경 변수 관리

## 주요 특징

### 컨텍스트 인식 번역
- 이전 3개 발화를 컨텍스트로 활용
- 대화의 흐름과 맥락을 고려한 자연스러운 번역

### 화자별 스타일 적용
- Speaker 컬럼이 있는 경우 화자별 말투 유지
- 일관된 번역 스타일 적용

### 전문적인 번역 품질
- 공식적인 존댓말 사용 (한국어 번역 시)
- 원문의 의미와 톤 보존
- 대화체 스타일 유지

## 라이선스

MIT License

## 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 문의사항

프로젝트에 대한 문의사항이나 버그 리포트는 Issues 탭을 이용해 주세요.