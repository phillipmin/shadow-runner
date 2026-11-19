# Shadow Runner 작업 규칙

- 앱을 업데이트할 때마다 버전을 올린다 (1.0 → 2.0 → 3.0 …). 사용자가 작은 수정이라고 지정하면 2.1처럼 소수점 버전.
- `index.html`을 수정한 뒤 `python3 build.py <버전>` 실행 → 앱 상단 버전 표시 갱신, `app.html` 생성, `versions/v<버전>/`에 사본 보관.
- `CHANGELOG.md` 맨 위에 새 버전 항목을 추가한다.
- git 커밋 후 `v<버전>` 태그를 단다.
- claude.ai 링크(https://claude.ai/artifact/S3pbrasKRbTjh8DFMb6uQw)에는 `app.html`을 게시하고, 게시 label을 `v<버전>`으로 단다.
- 지난 버전 파일(`versions/` 아래)은 수정하지 않는다.
