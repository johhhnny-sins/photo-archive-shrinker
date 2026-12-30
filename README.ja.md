# Photo Archive Shrinker：JPG 写真フォルダーをまとめて圧縮、元に戻すことも可能

![スクーターが写った古い写真と、その後ろの Photo Archive の文字](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

Photo Archive Shrinker は、納品済みの JPG 写真を約 3 分の 1 のサイズにして、写真の保管容量を減らします。お使いの Windows PC で Google の jpegli エンコーダーを使います。画素数、EXIF、レーティング、カラープロファイルはそのままで、元の写真はすべて別のフォルダーに移します。

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="Windows 版をダウンロード (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="チップを送る" height="46"></a>
</p>

**選ぶ理由**

- **フォルダー全体を元に戻せる**：元の写真は別の場所に移し、コマンド 1 つで戻せます
- **速くて小さい**：私のテストでは Caesium の 1.6 倍速く、測定した画質がほぼ同じでファイルは 10% 小さくなりました
- **初期設定で安全**：まずシミュレーションを行い、EXIF データも残します

> [!NOTE]
> **初期バージョン (0.1) です。** 写真全体を圧縮する前に、何枚かを 100% 表示で見比べてください。

![デモ: Photo Archive Shrinker](images/demo.gif)

## テスト状況

| 環境 | 結果 |
| --- | --- |
| 編集済みの写真 90 枚、Nikon Z 6II、2400 万画素 | 14 秒で 0.75 GB から 0.20 GB になりました。メタデータは同じで、元に戻したファイルは完全に一致しました。 |
| 納品済みの写真 36,606 枚（以前のスクリプト、同じエンコード設定） | 148.7 GB から 39.4 GB になり、エラーはありませんでした |
| ほかのカメラの写真 | 未テスト |

## できること

- すべてのサブフォルダーから、非常に高い品質で保存された JPG を探します。
- 品質 80 で保存し直します。100% 表示で比べても、違いはほとんど分かりませんでした。
- すでに小さい写真は対象外なので、もう一度実行しても二重に圧縮されません。
- 壊れたファイル、モーションフォト、10% 以上小さくならない写真は対象外です。

## 必要なもの

| 項目 | 必須 | 入手方法 |
| --- | --- | --- |
| Windows 10 / 11 | はい | Windows 11 でテスト済み |
| cjpegli 0.11.2 | はい | ZIP に同梱。ソースから使う場合は `get-cjpegli.ps1` が libjxl の公式リリースからダウンロードします（52 MB）。 |
| 空き容量 | はい | 元の写真を削除するまで、写真の容量の約 3 分の 1 |
| Python 3.11+ | いいえ | コードを直接実行する場合のみ、Python 3.11 以降が必要です。ZIP 版では不要です。 |

## クイックスタート

![4 つの手順：比較、シミュレーション、圧縮、元に戻す](images/steps.png)

1. ZIP をダウンロードして展開し、**shrink.exe** を開きます。
2. 写真のフォルダーをウィンドウにドラッグして Enter を押します。最初は数えるだけで、何も変更しません。
3. `YES` と入力すると圧縮が始まります。
4. 結果を確認し、問題がなければ `_originals` フォルダーをご自身で削除してください。空き容量が増えるのはその後です。

## データを守る仕組み

- 元の写真は `<フォルダー>_originals` に移動します。このツールが削除することはありません。
- `--undo` で元に戻せます。圧縮後に編集した写真には触れません。
- いつでも中断でき、もう一度実行すると続きから始まります。
- 写真が外部に送信されることはありません。

## コマンドライン

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## Claude Code、Codex などの AI ツールで使う

[`AGENTS.md`](AGENTS.md) に、AI が安全に作業するための手順があります。クローンしたフォルダーでツールを開き、次の文を貼り付けてください。

> AGENTS.md を読んで、まずシミュレーションを実行し、結果を説明してください。変更する前に必ず確認してください。

## ほかのツールとの比較

| ツール | 価格 | Windows 版のサイズ |
|---|---|---|
| **Photo Archive Shrinker** | **無料** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | 無料 | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | $59（割引前） | – |

2026 年 12 月 30 日に確認。Caesium と JPEGmini にはウィンドウがあり、対応形式も多めです。Photo Archive Shrinker は JPG アーカイブ全体のためのツールで、元の写真を別の場所に移し、コマンド 1 つで戻せます。

速度テスト：2,400 万画素の写真 40 枚、340 MB。Photo Archive Shrinker は 4.9 秒で 40 MB、Caesium（コマンドライン版 1.5.0、品質 83）は 7.6 秒で 44 MB になりました。SSIMULACRA2 で測った画質はほぼ同じです。AMD Ryzen 5 5600X、Windows 11。

## よくある質問

**画質は落ちますか？** 少し落ちます。JPG の圧縮は元に戻せないため、大きく印刷する写真や再編集する写真は元のファイルを残してください。

**ディスクの空きが増えないのはなぜですか？** 元の写真がまだ残っているためです。写真を確認して `_originals` フォルダーを削除すると空きが増えます。

**RAW ファイルにも使えますか？** いいえ、JPG だけです。

**品質は選べますか？** はい。`--quality` で 60 から 95 まで指定できます。初期値は 80 です。

## その他の無料ツール

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ja.md): SD カードを 2 台のドライブにコピーし、全ファイルを検証
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ja.md): Lightroom Classic で露出とホワイトバランスを一括調整。自分の編集から学習
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ja.md): 書き出していない RAW 写真を見つけて別フォルダーへ移動
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ja.md): Android スマホの写真を USB で PC にコピーして検証
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ja.md): ADB で Android の不要アプリを無効化。root 不要、元に戻せます
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ja.md): root 化した LG webOS テレビのメモリを解放
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ja.md): 海外ラジオを PC で文字起こし。Claude 用 MCP サーバー付き
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ja.md): WordPress の固定ページと投稿の履歴を Git に保存

## 協力する

カメラの機種、JPG を書き出したソフト、表示されたメッセージを [issue](../../issues) でお知らせください。お客様の写真は投稿しないでください。

質問やアイデアは [Discussions](../../discussions) へどうぞ。

## ライセンス

[PolyForm Noncommercial 1.0.0](LICENSE)。 ご自身が有償で請け負う写真や動画の仕事も含め、無料で使えます。販売、サービスとしての提供、商用製品への組み込みを希望する場合は、事前に [issue](../../issues) でお問い合わせください。 Google, Adobe, Nikon とは関係のない独立したプロジェクトです。自己責任でご使用ください。 ZIP には libjxl の cjpegli が含まれ、独自の BSD ライセンスが適用されます。

バナーの写真 2 点（[メイン写真](https://pixabay.com/photos/bike-porto-portugal-3875191/)、[親指を立てた手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)）は Pixabay のもので、[Pixabay コンテンツライセンス](https://pixabay.com/service/license-summary/)が適用されます。
