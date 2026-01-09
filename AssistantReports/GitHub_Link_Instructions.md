## GitHub 連携手順（初回コミットまでの最短版）

前提: Windows/PowerShell、Gitインストール済み。

### 1. リモート準備
- GitHubでリポジトリを用意（新規または既存）。
- 認証方式を決める:
  - SSH推奨: `ssh-keygen -t ed25519 -C "you@example.com"` → `~/.ssh/id_ed25519.pub` を GitHub の SSH keys に登録。
  - もしくは PAT（Personal Access Token）を発行し、HTTPSパスワードとして使う。

### 2. ローカル設定
```powershell
cd "C:\Users\luna2\Dropbox\<プロジェクトフォルダ>"
git init            # 未初期化なら
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### 3. リモート追加
- SSH例:
```powershell
git remote add origin git@github.com:USERNAME/REPO.git
```
- HTTPS例:
```powershell
git remote add origin https://github.com/USERNAME/REPO.git
```

### 4. 初回コミット
```powershell
git add .
git commit -m "first commit"
git branch -M main   # ブランチ名を揃える（必要に応じて）
git push -u origin main
```
- HTTPSの場合、パスワード入力で PAT を使用。
- SSHの場合、初回に鍵パスフレーズ入力が求められることがあります。

### 5. よくある詰まりポイント
- 公開鍵の登録忘れ／PAT未設定
- ブランチ名不一致（main/master）
- 2FA有効時は必ず PAT を使う

これでローカルとGitHubの基本連携が完了します。

