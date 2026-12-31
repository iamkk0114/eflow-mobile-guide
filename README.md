# 簽核系統教學網

給同事的教學網站，三頁：

| 頁面 | 檔案 | 原始檔 |
|---|---|---|
| 註冊與安裝（安卓、iPhone、電腦 Chrome） | `index.html` | eflow repo 的 `docs/mobile-enroll-guide.html`，用 `tools/sync_from_eflow.py` 轉過來（換成正式網址、加上方選單與三段教學影片）。**不要直接改 index.html**，改 eflow 那份再同步。 |
| 使用說明 | `usage.html`、`img/usage/` | 只在這裡。截圖用 eflow 的測試資料（虛構名單）跑出來的。 |
| 系統架構（給同仁看的簡化版） | `architecture.html` | 只在這裡。不放內網 IP、主機名稱、路徑、帳號等內部資訊。 |

共用樣式在 `site.css`（index.html 的樣式在它自己的檔案裡）。

網頁：https://iamkk0114.github.io/eflow-mobile-guide/

同步註冊教學：

```bash
python3 tools/sync_from_eflow.py ../eflow/docs/mobile-enroll-guide.html
```

這個 repo 是公開的，任何人都看得到：不要放真實員工、客戶、金額資料，也不要放內部網路與主機資訊。
