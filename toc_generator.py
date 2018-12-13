import collections
import os
from urllib.parse import quote

ignored_files = {'Home.md'}
main_link = 'https://github.com/demiurg906/kotlin/wiki/'
res_filename = '_Sidebar.md'
toc_head = '# Содержание'
max_level = 3


TAB = '  '


def find_md_files():
    files = []
    for file in os.listdir(os.curdir):
        if file.endswith('.md') and not file.startswith('_') and file not in ignored_files:
            files.append(file)
    files.sort()
    return files


def get_level(line: str) -> int:
    counter = -1
    for c in line:
        if c == '#':
            counter += 1
        else:
            break
    if counter < 0:
        raise ValueError()
    return counter


def get_header(line: str) -> str:
    return line.split(' ', 1)[1].strip()


def make_anchor(header: str) -> str:
    return quote(header.lower().replace(" ", "-"))


if __name__ == '__main__':
    toc = collections.OrderedDict()
    for filename in find_md_files():
        headers = []
        with open(filename) as f:
            for line in f:
                if line.startswith('#'):
                    headers.append((get_level(line), get_header(line)))
        toc[filename] = headers

    with open(res_filename, 'w') as f:
        if toc_head != '':
            f.write(toc_head)
            f.write('\n\n')
        for filename, headers in toc.items():
            for level, header in headers:
                if level >= max_level:
                    continue
                link = f'{main_link}{quote(filename[:-3])}#{make_anchor(header)}'
                f.write(f'{TAB * level}- [{header}]({link})\n')
