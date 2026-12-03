# App Check 켜기 (서버 악용 방지)

App Check를 켜면 **진짜 Shadow Runner 앱에서 온 요청만** Firebase가 받아요. 누가 설정값을 가져가 다른 프로그램으로 데이터를 대량으로 쓰는 걸 막아요.

> 참고: 지금 Firebase는 무료(Spark) 요금제라 사용량을 넘어도 **요금이 나가지 않고 그날 서비스가 멈춰요.** App Check는 이런 "멈춤"을 막는 장치예요.

## 1. reCAPTCHA v3 키 만들기 (3분)
1. https://www.google.com/recaptcha/admin/create 에 로그인
2. 라벨: `shadow-runner`, 유형: **점수 기반(v3)**
3. 도메인: `phillipmin.github.io`
4. 제출 → **사이트 키**와 **비밀 키**가 나옴

## 2. Firebase에 등록
1. Firebase 콘솔 → **보안 → App Check** → **시작하기**
2. 앱 목록에서 `shadow-runner-web` → **reCAPTCHA** 선택 → **비밀 키** 붙여 넣고 저장

## 3. 앱에 사이트 키 넣기
- `index.html`의 `const APPCHECK_SITE_KEY='';` 따옴표 안에 **사이트 키**를 넣고 빌드·배포
  (사이트 키는 공개돼도 되는 값이에요. 비밀 키는 절대 앱에 넣지 마세요.)
- Claude에게 "App Check 사이트 키 넣어줘: (사이트 키)"라고 해도 돼요.

## 4. 1~2일 지켜본 뒤 "적용"
- App Check → **API** 탭 → Cloud Firestore → 측정항목에서 "확인된 요청" 비율이 높으면 **적용(Enforce)**
- 처음부터 적용하면 옛 버전 앱 사용자가 막힐 수 있어요.
