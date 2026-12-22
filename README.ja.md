# Andarium-GApps

[English](README.md)
[Web版で変換する](https://aujs1bzd.github.io/Andarium-GApps/) · ブラウザ内で処理します。Chromiumで検証済み、iPhoneのSafariでは未検証です。


Android 17（API 37）ARM64版の[Andarium](https://github.com/imxieyi/Kernarium)向けに、手元でMagiskモジュールを作る非公式ツールです。Google、Andarium、MindTheGappsとは提携していません。

Google Play開発者サービスをEROFS形式のAPEXから取り出し、Playストア、Googleサービスフレームワーク、Partner Setupと一緒に特権アプリとして配置します。配布元と構成が異なるため、起動、ログイン、ダウンロード、更新に失敗する可能性があります。端末認証や整合性検査を回避する機能はありません。

## 実機での動作報告 · v0.1 · 2026年12月22日

GitHub配布のIPA版でRootを有効にしたiPhone 1台で、Google Playストアが起動し、おすすめアプリが表示されました。YouTubeも動作したとの報告があります。動画再生、課金、再起動後のログイン維持は個別に確認できていません。

<p align="center"><img src="docs/andarium-play-store.jpg" width="320" alt="iOSのアプリ切り替え画面に表示されたAndariumとGoogle Playストア"></p>

## ビルド

Linux、Python 3.11以上、erofs-utils（1.8.6で確認）を使います。[MindTheGapps 17 ARM64の指定版](https://github.com/MindTheGapps/17.0.0-arm64/releases/tag/MindTheGapps-17.0.0-arm64-20261127_104311)を利用する権利がある場合に、一般ユーザーで実行してください。

```sh
python3 build.py /path/to/MindTheGapps-17.0.0-arm64-20261127_104311.zip
```

入力と抽出した14ファイルのSHA-256、XML構文、APKとZIPの整合性をオフラインで検査します。成功すると dist/Andarium-GApps-v0.1.zip を作成または置換します。生成物の再配布は避け、Issueにもバイナリやアカウント情報を添付しないでください。

## 検証と復旧

1. データをバックアップし、初期状態の検証専用プロファイルでRootを有効化します。先にAndariumのセーフモードが使えることを確認します。
2. 生成したZIPだけをAndroidへ転送し、Magiskの「モジュール」からストレージ内のZIPを選んで再起動します。元の配布ZIPは選択しないでください。
3. OSとストアの起動を確認し、必要ならテストアカウントで検証します。報告にはAndariumとMagiskのバージョン、各段階の成否を記載してください。
4. 起動できない場合はAndariumのセーフモードでモジュールを無効化し、MagiskからAndarium GApps Labを削除して再起動します。復旧できない場合は検証用プロファイルを破棄します。

MITライセンスは自作部分にのみ適用されます。第三者のバイナリは含まず、利用許諾も付与しません。
