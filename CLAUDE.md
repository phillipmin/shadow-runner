# Shadow Runner 작업 규칙

- 앱을 업데이트할 때마다 버전을 올린다 (1.0 → 2.0 → 3.0 …). 사용자가 작은 수정이라고 지정하면 2.1처럼 소수점 버전.
- `index.html`(수정용 원본)을 고친 뒤 `python3 build.py <버전>` 실행 → 버전 표시 갱신, 구형 브라우저 호환 변환(esbuild, Safari 11 / ES2017 검사), `app.html`·`docs/index.html`(GitHub Pages 공개 주소) 생성, `versions/v<버전>/`에 사본 보관. 처음이면 `npm install` 먼저.
- 배포·호스팅에는 루트 index.html이 아니라 `versions/v<버전>/index.html`(호환 빌드)을 쓴다.
- `CHANGELOG.md` 맨 위에 새 버전 항목을 추가한다.
- 코치 대사(index.html의 `PACKS`)를 바꾸면 `python3 voice/gen.py`로 음성 팩(voices/)을 다시 만든다. 숫자는 대사 맨 앞 `{gap}`·`{pace}`에만 쓴다. Google TTS 키는 환경변수 `GOOGLE_TTS_KEY`(Claude 클라우드 환경은 네트워크 시크릿). 팀원 녹음은 voice/recordings/<말투>-<f|m>/<키>.m4a.
- 지난 버전 파일(`versions/` 아래)은 수정하지 않는다.
- 안드로이드 앱 자체(native/: 아이콘·권한·플러그인)를 바꿨을 때만 `versionCode`를 올리고 `bash native/build_apk.sh "내용"` → 설치된 앱에 새 버전 알림이 뜬다. 웹만 바꾸면 앱은 자동 반영.
- GitHub: https://github.com/phillipmin/shadow-runner (main 브랜치, Pages는 main/docs).

## 팀원 (누구나)
- main에 직접 올리지 않는다. `idea/<내용>` 브랜치에 커밋하고 Pull Request를 연다 (자세한 순서는 CONTRIBUTING.md).
- 버전 번호는 PR에서는 임시이며, 합칠 때 저장소 주인이 확정한다. 충돌 시 최신 main을 받아 해결한다.

## 업데이트할 때마다 꼭 (사용자 요청)
- README "바로 열기"의 두 링크가 항상 최신 버전을 보여주게 한다: ① main에 push → GitHub Pages(https://phillipmin.github.io/shadow-runner/) 자동 반영, ② claude.ai 링크(https://claude.ai/artifact/S3pbrasKRbTjh8DFMb6uQw)에 `app.html` + `voices/*`를 다시 게시.
- README의 "현재 버전" 표시도 새 버전 번호로 바꾼다. 둘 중 하나라도 못 올렸으면 사용자에게 그 사실을 알린다.

## 저장소 주인만
- PR을 합친 뒤 버전 번호를 확정하고, 필요하면 GitHub Releases에서 `v<버전>` 태그를 만든다.
- claude.ai 링크(https://claude.ai/artifact/S3pbrasKRbTjh8DFMb6uQw)에는 `app.html`을 게시하고(음성 팩 `voices/*.mp3·json`도 files로 함께), 게시 label을 `v<버전>`으로 단다.
