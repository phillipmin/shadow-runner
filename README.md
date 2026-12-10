# Shadow Runner — 어제의 나를 추월하다

과거의 내 러닝 기록을 실시간 가상 경쟁 상대(Shadow)로 되살려, 혼자 달리는 생활체육 러너의 운동 동기를 높이는 앱입니다.
(Sports AI & Big Data 연구 제안 기반 시제품)

## 바로 열기
**현재 버전: v20.0** · 두 주소 모두 업데이트 때마다 최신 버전으로 함께 갱신됩니다.

| 주소 | 특징 |
|---|---|
| **GitHub Pages** — https://phillipmin.github.io/shadow-runner/ | 누구나 접속. **Google 로그인·클라우드 저장**, 실제 GPS·움직임 센서 사용 가능 |
| **claude.ai 링크** — https://claude.ai/artifact/S3pbrasKRbTjh8DFMb6uQw | 누구나 접속. 데모용(가상 위치), 기록은 기기에만 저장. claude.ai 멀티플레이 |

**1분 체험:** 첫 화면 **데모 Shadow로 체험하기** → **출발**. 레이스 중 상단 **2D 지도**, 홈의 **⌚ 스마트워치 화면 미리보기**도 확인해보세요.
실제 GPS로 달려보려면 GitHub Pages 주소를 휴대폰으로 열고, 설정에서 "GPS 시뮬레이션"을 끈 뒤 위치 권한을 허용하세요. 화면이 켜져 있어야 기록됩니다.

## 주요 기능 (v20.0)
- **계정:** Google 로그인, 기록 클라우드 저장 (어느 기기에서든 어제의 나와 달리기)
- **친구:** 친구 코드·초대 링크로 친구 추가, 친구 탭에서 친구 기록(구간 페이스까지) 보고 [같이 달리기] 한 번으로 그 기록과 함께 출발 (위치는 공유 안 함)
- **알림·도전장:** 친구의 새 기록 알림, 내 기록으로 도전장 보내기 → 친구가 수락하고 달리면 자동 승패 판정, 친구별 전적
- **실시간 레이스:** 방을 만들어 친구 초대 → 같이 카운트다운 → 각자 동네에서 동시에 달리며 실시간 거리 차이 확인 → 순위표
- **앱 설치:** 홈 화면에 추가해 앱처럼 사용, 인터넷 없이도 열림
- **안심:** 연결 점검, 계정·기록 전체 삭제, [개인정보처리방침·이용약관](https://phillipmin.github.io/shadow-runner/privacy.html)
- **Shadow 레이스:** 코스와 상관없이 목표 거리 기준으로 과거 기록과 경쟁, 같은 코스의 과거 기록과 실시간 거리 차이(+/−m), 추월 연출
- **음성 코치:** 말투 5종(찐친·다정한 코치·열혈 코치·경상도 친구·영어) × 여성/남성, Google 고품질 AI 음성으로 미리 녹음한 상황별 동기부여·유머 대사
- **케이던스 코치:** 걸음 수 측정, 느려지면 메트로놈으로 리듬 회복
- **화면:** 고정 3인칭 3D 레이스(곧은 길·사람형 러너) / 2D 내비 지도 / 스마트워치 화면(원형·사각형)
- **페이스메이커:** 7'50"~3'00"/km (10초 단위). 자동 모드는 Shadow 추월 후 등장, 추월할 때마다 10초씩 빨라짐
- **프로필 사진·닉네임**, **멀티플레이**(claude.ai 링크 전용)
- **연구용:** A(일반) / B(Shadow) 조건, 운동 직후 설문(5점 척도 + RPE), CSV 내보내기

## 추가 발전 방향: AI 안경
AI·AR 안경을 쓰면 과거의 나와 친구 아바타가 실제 눈앞 도로 위에서 달리는 것처럼 보이게 하는 것이 다음 목표입니다. → [자세히 보기](future/ai-glasses/README.md)

![AR 안경으로 본 콘셉트 시야: 눈앞 도로 위에 주황색 '어제의 나'와 파란색 친구 아바타가 달린다](future/ai-glasses/ar-glasses-view.png)

## 폴더 구조
| 경로 | 내용 |
|---|---|
| `index.html` | **수정용 원본** (여기를 고치세요) |
| `build.py` | 빌드: 버전 표시, 구형 브라우저 호환 변환, 배포 파일 생성 |
| `docs/index.html` | GitHub Pages로 공개되는 호환 빌드 (직접 고치지 않음) |
| `app.html` | claude.ai 링크 게시용 빌드 |
| `versions/vX.Y/` | 버전별 보관본 (수정하지 않음) |
| `voices/` | 코치 음성 팩 (`voice/gen.py`가 만듦) |
| `voice/gen.py` · `voice/recordings/` | 음성 팩 생성 스크립트 · 팀원 녹음 폴더와 대본 |
| `CHANGELOG.md` | 버전별 변경 기록 |
| `firestore.rules` · `privacy.html` | Firebase 보안 규칙 · 개인정보처리방침·이용약관 |
| `qr/` | 발표용 QR 코드 (앱 바로 열기) |
| `TESTING.md` · `APPCHECK.md` | 실제 환경 테스트 체크리스트 · App Check 켜는 법 |
| `PLAN.md` · `WATCH.md` · `MULTIPLAYER.md` | 기획 · 스마트워치 · 멀티플레이 설계 문서 |
| `notes/update-notes.html` | 팀 공유용 업데이트 노트 |

## 아이디어를 직접 반영하려면
팀원 가이드: **[CONTRIBUTING.md](CONTRIBUTING.md)** (GitHub 계정 등록 → 웹 Claude 또는 내 PC로 수정 → Pull Request)

1. 저장소를 내려받고 준비합니다 (Node.js, Python 3 필요).
   ```bash
   git clone https://github.com/phillipmin/shadow-runner.git
   cd shadow-runner
   npm install
   ```
2. 새 브랜치를 만들고 `index.html`을 고칩니다. 브라우저로 `index.html`을 열어 바로 확인할 수 있습니다 (설정 → GPS 시뮬레이션으로 실내 테스트).
   ```bash
   git checkout -b idea/내-아이디어
   ```
3. 빌드합니다. 버전은 기능 추가면 다음 정수(10.0), 작은 수정이면 소수점(9.1)으로 올립니다.
   ```bash
   python3 build.py 10.0
   ```
4. `CHANGELOG.md` 맨 위에 무엇을 왜 바꿨는지 적고, 커밋 후 **Pull Request**를 엽니다.
   ```bash
   git add -A
   git commit -m "v10.0: 바꾼 내용 한 줄"
   git push -u origin idea/내-아이디어
   ```
5. 저장소 주인이 PR을 합치면 GitHub Pages 주소에 1~2분 안에 반영됩니다.

코드를 직접 다루기 어렵다면 **Issues** 탭에 아이디어를 적어주세요. Claude 같은 AI 도구에 이 README와 `index.html`을 함께 주고 요청해도 됩니다.

## 알려진 한계
- 웹앱이라 화면이 꺼지면 GPS·타이머가 멈춤 → 네이티브 앱 필요
- 애플워치는 웹앱 실행 불가 (watchOS 네이티브 앱 필요)
- 코스는 이름으로만 매칭, 멀티플레이는 claude.ai 링크의 권한에 의존
- 위치 기록은 기기 브라우저에만 저장되며, 공유 시 실제 경로가 포함됨
