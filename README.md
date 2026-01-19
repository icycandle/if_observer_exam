# IF Observer 投稿作品處理工具

這是一個用於處理 IF 觀察員申請附件作品的自動化工具集。主要功能包括從 Google 表單匯出的 CSV 檔案中提取資訊，並將作品轉換成適當的文件格式。

## 功能說明

### 1. 取得作品標題與類型 (get_link_title.py)
- 從 CSV 檔案讀取作品連結（欄位名稱：`作品展示`）
- 自動擷取雲端連結中的作品標題
- 根據標題判斷作品類型（詩/文）：
  - **文類**：標題包含「小說」、「散文」、「小品文」或「非虛構」
  - **詩類**：標題包含「詩」
- 輸出包含標題和類型的新 CSV 檔案（檔名格式：`原檔名-output.csv`）

### 2. 產生文件檔案 (main.py)
- 讀取包含標題和類型的 CSV 檔案（需先執行步驟 1）
- 將資料轉換成 HTML 格式（中間檔案會自動刪除）
- 使用 pandoc 將 HTML 轉換為 Word 文件（.docx）
- 依作品類型分類儲存：
  - 文類作品：分散儲存在「文1」、「文2」、「文3」資料夾
  - 詩類作品：統一儲存在「詩」資料夾
- 檔案命名格式：`{編號}-{申請人姓名}.docx`（編號依作品類型分別計算）

## 使用方法
0. 從 google form 下載 csv 檔案, for example 20250120.csv

1. 取得作品標題：
```bash
poetry run python if_observer_exam/get_link_title.py 20250120.csv
```
此步驟會產生 `20250120-output.csv` 檔案

2. 產生文件：
```bash
poetry run python if_observer_exam/main.py 20250120-output.csv
```

## 注意事項

- **步驟 1 的 CSV 檔案**必須包含以下欄位：
  - `作品展示`：作品連結（Google 雲端硬碟連結）
- **步驟 2 的 CSV 檔案**（即步驟 1 的輸出檔案）必須包含以下欄位：
  - `申請人姓名`：申請人的全名
  - `type`：作品類型（由步驟 1 自動產生，值為「文」或「詩」）
  - 其他欄位：時間戳記、電子郵件地址、慣用暱稱、臉書個人網址、自我介紹、創作履歷、入會動機與期待、目前最想研究的理論或知識、作品展示等
- 確保系統已安裝 `pandoc` 用於轉換文件格式
- 檔名中的括號字元會被轉換為連字號（-）
- 程式會檢查並警告重複投稿者（相同姓名出現多次）

## 相依套件

使用 Poetry 管理相依套件，執行前請先安裝：
```bash
poetry install
```

### Python 套件
- typer
- markdown2（含 extras）
- requests

### 系統需求

本專案需要以下系統指令，需另行安裝：

#### pandoc
用於將 HTML 轉換為 Word 文件（.docx）格式。

**安裝方式：**

- **macOS**（使用 Homebrew）：
  ```bash
  brew install pandoc
  ```

- **Ubuntu/Debian**：
  ```bash
  sudo apt-get install pandoc
  ```

- **Windows**（使用 Chocolatey）：
  ```bash
  choco install pandoc
  ```

- **其他平台**：請參考 [pandoc 官方安裝指南](https://pandoc.org/installing.html)

**驗證安裝：**
```bash
pandoc --version
```

## 錯誤處理

- 程式會顯示重複投稿者的警告訊息
- 若轉換過程發生錯誤，會拋出 ValueError
