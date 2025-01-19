import csv
import os
from collections import defaultdict

import typer
from markdown2 import Markdown


def data_to_md(row: dict, key: str) -> str:
    """
    將 CSV 資料轉換為 Markdown 格式。

    Args:
        row (dict): CSV 的一行資料
        key (str): 欄位名稱

    Returns:
        str: 轉換後的 Markdown 文字
        如果值是網址，則轉換為 Markdown 連結格式
        否則直接以標題形式呈現
    """
    value = row[key].strip()
    if value.startswith('http'):
        return f'##{key}\n\n[{value}]({value})'

    return f'##{key}\n\n{value}'


def zero():
    return 0


def get_target_directory(art_type: str, index: int) -> str:
    """
    根據作品類型和索引決定儲存目錄。

    Args:
        art_type (str): 作品類型（'文' 或 '詩'）
        index (int): 作品索引編號

    Returns:
        str: 目標目錄名稱
        - 文類作品：分散在「文1」、「文2」、「文3」資料夾
        - 詩類作品：統一存在「詩」資料夾
    """
    if art_type == '文':
        new_i = index % 3 + 1
        return f'{art_type}{new_i}'
    return f'{art_type}'


def main(csv_file: str):
    """
    處理包含作品資訊的 CSV 檔案，將內容轉換為 Word 文件。

    Args:
        csv_file (str): 輸入的 CSV 檔案名稱

    功能：
    1. 讀取 CSV 檔案內容
    2. 將資料轉換為 HTML 格式
    3. 使用 pandoc 將 HTML 轉換為 Word 文件
    4. 依作品類型分類儲存
    5. 檢查重複投稿者

    Raises:
        ValueError: 當轉換過程發生錯誤時

    csv headers:
        時間戳記,電子郵件地址,申請人姓名,慣用暱稱（非必填）,臉書個人網址,自我介紹,創作履歷,入會動機與期待,目前最想研究的理論或知識,作品展示
    """
    markdown = Markdown(extras={
        'nofollow': True,
        'target-blank-links': True
    })

    art_type_index_map = defaultdict(zero)
    name_counter = defaultdict(zero)

    with open(csv_file) as f:
        reader = csv.DictReader(f)
        keys = reader.fieldnames
        for row in reader:
            md_text = '\n\n'.join([
                data_to_md(row=row, key=key)
                for key in keys
            ])

            result_html = markdown.convert(md_text)

            art_type = row['type']
            if not art_type:
                raise ValueError(row)
            art_type_index_map[art_type] += 1

            print(f'{art_type=}')

            name = row['申請人姓名']

            # escape char for shell command
            name = name.replace('(', '-').replace(')', '-').strip()
            name_counter[name] += 1

            target_dir = get_target_directory(
                art_type=art_type, index=art_type_index_map[art_type]
            )
            os.makedirs(target_dir, exist_ok=True)

            filename = f'{target_dir}/{name}.html'

            with open(filename, 'w') as f:
                f.write(result_html)

            index = art_type_index_map[art_type]
            docx_filename = f'{target_dir}/{index}-{name}.docx'
            html_to_docx_cmd = f'pandoc  -f html+smart -t docx {filename} -o {docx_filename}'
            cmd_exit_code = os.system(html_to_docx_cmd)
            if cmd_exit_code:
                raise ValueError(row)

            # check filename exists
            if os.path.exists(docx_filename):
                # remove html file
                os.remove(filename)

        for key, value in name_counter.items():
            if value > 1:
                print(f'count warning >>> {key}: {value}')


if __name__ == "__main__":
    typer.run(main)
