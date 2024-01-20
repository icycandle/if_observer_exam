import csv
import os
from collections import defaultdict

import typer
from markdown2 import Markdown


def data_to_md(row: dict, key: str) -> str:
    value = row[key].strip()
    if value.startswith('http'):
        return f'##{key}\n\n[{value}]({value})'

    return f'##{key}\n\n{value}'


def zero():
    return 0


def get_target_directory(art_type: str, index: int) -> str:
    if art_type == '文':
        new_i = index % 3 + 1
        return f'{art_type}{new_i}'
    return f'{art_type}'


def main(csv_file: str):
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

            name = row['尊姓大名（請填全名）']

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
