# IF Observer 投稿作品處理工具

這是一個用於處理 IF 觀察員申請附件作品的自動化工具集。主要功能包括從 Google 表單匯出的 CSV 檔案中提取資訊，並將作品轉換成適當的文件格式。

## 功能說明

### 1. 取得作品標題與類型 (get_link_title.py)
- 從 CSV 檔案讀取作品連結
- 自動擷取雲端連結中的作品標題
- 根據標題判斷作品類型（詩/文）
- 輸出包含標題和類型的新 CSV 檔案

### 2. 產生文件檔案 (main.py)
- 讀取包含標題和類型的 CSV 檔案
- 將資料轉換成 HTML 格式
- 自動產生 Word 文件（.docx）
- 依作品類型分類儲存：
  - 文類作品：分散儲存在「文1」、「文2」、「文3」資料夾
  - 詩類作品：統一儲存在「詩」資料夾

## 使用方法
0. 從 google form 下載 csv 檔案, for example 20250120.csv

1. 取得作品標題：
```bash
python if_observer_exam/get_link_title.py 20250120.csv
```

2. 產生文件：
```bash
python if_observer_exam/main.py 20250120-output.csv
```

## 注意事項

- CSV 檔案必須包含以下欄位：
  - 尊姓大名（請填全名）
  - type（作品類型）
  - 5. 作品展示：（作品連結）
- 確保系統已安裝 `pandoc` 用於轉換文件格式
- 檔名中的括號字元會被轉換為連字號（-）

## 相依套件

- typer
- markdown2
- requests
- pandoc（系統需求）

## 錯誤處理

- 程式會顯示重複投稿者的警告訊息
- 若轉換過程發生錯誤，會拋出 ValueError
