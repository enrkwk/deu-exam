# -*- coding: utf-8 -*-
"""빅데이터 이론 페이지의 '실행 결과' 차트를 만듭니다 (한 번만 돌리면 됨, 결과 파일은 저장소에 커밋).

- Ch12 (Section 01~04 노트북): 노트북에 저장된 실제 출력 그림(PNG)과 폴리엄 지도(HTML)를 그대로 꺼냄.
- Ch11 (출력이 없는 노트북): 예제 코드를 그대로 실행해 그림을 만듦 (seaborn · plotly · kaleido 필요,
  UCI 데이터를 내려받음).

결과: assets/img/bigdata/<장id>-<단계>-<코드>.png , assets/bigdata/<장id>-<단계>-<코드>.html
build_bigdata.py가 이 파일이 있으면 해당 코드 바로 아래에 붙입니다.

실행: python -X utf8 scripts/build_bigdata_figs.py   (저장소 루트에서)
"""
import base64, glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bigdata_content import CHAPTERS

IMG = os.path.join(ROOT, 'assets', 'img', 'bigdata')
MAP = os.path.join(ROOT, 'assets', 'bigdata')
MARK = re.compile(r'⟦([^⟧|]+)(?:\|[^⟧]+)?⟧')


def norm(code):
    code = MARK.sub(r'\1', code)
    code = '\n'.join(l.split(' #')[0] if not l.lstrip().startswith('#') else '' for l in code.split('\n'))
    return re.sub(r'\s+', '', code)


def from_notebooks():
    nbs = glob.glob(os.path.join(ROOT, '3_2', 'BigData', '**', 'Section 0*.ipynb'), recursive=True)
    cells = []  # (정규화된 코드, 출력 목록)
    for f in nbs:
        nb = json.load(open(f, encoding='utf-8'))
        for c in nb['cells']:
            if c['cell_type'] != 'code': continue
            outs = []
            for o in c.get('outputs', []):
                d = o.get('data', {})
                if 'image/png' in d:
                    outs.append(('png', d['image/png']))
                elif 'text/html' in d and 'iframe srcdoc' in ''.join(d['text/html']):
                    outs.append(('map', ''.join(d['text/html'])))
            if outs: cells.append((norm(''.join(c['source'])), outs))
    # 노트북 셀 하나에 코드 여러 개(데이터 준비 + 그리기)가 들어 있으면 그림은 맨 마지막 코드 아래에만
    owner = {}  # 셀 번호 → 그림 이름
    for ch in CHAPTERS:
        if not ch['short'].startswith('Ch12'): continue
        for si, (_t, items) in enumerate(ch['steps'], 1):
            for ii, (code, _r, _e) in enumerate(items, 1):
                k = norm(code)
                hit = [i for i, (c, _) in enumerate(cells) if c == k] or \
                      [i for i, (c, _) in enumerate(cells) if len(k) > 30 and (k in c or c in k)]
                if hit: owner[hit[0]] = f'{ch["id"]}-{si}-{ii}'
    for f in glob.glob(os.path.join(IMG, 'c[1-5]-*.png')) + glob.glob(os.path.join(MAP, '*.html')): os.remove(f)
    used = set(owner)
    for i, name in owner.items():
        kind, data = cells[i][1][0]
        if kind == 'png':
            data = data if isinstance(data, str) else ''.join(data)
            with open(os.path.join(IMG, name + '.png'), 'wb') as f: f.write(base64.b64decode(data))
        else:
            doc = html.unescape(re.search(r'srcdoc="(.*?)" style=', data, re.S).group(1))
            with open(os.path.join(MAP, name + '.html'), 'w', encoding='utf-8', newline='\n') as f: f.write(doc)
        print('노트북 셀', i, '→', name, kind)
    for i, (c, outs) in enumerate(cells):
        if i not in used: print('  안 쓴 노트북 출력:', c[:70])


def ch11():
    """출력이 없는 Ch11 노트북: 예제 코드를 그대로 돌려 그림을 만든다."""
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np, pandas as pd, seaborn as sns
    from sklearn.datasets import load_wine

    def save(name):
        plt.savefig(os.path.join(IMG, name + '.png'), dpi=110, bbox_inches='tight')
        plt.close('all'); print('실행', name)

    # Ch11-2① 11-5 pairplot
    wine = load_wine()
    df_analysis = pd.DataFrame(wine.data, columns=wine.feature_names)
    wine_class = pd.Series(wine.target, dtype='category')
    wine_class = wine_class.cat.rename_categories(wine.target_names)
    df_analysis['label'] = wine_class
    sns.pairplot(vars=['alcohol', 'alcalinity_of_ash', 'total_phenols', 'flavanoids'],
                 hue='label', data=df_analysis, height=2.2)
    save(N['pair'])

    # Ch11-3① 와인 품질 히스토그램(plotly) · 상관 히트맵
    base = 'https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/'
    df_white = pd.read_csv(base + 'winequality-white.csv', sep=';')
    df_red = pd.read_csv(base + 'winequality-red.csv', sep=';')
    df_wine_predic = pd.concat([df_white, df_red])
    import plotly.express as px
    fig = px.histogram(df_wine_predic.quality)
    fig.write_image(os.path.join(IMG, N['px'] + '.png'), width=760, height=420, scale=1.5); print('실행', N['px'])
    plt.figure(figsize=(7.5, 6))
    sns.heatmap(df_wine_predic.corr(), annot=True, annot_kws={'size': 6})
    save(N['wheat'])

    # Ch11 LAB 심장질환: 히스토그램 · 상관 히트맵
    col_Names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach',
                 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'label']
    df_heart = pd.read_csv('http://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data',
                           names=col_Names)
    df_heart.replace('?', np.nan, inplace=True)
    df_heart = df_heart.dropna()
    plt.figure(figsize=(6.4, 4.2))
    plt.hist(df_heart.label, bins=4)
    save(N['hhist'])
    plt.figure(figsize=(7.5, 6))
    # 노트북을 만든 옛 판다스는 문자열 열(ca, thal)을 corr()에서 알아서 뺐다 → 같은 결과가 나오게 numeric_only
    sns.heatmap(df_heart.corr(numeric_only=True), annot=True, annot_kws={'size': 6})
    save(N['hheat'])


def locate(chid, needle):
    ch = next(c for c in CHAPTERS if c['id'] == chid)
    for si, (_t, items) in enumerate(ch['steps'], 1):
        for ii, (code, _r, _e) in enumerate(items, 1):
            if needle in code: return f'{chid}-{si}-{ii}'
    sys.exit(f'{chid}에서 {needle!r} 못 찾음')


if __name__ == '__main__':
    os.makedirs(IMG, exist_ok=True); os.makedirs(MAP, exist_ok=True)
    # Ch11 그림이 붙을 코드 위치 (장id-단계-코드 번호)
    N = dict(pair=locate('c6', 'pairplot'), px=locate('c8', 'histogram'), wheat=locate('c8', 'heatmap'),
             hhist=locate('c10', 'hist'), hheat=locate('c10', 'sns.heatmap'))
    from_notebooks()
    ch11()
