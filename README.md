# 金瓶梅本體論 (The Plum in the Golden Vase Ontology)

基於 OWL 2 DL 本體構建的《金瓶梅》知識圖譜與純前端可視化閱讀平台，復刻自《三國演義本體論》專案架構。

## 項目特性
- 📚 多版本閱讀與公版語料庫（詞話本／崇禎本系公版原文，預留古本與評本接入結構）
- 🧑‍🤝‍🧑 人物、家族勢力、清河與京師地理、事件、權謀爭寵、器物食貨、詩詞曲牌、夢兆果報八大類實體知識庫
- 🔍 瀏覽器端本體過濾查詢，無需後端服務
- 🕸️ 西門府與清河縣人物關係力導向圖可視化
- 🗺️ 清河—東京—臨清輿地示意圖
- 📊 實體數據統計可視化
- 📝 版本異文 LCS 逐字比對（詞話本 vs 崇禎／張竹坡評本）
- ⚖️ 晚明社會與北宋託古虛實對照

## 技術棧
- HTML + Tailwind CSS + Vanilla JS
- ECharts 可視化
- OWL 2 DL 本體（Turtle 格式，`jpm-ontology.ttl`）
- 純靜態站點，可直接部署到 GitHub Pages

## 文件結構
```
├── index.html              # 站點首頁與本體論可視化平台
├── corpus.html             # 多版本語料庫閱讀與對讀頁
├── gaps.html               # 古本與評本版本缺口清單
├── jpm-ontology.ttl        # OWL 2 DL 本體規範文件（可導入 Protégé 等工具）
├── text.js                 # 百回完整正文數據（瀏覽器直讀）
├── data/
│   ├── jpm-data.js         # 核心結構化實體數據（版本、回目、人物、地理、大事）
│   ├── jpm-topics.js       # 專題擴充數據（家族勢力、事件譜、權謀、器物、詞曲、夢兆、評點、異文、虛實）
│   └── corpus-manifest.js  # 多版本語料庫與版本缺口清單
├── texts/                  # 公版古籍純文本（後續可擴充古本 OCR 與評本）
├── tools/                  # 公版文本抓取與數據生成腳本
└── assets/                 # 本地靜態依賴（Tailwind CSS、ECharts）
```

## 本地運行
建議在項目根目錄啟動任意本地靜態伺服器（如 `python -m http.server 8000`），訪問 `http://localhost:8000/index.html`（`corpus.html` 需透過 HTTP 載入 `texts/` 下語料文件）。

## License
MIT
