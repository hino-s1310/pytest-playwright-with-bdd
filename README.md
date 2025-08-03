# Test Automation Framework with Playwright and pytest-bdd

pytest-palywrightとpytest-bddを使ってE2E自動テストを実装するプロジェクト
Streamlitで実行データを可視化します。

## 特徴

- **async/await対応**: 非同期処理による高速なテスト実行
- **BDD（Behavior Driven Development）**: Gherkin記法による可読性の高いテスト
- **Page Object Model**: 保守性の高いテストコード
- **Docker対応**: 簡単な環境構築
- **CI/CD対応**: GitHub Actionsによる自動テスト実行

## 開発ルール

### ブランチ戦略

#### ブランチ命名規則

```
main                    # 本番環境用（保護ブランチ）
develop                 # 開発環境用（保護ブランチ）
feature/機能名          # 新機能開発
bugfix/バグ修正名       # バグ修正
hotfix/緊急修正名       # 緊急修正
release/バージョン名    # リリース準備
```

#### ブランチ作成ルール

1. **featureブランチ**
   ```bash
   git checkout -b feature/add-login-test
   ```
   - 新機能追加時
   - テストケース追加時
   - ページオブジェクト追加時

2. **bugfixブランチ**
   ```bash
   git checkout -b bugfix/fix-login-validation
   ```
   - テスト失敗の修正
   - セレクター修正
   - テストロジック修正

### コミットルール

#### コミットメッセージ形式

```
<type>(<scope>): <subject>

<body>

<footer>
```

#### タイプ（Type）

- **feat**: 新機能追加
- **fix**: バグ修正
- **docs**: ドキュメント更新
- **style**: コードスタイル修正（機能に影響なし）
- **refactor**: リファクタリング
- **test**: テスト追加・修正
- **chore**: ビルドプロセス・ツール修正

#### スコープ（Scope）

- **test**: テスト関連
- **ci**: CI/CD関連
- **deps**: 依存関係
- **docker**: Docker関連
- **docs**: ドキュメント

#### コミット例

```bash
# 新機能追加
git commit -m "feat(test): add login page test scenarios

- Add login success test case
- Add login failure test case
- Update login page object methods

Closes #123"

# バグ修正
git commit -m "fix(test): fix login selector for new UI

- Update email input selector
- Update password input selector
- Fix login button selector

Fixes #456"

# ドキュメント更新
git commit -m "docs: update README with GitHub Actions

- Add CI/CD pipeline documentation
- Add development rules
- Update setup instructions"

# リファクタリング
git commit -m "refactor(test): improve page object structure

- Extract common header component
- Optimize async/await usage
- Improve error handling"
```

#### コミット前チェックリスト

- [ ] テストが通ることを確認
- [ ] コードスタイルを統一
- [ ] 不要なファイルを削除
- [ ] コミットメッセージを適切に記述
- [ ] 関連するIssue番号を記載

### プルリクエストルール

#### PR作成時のチェックリスト

- [ ] 適切なブランチ名を使用
- [ ] 明確なPRタイトルを設定
- [ ] 変更内容を詳細に記述
- [ ] 関連するIssueをリンク
- [ ] テストが通ることを確認
- [ ] レビュー依頼を適切な人に送信

#### PRテンプレート

```markdown
## 変更内容
- 

## 変更理由
- 

## テスト内容
- [ ] 新規テスト追加
- [ ] 既存テスト修正
- [ ] 手動テスト実行

## 関連Issue
- 

## スクリーンショット（UI変更時）
- 

## チェックリスト
- [ ] コードレビュー完了
- [ ] テスト実行完了
- [ ] ドキュメント更新
- [ ] セキュリティチェック完了
```

## 環境構築

### Dockerを使用した環境構築（推奨）

```bash
# テスト実行
docker-compose up --build

# 特定のテストファイルのみ実行
docker-compose run --rm test-automation pytest tests/steps/test_login.py -v

# 特定のテストケースのみ実行
docker-compose run --rm test-automation pytest -k "test_login" -v
```

### ローカル環境での構築

```bash
# 依存関係のインストール
pip install -r requirements.txt

# Playwrightブラウザのインストール
playwright install chromium

# テスト実行
pytest -v
```

## GitHub Actions

