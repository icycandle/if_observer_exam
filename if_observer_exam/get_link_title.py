import csv
import re

import requests
import typer


def main(file_name: str):
    title_list = []
    with open(file_name, 'r') as file:
        csv_reader = csv.DictReader(file)
        fieldnames = csv_reader.fieldnames

        with open(file_name.replace('.csv', '-output.csv'), 'w') as file:
            csv_output = csv.DictWriter(file, list(fieldnames) + ['title', 'type'])
            csv_output.writeheader()

            for row in csv_reader:
                link = row['5. 作品展示：']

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
