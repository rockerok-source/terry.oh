# REVOLVER QUANT SYSTEM v4.0
GitHub Pages에 6개 파일을 루트에 업로드하세요. Safari에서 접속 후 홈 화면 추가. Twelve Data Basic 키는 앱 입력란에 입력하며 메모리에만 유지됩니다. 공개 저장소에 키를 넣지 마세요.
차트, 거래량, MA, MACD, RSI, 기타 기술 지표 및 점수는 동일 time_series OHLCV로 계산합니다. 시장 ETF/지수는 선택 조회하며 Basic 미지원 시 오류를 표시합니다. 최근 봉 종가는 틱 실시간 가격이 아닙니다. 60초 갱신은 화면 활성 시만 작동합니다. 자체 제한 7회/분, 780회/UTC일은 해당 브라우저 기준이며 계정 전체 한도를 보장하지 않습니다. CSV는 수동 대안입니다. 뉴스는 원문 링크만, 외부 수급 및 위험 지표는 수동 입력입니다. 점수는 검증되지 않은 휴리스틱입니다. 실제 API 연결, CORS 및 iPhone 테스트는 미실시. 개인 이용 권한은 공급사에 확인하세요.

## V5
차트 핀치/휠/드래그, 가격축 버튼, 전체/최신 범위. 300봉 내에서 작동합니다. 섹터 및 지수 자동 순차 조회, 일봉 변화율이며 실제 자금 흐름 아님. 전체 순회 후 30분 대기. 뉴스는 직접 RSS 시도 후 GitHub Actions 스냅샷 사용. Settings > Pages > Source를 GitHub Actions로 변경하고 Actions > Refresh public RSS headlines > Run workflow 실행. 15분 예약은 지연될 수 있습니다. 직접 RSS가 CORS로 막히면 종목별 뉴스는 표시되지 않을 수 있습니다. 언론사 이용조건 확인. 실제 API 및 iPhone 미검증.


## v5.1 한국어 뉴스
기존 .github/workflows/news.yml을 새 파일 내용으로 교체하고 rss.py, app.js, index.html, sw.js를 덮어쓴 뒤 Actions에서 Refresh public RSS headlines를 실행합니다. Argos Translate의 영어→한국어 모델을 GitHub runner에서 설치하여 번역합니다. 모델 또는 설치 실패 시 영어 원문을 표시합니다. 브라우저 직접 RSS(종목 포함)는 번역되지 않을 수 있습니다. 실제 모델 다운로드 및 배포는 미검증입니다.

V5.2: 한국어 RSS 및 Marian 번역 모델 시도, 번역 상태 표시, 외부 지표 미확보 구분 및 VIX 자동 반영(조회 성공 시). 모델 다운로드와 실제 배포는 미검증.
