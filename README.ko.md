# Photo Archive Shrinker: JPG 사진 폴더 일괄 압축, 되돌리기 가능

![Photo Archive 글자 앞에 놓인 스쿠터 사진 한 장](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

Photo Archive Shrinker는 이미 납품한 JPG 사진을 약 3분의 1 크기로 줄여 보관 공간을 아껴 줍니다. 사용자의 Windows PC에서 Google의 jpegli 인코더를 사용합니다. 픽셀 크기, EXIF, 별점, 색상 프로필은 그대로 두고 원본은 모두 별도 폴더로 옮깁니다.

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="Windows용 다운로드 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="팁 보내기" height="46"></a>
</p>

**이 도구를 고르는 이유**

- **폴더 전체 되돌리기**: 원본을 따로 옮겨 두고 명령 하나로 되돌립니다
- **빠르고 작음**: 제 테스트에서 Caesium보다 1.6배 빨랐고, 측정한 화질이 거의 같을 때 파일이 10% 더 작았습니다
- **기본적으로 안전**: 먼저 시뮬레이션하고 EXIF 데이터를 유지합니다

> [!NOTE]
> **초기 버전(0.1)입니다.** 전체 사진을 줄이기 전에 몇 장을 100% 크기로 비교해 보세요.

![데모: Photo Archive Shrinker](images/demo.gif)

## 테스트한 환경

| 환경 | 결과 |
| --- | --- |
| 보정한 사진 90장, Nikon Z 6II, 2400만 화소 | 14초 만에 0.75GB에서 0.20GB로 줄었습니다. 메타데이터는 같았고, 되돌린 파일은 원본과 완전히 일치했습니다. |
| 납품한 사진 36,606장(이전 스크립트, 같은 인코딩 설정) | 148.7GB에서 39.4GB로 줄었고 오류는 없었습니다 |
| 다른 카메라 사진 | 테스트하지 않음 |

## 하는 일

- 모든 하위 폴더에서 매우 높은 품질로 저장된 JPG를 찾습니다.
- 품질 80으로 다시 저장합니다. 100% 크기로 비교했을 때 차이를 알아보기가 매우 어려웠습니다.
- 이미 작은 사진은 건너뛰므로 다시 실행해도 두 번 압축하지 않습니다.
- 손상된 파일, 모션 포토, 10% 이상 줄지 않는 사진은 건너뜁니다.

## 필요한 것

| 항목 | 필수 여부 | 구하는 방법 |
| --- | --- | --- |
| Windows 10 / 11 | 필수 | Windows 11에서 테스트함 |
| cjpegli 0.11.2 | 필수 | ZIP에 포함. 소스에서 실행하면 `get-cjpegli.ps1`이 libjxl 공식 릴리스에서 내려받습니다(52MB). |
| 여유 공간 | 필수 | 원본을 지우기 전까지 사진 용량의 약 3분의 1 |
| Python 3.11+ | 아니요 | 코드를 직접 실행할 때만 Python 3.11 이상이 필요합니다. ZIP 버전에는 필요 없습니다. |

## 빠른 시작

![네 단계: 비교, 시뮬레이션, 압축, 되돌리기](images/steps.png)

1. ZIP을 내려받아 압축을 풀고 **shrink.exe**를 엽니다.
2. 사진 폴더를 창으로 끌어다 놓고 Enter를 누릅니다. 처음에는 개수만 세고 아무것도 바꾸지 않습니다.
3. `YES`를 입력하면 사진을 줄입니다.
4. 결과를 확인하세요. 마음에 들면 `_originals` 폴더를 직접 지우세요. 그때 공간이 생깁니다.

## 데이터를 보호하는 방법

- 원본은 `<폴더>_originals`로 옮겨집니다. 이 도구는 원본을 절대 지우지 않습니다.
- `--undo`로 원본을 되돌립니다. 줄인 뒤에 편집한 사진은 건드리지 않습니다.
- 언제든 멈출 수 있고, 다시 실행하면 이어서 진행합니다.
- 아무것도 업로드하지 않습니다.

## 명령줄

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## Claude Code, Codex 등 AI 명령줄 도구와 함께 사용

[`AGENTS.md`](AGENTS.md)에 AI가 안전하게 작업하는 방법이 적혀 있습니다. 복제한 폴더에서 도구를 열고 다음을 붙여 넣으세요.

> AGENTS.md를 읽고 시뮬레이션을 실행한 뒤 결과를 설명해 줘. 무엇이든 바꾸기 전에 먼저 나에게 물어봐.

## 다른 도구와 비교

| 도구 | 가격 | Windows용 다운로드 |
|---|---|---|
| **Photo Archive Shrinker** | **무료** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | 무료 | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | $59(할인 전) | – |

2026년 12월 30일에 확인했습니다. Caesium과 JPEGmini는 창이 있고 더 많은 형식을 지원합니다. Photo Archive Shrinker는 JPG 보관함 전체를 위한 도구입니다. 원본을 따로 옮겨 두고 명령 하나로 되돌립니다.

속도 테스트: 2,400만 화소 사진 40장, 340 MB. Photo Archive Shrinker는 4.9초에 40 MB, Caesium(명령줄 1.5.0, 품질 83)은 7.6초에 44 MB를 만들었습니다. SSIMULACRA2로 측정한 화질은 거의 같았습니다. AMD Ryzen 5 5600X, Windows 11.

## 자주 묻는 질문

**화질이 떨어지나요?** 조금 떨어집니다. JPG 압축은 되돌릴 수 없으니 크게 인화하거나 다시 편집할 사진은 원본을 보관하세요.

**왜 디스크 공간이 늘지 않나요?** 원본이 아직 있기 때문입니다. 사진을 확인하고 `_originals` 폴더를 지우면 공간이 생깁니다.

**RAW 파일도 되나요?** 아니요, JPG만 됩니다.

**품질을 고를 수 있나요?** 네, `--quality` 60에서 95까지 가능하며 기본값은 80입니다.

## 다른 무료 도구

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ko.md): SD 카드를 두 드라이브에 복사하고 모든 파일을 검증
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ko.md): Lightroom Classic에서 노출과 화이트 밸런스를 일괄 보정, 내 편집에서 학습
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ko.md): 내보내지 않은 RAW 사진을 찾아 따로 옮기기
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ko.md): Android 휴대폰 사진을 USB로 PC에 복사하고 검증
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ko.md): ADB로 Android 불필요한 앱 비활성화, 루팅 불필요, 되돌리기 가능
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ko.md): 루팅된 LG webOS TV의 메모리 확보
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ko.md): 외국 라디오를 PC에서 텍스트로 변환, Claude용 MCP 서버 포함
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ko.md): WordPress 페이지와 글의 변경 기록을 Git에 저장

## 기여하기

카메라 모델, JPG를 내보낸 프로그램, 표시된 메시지를 [issue](../../issues)로 알려 주세요. 고객 사진은 올리지 마세요.

질문이나 아이디어는 [Discussions](../../discussions)에 남겨 주세요.

## 라이선스

[PolyForm Noncommercial 1.0.0](LICENSE). 직접 맡은 유료 사진·영상 작업을 포함해 무료로 쓸 수 있습니다. 판매하거나 서비스로 제공하거나 상용 제품에 넣으려면 먼저 [issue](../../issues)로 문의하세요. Google, Adobe, Nikon와(과) 관련 없는 독립 프로젝트입니다. 사용에 따른 책임은 사용자에게 있습니다. ZIP에는 libjxl의 cjpegli가 포함되며 자체 BSD 라이선스가 적용됩니다.

배너에 쓰인 사진 두 장([메인 사진](https://pixabay.com/photos/bike-porto-portugal-3875191/), [엄지를 든 손](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/))은 Pixabay에서 가져왔으며 [Pixabay 콘텐츠 라이선스](https://pixabay.com/service/license-summary/)가 적용됩니다.
