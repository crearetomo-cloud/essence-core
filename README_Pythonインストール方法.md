# Pythonのインストール方法

## WindowsでのPythonインストール手順

### 方法1: Microsoft Storeからインストール（推奨）

1. Microsoft Storeを開く
2. 「Python 3.12」または「Python 3.11」を検索
3. 「インストール」をクリック
4. インストールが完了したら、PowerShellまたはコマンドプロンプトを再起動

### 方法2: 公式サイトからインストール

1. https://www.python.org/downloads/ にアクセス
2. 「Download Python 3.x.x」をクリック（最新版をダウンロード）
3. ダウンロードしたインストーラーを実行
4. **重要**: インストール時に「Add Python to PATH」にチェックを入れる
5. 「Install Now」をクリック
6. インストールが完了したら、PowerShellまたはコマンドプロンプトを再起動

### インストール確認

PowerShellまたはコマンドプロンプトで以下を実行：

```powershell
python --version
```

または

```powershell
py --version
```

バージョン番号が表示されれば、インストール成功です。

## openpyxlのインストール

Pythonがインストールされたら、以下のコマンドを実行してopenpyxlをインストールしてください：

```powershell
pip install openpyxl
```

## Excelファイルの作成

openpyxlのインストールが完了したら、以下のコマンドでExcelファイルを作成できます：

```powershell
python create_workbook.py
```

これで `オリジナル自己理解ワークブック.xlsx` が作成されます。


