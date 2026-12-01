# コメント駆動スライド開発 サンプル設定一式

Google Antigravity で Google スライドのコメント駆動編集を試すための最小構成サンプルです。

## ファイル構成

- `AGENTS.md`: 運用前提とセキュリティ制約（常時読み込み）
- `.agents/rules/slide-rules.md`: コメント振り分けと表記・デザイン規約（同じ指摘が出たら追記）
- `.agents/skills/slide-comment-editor/SKILL.md`: 巡回・編集・サムネイル確認・返信の手順
- `.agents/hooks.json` / `.agents/hooks/guard.py`: 削除・共有権限変更・機密参照を防ぐ `PreToolUse` フック

## 使い方

1. Antigravity に公式プラグイン（Google Slides / Google Drive）を追加します（CLI なら `agy plugin install gslides` と `agy plugin install gdrive`）。
2. このフォルダ（`comment-driven-slide-creation/`）内の `AGENTS.md` と `.agents/` をスライド作業用フォルダへコピーします。
3. チャットで「5 分おきに `<スライドの URL>` のコメントを確認して、必要に応じて修正して（最大 12 回まで）」と指示します。
