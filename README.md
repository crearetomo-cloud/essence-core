# essence-core

**理念・判断軸・設計思想の母艦**

このリポジトリは、crearetomo-cloudの核となる理念と実装を統合管理するモノレポです。

## 📁 プロジェクト構成

```
essence-core/
├── interview-project/     # 経営者インタビュー／鑑定連携
├── cursor-project/        # Cursor × GPT × 指示書系
├── AssistantReports/      # レポート生成・分析系
└── README.md             # このファイル
```

## 🎯 各プロジェクトの役割

### interview-project
経営者の「意思決定の軸」と「未来への在り方」を対話で言語化し、記録として残すプロジェクト。

- 目的：インタビュー後に、プロフィール・記事・紹介用文章として使える形に整えて渡す
- フォルダ構造：
  - `docs/`：依頼文、許諾、運用フロー
  - `playbooks/`：質問設計・進行・文章化の型
  - `content/`：案件ごとの成果物（1社=1フォルダ）
  - `assets/`：画像・音声素材

### cursor-project
Points of You × ミラ（MIRA）プロジェクト。コーチングを再現性・継続性・進化性を持つ「唯一無二のサービス」へ昇華させる仕組み。

- 目的：クライアント自身の潜在意識・在り方・人生・経営の転換点を"本人の言葉"で可視化
- 核となる思想：解釈しない、誘導しない、正解を与えない

### AssistantReports
レポート生成・分析系のプロジェクト。AI（Cursor / ChatGPT）と共に作った思考・構造・レポートを未来の自分と仲間に引き継ぐための保管庫。

- **DropboxTree.txt**: Dropbox全体の構造メモ
- **FolderStructure_Report.md**: 思考と情報の整理ルール
- **Transformation_Report.md**: 思考・在り方・変容の記録
- **TOMO_OS_Reports.md**: 私自身のOS（価値観・判断軸）
- **GitHub_Link_Instructions.md**: GitHub連携手順

使い方：
- 思考が散らかったら、ここに戻る
- AIと対話した成果物はここに保存する
- 未来の自分が「迷わない」ための地図として使う

## 🌟 基本思想

- **Cursor × GPT × 人の叡智**で進化させていく
- 理念・判断軸・設計思想を母艦として統合管理
- 各プロジェクトは独立しながらも、核となる思想を共有

## 🔄 元リポジトリ

このリポジトリは以下の3つのリポジトリを統合したものです：

- [crearetomo-cloud/interview-project](https://github.com/crearetomo-cloud/interview-project)
- [crearetomo-cloud/cursor-project](https://github.com/crearetomo-cloud/cursor-project)
- [crearetomo-cloud/AssistantReports](https://github.com/crearetomo-cloud/AssistantReports)

---

*最終更新: 2025年1月*
