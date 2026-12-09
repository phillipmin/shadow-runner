#!/bin/bash
# 안드로이드 앱(APK)을 만들어 apk/에 넣고, 새 버전 알림용 apk/version.json을 갱신
# 사용: bash native/build_apk.sh "이번 앱 업데이트 내용 한 줄"
set -e
cd "$(dirname "$0")"
npx cap sync android
(cd android && ./gradlew assembleDebug -q)
code=$(grep -oP 'versionCode \K[0-9]+' android/app/build.gradle)
name=$(grep -oP 'versionName "\K[^"]+' android/app/build.gradle)
mkdir -p ../apk
cp android/app/build/outputs/apk/debug/app-debug.apk ../apk/shadow-runner.apk
python3 - "$code" "$name" "${1:-}" <<'PY'
import json,sys
json.dump({"code":int(sys.argv[1]),"name":sys.argv[2],"notes":sys.argv[3],
  "url":"https://raw.githubusercontent.com/phillipmin/shadow-runner/main/apk/shadow-runner.apk"},
  open('../apk/version.json','w'),ensure_ascii=False,indent=2)
PY
echo "APK v$name ($code) → apk/shadow-runner.apk"
