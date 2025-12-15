## Dropbox フォルダー構造レポート（GPT用）

### 1. 生成元の概要
- ルートパス: `C:\Users\luna2\Dropbox`
- 取得方法: PowerShell にて `tree /F` を実行し、Dropbox 配下すべてのフォルダーとファイルを列挙。
- 取得日時: 直近のスナップショット（`DropboxTree.txt` に保存）。

### 2. スナップショットファイル
- パス: `C:\Users\luna2\Dropbox\AssistantReports\DropboxTree.txt`
- 内容: `tree /F` の生出力。約 1000 行超で、すべてのサブフォルダーとファイルを含む。
- 目的: GPT がフォルダー構造を詳細に把握するための一次データ。

### 3. 再取得手順（将来の更新用）
PowerShell で実行:
```
cd "C:\Users\luna2\Dropbox"
tree /F > "C:\Users\luna2\Dropbox\AssistantReports\DropboxTree.txt"
```
- 上書き保存されるため、更新日の管理が必要ならファイル名に日付を付与する。

### 4. 補足情報
- Dropbox 設定ファイル: `C:\Users\luna2\Dropbox\.dropbox`（メタ情報のみ）。
- レポート置き場: すべて `AssistantReports` フォルダー内に集約。
- 現在の関連レポート:  
  - `Transformation_Report.md`（鑑定×コーチング×調律シナジー）  
  - `DropboxTree.txt`（フォルダー構造スナップショット）

### 6. 全体ツリー概要（代表階層のみ）
```
Dropbox
├─AI叡智
│  ├─プログラム資料（12ヶ月/Soul Shift ほか）
│  ├─鑑定・アイデンティティ系PDF/画像
│  ├─スライド・シナリオ・フォント
│  └─画像素材
├─帝王学
│  ├─契約書類
│  ├─干支/十二大従星/十大主星の図版
│  ├─算命学・鑑定系Excel
│  └─ミラ用
├─常笑チャプター（BNI関連スライド・議事・チェックリスト）
├─平さん（DRM/マーケ教材・FAXDM・特商法テンプレ）
├─康仁塾（陰陽五行・宿命資料、タイミング分析）
├─教会 / 易占 / 運命経営ラボ / 質問セールスマスター講座 / 赤間塾 / 雨宮 / 願望実現コーチング
│  └─各講座・ワーク・PDF/PPTX/画像
├─河合さんコンサル / 木村さん / 松崎悦子さん / 榎戸さん（案件別資料）
├─補助金 / 見積書 / 請求書 / 空請求書（事務系ドキュメント）
├─資料一式（1to1、ウィークリプレゼン、メインプレゼン、リファーラル、山元塾など）
├─総合鑑定（カルテ、フォーチュン、クライアント別フォルダー）
├─小栗さんコラボ / 激アツ起業塾 / 集客 ほかプロジェクト別
└─AssistantReports
   ├─DropboxTree.txt（全構造スナップショット）
   ├─Transformation_Report.md
   └─FolderStructure_Report.md（このファイル）
```

### 5. GPT への利用ヒント
- フォルダー構造を参照する際は `DropboxTree.txt` を開く。必要に応じて特定フォルダーだけ検索するにはテキスト内検索が有効。
- 最新状態が必要な場合は「3. 再取得手順」で再生成する。

