# Shadow Runner 작업 규칙

- 앱을 업데이트할 때마다 버전을 올린다 (1.0 → 2.0 → 3.0 …). 사용자가 작은 수정이라고 지정하면 2.1처럼 소수점 버전.
- `index.html`(수정용 원본)을 고친 뒤 `python3 build.py <버전>` 실행 → 버전 표시 갱신, 구형 브라우저 호환 변환(esbuild, Safari 11 / ES2017 검사), `app.html`·`docs/index.html`(GitHub Pages 공개 주소) 생성, `versions/v<버전>/`에 사본 보관. 처음이면 `npm install` 먼저.
- 배포·호스팅에는 루트 index.html이 아니라 `versions/v<버전>/index.html`(호환 빌드)을 쓴다.
- `CHANGELOG.md` 맨 위에 새 버전 항목을 추가한다.
- git 커밋 후 `v<버전>` 태그를 단다.
- claude.ai 링크(https://claude.ai/artifact/S3pbrasKRbTjh8DFMb6uQw)에는 `app.html`을 게시하고, 게시 label을 `v<버전>`으로 단다.
- 지난 버전 파일(`versions/` 아래)은 수정하지 않는다.
- GitHub: https://github.com/phillipmin/shadow-runner (main 브랜치, Pages는 main/docs). 팀원 수정은 브랜치 + Pull Request.
