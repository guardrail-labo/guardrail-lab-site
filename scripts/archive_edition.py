"""Freeze the published reading set before changing a research question."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

PAGES = ("index.html", "overview.html", "report.html", "context-selection.html",
         "findings.html", "mode-comparison.html")
RESOURCES = ("implementation-guide.md", "assets/style.css", "assets/mode-comparison.css",
             "assets/context-selection-related-files.png", "assets/guardrail-mode-comparison.json")


def archived_page(source, edition, name):
    # The archive has its own pages and assets. Only cross-edition links leave it.
    html = re.sub(r'((?:href|src)=")(?:\./)?versions/', r'\1../', source)
    html = html.replace("<head>", '<head>\n  <meta name="robots" content="noindex">', 1)
    banner = (f'<aside class="shell archive-banner" aria-label="保存版">'
              f'第{edition}版の保存資料　<a href="../index.html#v{edition}">この版の研究の問い</a>'
              f'　<a href="../../{name}">最新版を読む</a></aside>')
    if '<main ' not in html:
        raise ValueError(f"{name}: main 要素を確認してください")
    return html.replace('<main ', banner + '\n  <main ', 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edition', type=int, help='保存する版の番号')
    parser.add_argument('commit', help='保存する公開版のコミット')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]

    def git(*params):
        return subprocess.check_output(['git', *params], cwd=root)

    commit = git('rev-parse', '--verify', '--end-of-options', args.commit + '^{commit}').decode().strip()
    destination = root / 'versions' / f'v{args.edition}'
    if args.edition < 3 or destination.exists():
        parser.error("既存の保存版は上書きできません")
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        archive = Path(temp) / destination.name
        names = PAGES
        if git('ls-tree', '--name-only', commit, '--', 'roadmap.html').strip():
            names += ('roadmap.html',)
        pages = {name: git('show', f'{commit}:{name}').decode() for name in names}
        downloads = set(re.findall(r'href="\./(downloads/v[0-9.]+/rules\.md)"', pages['index.html']))
        for name in names + RESOURCES + tuple(sorted(downloads)):
            if name in pages:
                content = archived_page(pages[name], args.edition, name).encode()
            else:
                content = git('show', f'{commit}:{name}')
            out = archive / name
            out.parent.mkdir(exist_ok=True, parents=True)
            out.write_bytes(content)
        (archive / 'source.txt').write_text(commit + '\n', encoding='utf-8')
        archive.rename(destination)
    print(f"第{args.edition}版を保存しました。versions/index.html のリンクと問いを更新してください。")


if __name__ == '__main__':
    main()
