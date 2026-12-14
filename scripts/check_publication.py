"""Check the HTML actually served by GitHub Pages, including archived editions."""
from base64 import b64encode
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import subprocess


def check_files():
    # Check tracked source only. Never print a match or copy a credential into a log.
    marker = re.compile(
        rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----'
        rb'|(?<![a-zA-Z0-9_])(?:github_pat_|gh[pousr]_|sk-proj-|AKIA|ASIA|re_)[A-Za-z0-9_-]{20,}'
    )
    names = subprocess.check_output(['git', 'ls-files', '-z']).decode().split('\0')
    for name in filter(None, names):
        path = Path(name)
        if (path.is_symlink() or path.name.startswith(('.env', '.dev.vars')) or
                path.suffix in {'.pem', '.key', '.p12', '.pfx'}):
            raise SystemExit(f'公開用リポジトリに置けないファイルです {path}')
        if path.suffix.lower() not in {'.webp', '.jpg', '.png', '.woff2'} and marker.search(path.read_bytes()):
            raise SystemExit(f'認証情報に似た文字列を確認してください {path}')


BASE_POLICY = "default-src 'none'; base-uri 'none'; form-action 'none'; img-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com"
INDEX_SCRIPT = "ykgFPJ6srvMsjIMY5Og+1JWccNgdjQ+YMDr32mbOx0g="
SCRIPTS = {
    "research.html": "XA0+99ApydqbfZPeGSAKZENl/8RbgjTx+HyFh+ofXW4=",
    "findings.html": "e7mmkZyqelFftavS2WWWvfQdnZE+fh9ysAhoFsKeyPQ="
}
STYLES = {
    "padding-block:.65rem": "39HhXmaozEFPQMB9Im0gXNwtXQc5pL/RNg9aOaNAei4=",
    "margin-block: 1rem": "F5GzALGwhxkXQ4PYeaarPLutxzpBEkP6Byj3oH/gJGk=",
    "display: block; max-width: 100%; height: auto": "ZM6+ce6yyWbJQsYONttWLr9XIV5haSVxM9U6l6l7zV4="
}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.policies = []
        self.styles = set()
        self.scripts = []
        self.script = None
        self.referrer = None
        self.ids = set()
        self.questions = set()
        self.index_depth = 0
        self.index_links = []

    def require(self, ok, reason):
        if not ok:
            raise SystemExit(f'{self.path} {reason}')

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        anchor = a.get('id')
        if anchor:
            self.ids.add(anchor)
        if self.path == Path('findings.html') and tag == 'article':
            self.require(anchor, '研究の問いにIDを付けてください')
            self.questions.add(anchor)
        # Only collect entries inside #index-groups, excluding the close link.
        if self.path == Path('index.html') and tag == 'div' and (self.index_depth or anchor == 'index-groups'):
            self.index_depth += 1
        if self.index_depth and tag == 'a':
            self.index_links.append(a.get('href') or '')
        if tag == 'meta' and a.get('http-equiv', '').lower() == 'content-security-policy':
            self.policies.append(a.get('content'))
        if tag == 'meta' and a.get('name') == 'referrer':
            self.referrer = a.get('content')
        if tag in ('link', 'script', 'body', 'img'):
            self.require(self.policies, 'コンテンツの読み込み前に CSP が必要です')
        self.require(tag not in ('form', 'base', 'object', 'iframe', 'embed', 'style'), tag)
        self.require(not any(k.startswith('on') for k in a), 'インラインイベントを確認してください')
        if 'style' in a:
            self.require(a['style'] in STYLES, '未確認のスタイルです')
            self.styles.add(a['style'])
        if tag == 'script':
            self.require(not attrs, '外部スクリプトや属性を確認してください')
            self.script = ''

    def handle_data(self, data):
        if self.script is not None:
            self.script += data

    def handle_endtag(self, tag):
        if self.index_depth and tag == 'div':
            self.index_depth -= 1
        if tag == 'script' and self.script is not None:
            self.scripts.append(b64encode(sha256(self.script.encode()).digest()).decode())
            self.script = None

    def check(self):
        self.feed(self.path.read_text(encoding='utf-8'))
        self.close()
        policy = BASE_POLICY
        if self.styles:
            policy += "; style-src-attr 'unsafe-hashes'"
            for css, digest in STYLES.items():
                if css in self.styles:
                    policy += f" 'sha256-{digest}'"
        script = SCRIPTS.get(self.path.name)
        # The filter appears on the home page starting with edition 5.
        if self.path == Path('index.html') or re.fullmatch(r'versions/v([5-9]|[1-9][0-9]+)/index\.html', self.path.as_posix()):
            script = INDEX_SCRIPT
        self.require(self.script is None and self.scripts == ([script] if script else []),
                     'スクリプトの変更を確認してください')
        if script:
            policy += f"; script-src 'sha256-{script}'"
        self.require(self.policies == [policy], 'CSP を確認してください')
        self.require(self.referrer == 'no-referrer', '参照元の設定を確認してください')


def check_research_index(pages):
    home = pages[Path('index.html')]
    findings = Path('findings.html')
    home.require(findings in pages, '研究成果一覧がありません')
    home.require(home.index_links, '研究索引に項目がありません')
    indexed = set()
    for href in home.index_links:
        url = urlsplit(href)
        target = Path(unquote(url.path)) if url.path else home.path
        anchor = unquote(url.fragment)
        home.require(not url.scheme and not url.netloc and target in pages and anchor in pages[target].ids,
                     f'研究索引のリンク先を確認してください {href}')
        if target == findings:
            indexed.add(anchor)
    missing = pages[findings].questions - indexed
    home.require(not missing, '研究索引に未掲載の問いがあります ' + ', '.join(sorted(missing)))
    print(f'研究索引のリンク{len(home.index_links)}件と研究成果一覧の{len(pages[findings].questions)}問を確認しました')


if __name__ == '__main__':
    check_files()
    pages = sorted(Path('.').rglob('*.html'))
    if Path('index.html') not in pages:
        raise SystemExit('トップページがありません')
    current = {}
    for path in pages:
        page = Page(path)
        page.check()
        if 'versions' not in path.parts:
            current[path] = page
    check_research_index(current)
    print(f'{len(pages)} ページの公開設定を確認しました')
