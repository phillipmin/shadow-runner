# Shadow Runner 휴대폰 앱 (Android · iOS)

공개 웹 앱(https://phillipmin.github.io/shadow-runner/)을 휴대폰 앱으로 감싼 프로젝트예요 (Capacitor 7).

- **앱을 열면 항상 최신 웹 버전이 열려요.** 웹을 업데이트하면 앱을 다시 설치할 필요가 없어요.
- **화면이 꺼져도 GPS 기록이 계속돼요.** 달리는 동안 알림창에 "Shadow Runner 기록 중"이 표시돼요.
- **앱 전용 Google 로그인을 써요.** 앱 안의 웹 화면에서는 Google이 로그인 창을 막기 때문이에요.

## 처음 한 번: Firebase에 안드로이드 앱 등록 (저장소 주인)
1. Firebase 콘솔 → 프로젝트 설정 → **앱 추가 → Android**를 눌러요.
2. 패키지 이름: `io.github.phillipmin.shadowrunner`
3. SHA-1: `6A:98:FC:14:6E:B5:F0:BC:A0:72:DD:FA:C8:6E:A8:FE:AC:96:2D:81` (팀 테스트용 서명 키 `android/app/team-debug.keystore`)
4. `google-services.json`을 내려받아 `android/app/`에 넣어요.

## 앱 업데이트 규칙
- **화면·기능(웹) 업데이트:** 앱이 열릴 때 자동으로 최신 버전을 불러와요. APK를 다시 만들 필요가 없어요.
- **앱 자체 업데이트**(아이콘, 권한, 휴대폰 기능 플러그인 추가 등):
  1. `android/app/build.gradle`에서 `versionCode`를 1 올리고 `versionName`을 바꿔요.
  2. `bash native/build_apk.sh "업데이트 내용 한 줄"`을 실행해요. `apk/shadow-runner.apk`와 `apk/version.json`이 갱신돼요.
  3. `python3 build.py <버전>`을 실행하고 main에 올려요. 그러면 설치된 앱 첫 화면에 **"새 앱 버전이 있어요 → [업데이트]"**가 떠요.

## 안드로이드 앱(APK) 만들기
```bash
cd native
npm install
npx cap sync android
cd android && ./gradlew assembleDebug
```
만들어진 파일: `android/app/build/outputs/apk/debug/app-debug.apk`

## iOS
Mac, Xcode, Apple 개발자 계정(연 약 13만 원)이 필요해요.
```bash
cd native && npm install && npx cap add ios && npx cap open ios
```
- Xcode에서 Signing 팀을 고르고, Background Modes의 **Location updates**를 켜요.
- Info.plist에 위치 권한 문구(`NSLocationWhenInUseUsageDescription`, `NSLocationAlwaysAndWhenInUseUsageDescription`)를 넣어요.
- Firebase에 iOS 앱을 등록하고 `GoogleService-Info.plist`를 넣어요.

## 참고
- `team-debug.keystore`는 **팀 테스트용**이에요. Play 스토어에 올릴 때는 별도의 출시용 키를 만들어 비공개로 보관해야 해요.
