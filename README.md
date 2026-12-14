# zh-tw-lint

檢查繁體中文文件裡的中國大陸用語，建議改成台灣常用說法。

適合用在 README、產品文件、部落格文章和開源專案文件，特別是從簡體中文翻譯、或用 AI 產生初稿之後的校對。

## 範例

輸入：

```text
這個軟件的視頻質量很好，用戶可以在線觀看。
```

輸出：

```text
examples/demo.md:1: 軟件 -> 軟體
examples/demo.md:1: 視頻 -> 影片
examples/demo.md:1: 質量 -> 品質
examples/demo.md:1: 用戶 -> 使用者
examples/demo.md:1: 在線 -> 線上
```

## 使用方式

需要 Python 3.10 以上，不需要安裝其他套件。

```bash
python3 zh_tw_lint.py README.md
python3 zh_tw_lint.py docs/ notes.md
python3 zh_tw_lint.py --fix README.md
python3 zh_tw_lint.py --ignore-file .zh-tw-lint-ignore README.md
```

有找到建議修改的詞彙時，程式會以結束碼 `1` 結束，方便接進 CI。
沒有找到時，結束碼為 `0`。

## 詞彙表

詞彙放在 `terms.json`，格式是「建議修改的詞彙: 台灣常用說法」。
目前詞彙表有 101 個詞彙。歡迎送 Pull Request 補充新詞彙，請在 PR 說明裡附上例句，詳見 `CONTRIBUTING.md`。

## 規劃

- [x] 支援忽略清單（例如專有名詞不要檢查）
- [x] 支援 `--fix` 自動修正
- [ ] 發布到 PyPI
- [ ] 提供 GitHub Action

## 授權

MIT
