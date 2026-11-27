# Freeboard 網站（App Store 送審用公開頁面）

純靜態 HTML＋CSS，無追蹤、無 cookie、無第三方腳本。發布於 GitHub Pages（main 根目錄）。

## 改名
App 名稱集中在 `build.py` 最上方的 `NAME_ZH`、`NAME_EN`。
1. 修改這兩個常數。
2. 執行 `python3 build.py` 重新產生 `*.html` 與 `en/*.html`。
3. 若 repo 名稱也要換，同步修改 `build.py` 的 `ISSUES` 網址與本 README。
4. 圖示：替換 `assets/icon-512.png`、`assets/icon-180.png`。

頁面文字（隱私權政策、條款、FAQ）也都在 `build.py`，修改後務必重新產生並更新 `UPDATED` 日期。

## 網址
- 首頁：https://adamsadsl.github.io/freeboard-site/
- 隱私權政策：https://adamsadsl.github.io/freeboard-site/privacy.html
- 支援：https://adamsadsl.github.io/freeboard-site/support.html
- 使用條款：https://adamsadsl.github.io/freeboard-site/terms.html
- 英文版：`/en/` 下同名頁面
