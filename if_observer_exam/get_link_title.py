import csv
import re

import requests
import typer


def main(file_name: str):
    """
    處理投稿作品的 CSV 檔案，從雲端連結中擷取作品標題並判斷作品類型。

    Args:
        file_name (str): 輸入的 CSV 檔案名稱

    功能：
    1. 讀取 CSV 檔案中的作品連結
    2. 從連結擷取作品標題
    3. 根據標題判斷作品類型（詩/文）
    4. 產生新的 CSV 檔案，包含原始資料及新增的標題和類型欄位

    Raises:
        ValueError: 當 CSV 檔案缺少必要欄位時
    """
    title_list = []
    required_fields = ['作品展示']
    
    with open(file_name, 'r') as file:
        csv_reader = csv.DictReader(file)
        fieldnames = csv_reader.fieldnames
        
        # 驗證必要欄位是否存在
        missing_fields = [field for field in required_fields if field not in fieldnames]
        if missing_fields:
            raise ValueError(f"CSV 檔案缺少必要欄位：{', '.join(missing_fields)}")
        
        title_list = []
        with open(file_name.replace('.csv', '-output.csv'), 'w') as file:
            csv_output = csv.DictWriter(file, list(fieldnames) + ['title', 'type'])
            csv_output.writeheader()

            for row in csv_reader:
                link = row['作品展示']

                response = requests.get(link)
                # <meta itemprop="name" content="［小說］鐵路(節錄)_林立 - 林立.docx">
                re_result = re.findall(r'<meta itemprop="name" content="([^"]{5,128})">', response.text)
                title = re_result[0] if re_result else ""
                title_list.append(title)

                row['title'] = title

                row['type'] = ""
                if (
                        '小說' in title
                        or '散文' in title
                        or '小品文' in title
                        or '非虛構' in title
                ):
                    row['type'] = '文'
                elif '詩' in title:
                    row['type'] = '詩'

                csv_output.writerow(row)


if __name__ == "__main__":
    typer.run(main)