このプロジェクトはGitHub Actionsで自動テストを実行します。

### ワークフロー

1. **E2E Test Automation** (`.github/workflows/test.yml`)
   - プッシュ/プルリクエスト時に実行
   - 毎日午前2時にスケジュール実行
   - Python環境とDocker環境の両方でテスト実行

2. **Release Test** (`.github/workflows/release.yml`)
   - リリース作成時に実行
   - リリース品質の保証

3. **Security Check** (`.github/workflows/security.yml`)
   - セキュリティスキャン実行
   - 依存関係の脆弱性チェック

### 実行トリガー

- **Push**: main/developブランチへのプッシュ
- **Pull Request**: main/developブランチへのPR
- **Schedule**: 定期実行（毎日/毎週）
- **Release**: リリース作成時

### アーティファクト

テスト実行後、以下のアーティファクトが生成されます：

- **テスト結果**: HTMLレポート、スクリーンショット
- **セキュリティレポート**: Bandit、Safetyレポート
- **Dockerテスト結果**: コンテナ環境でのテスト結果

## テスト結果

- テスト結果: `test-results/` ディレクトリ
- HTMLレポート: `reports/report.html`

## プロジェクト構造

```
├── components/          # 共通コンポーネント
├── pages/              # ページオブジェクト
├── tests/
│   ├── features/       # Gherkinファイル
│   └── steps/          # テストステップ
├── .github/workflows/  # GitHub Actions設定
├── conftest.py         # pytest設定
├── pytest.ini          # pytest設定
├── requirements.txt     # 依存関係
├── Dockerfile          # Docker設定
└── docker-compose.yml  # Docker Compose設定
```

## 非同期処理について

このプロジェクトは`async/await`を使用した非同期処理に対応しています：

- **高速実行**: 非同期処理によりテスト実行時間を短縮
- **効率的なリソース使用**: ブラウザ操作の待機時間を有効活用
- **スケーラビリティ**: 並行テスト実行が可能

## CI/CDパイプライン

### 自動化されたプロセス

1. **コードプッシュ** → 自動テスト実行
2. **プルリクエスト** → 品質チェック + セキュリティスキャン
3. **リリース作成** → 完全テストスイート実行
4. **定期実行** → 回帰テスト + セキュリティ監視

### 品質保証

- ✅ 自動テスト実行
- ✅ セキュリティスキャン
- ✅ 依存関係チェック
- ✅ テストレポート生成
- ✅ アーティファクト保存

## 開発ワークフロー

### 1. 新機能開発

```bash
# 1. developブランチからfeatureブランチを作成
git checkout develop
git pull origin develop
git checkout -b feature/add-new-test

# 2. 開発・テスト実装
# ... コード実装 ...

# 3. テスト実行
pytest -v

# 4. コミット
git add .
git commit -m "feat(test): add new login test scenarios"

# 5. プッシュ・PR作成
git push origin feature/add-new-test
# GitHubでPR作成
```

### 2. バグ修正

```bash
# 1. developブランチからbugfixブランチを作成
git checkout develop
git checkout -b bugfix/fix-selector-issue

# 2. 修正実装
# ... 修正コード ...

# 3. テスト実行
pytest -v

# 4. コミット
git commit -m "fix(test): fix login selector for new UI"

# 5. プッシュ・PR作成
git push origin bugfix/fix-selector-issue
```

### 3. リリース準備

```bash
# 1. developブランチからreleaseブランチを作成
git checkout develop
git checkout -b release/v1.2.0

# 2. 最終テスト実行
pytest -v

# 3. バージョン更新
# ... バージョン番号更新 ...

# 4. コミット
git commit -m "chore(release): prepare v1.2.0 release"

# 5. プッシュ・PR作成
git push origin release/v1.2.0
```

## 品質管理

### コードレビュー基準

- **機能性**: 要件を満たしているか
- **保守性**: コードが理解しやすいか
- **テスト性**: テストが適切に実装されているか
- **セキュリティ**: セキュリティリスクがないか
- **パフォーマンス**: 非同期処理が適切か

### テスト品質基準

- **カバレッジ**: 重要な機能をカバーしているか
- **信頼性**: テストが安定して実行されるか
- **可読性**: テストが理解しやすいか
- **保守性**: テストが変更に強いか
