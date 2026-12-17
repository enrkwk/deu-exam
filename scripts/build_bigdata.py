# -*- coding: utf-8 -*-
"""빅데이터 기말 예제 해석(bigdata/theory.html)과 빈칸 문제(_data/bigdata/quiz.json)를 한 번에 만듭니다.

코드·빈칸·포인트 = bigdata_content.py, 줄별 해석·문제 상황/요구사항 = bigdata_study.py.

코드 안의 ⟦단어⟧ 또는 ⟦단어|키⟧ = 이론에서는 형광 표시(누르면 문법 카드), 문제에서는 빈칸.
키를 생략하면 단어 자체가 문법 카드(SYN) 키입니다.

실행: python scripts/build_bigdata.py   (저장소 루트에서)
"""
import json, os, re, sys
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from bigdata_content import SYN, CHAPTERS
from bigdata_study import LINES, STEPS, INTRO_HTML

MARK = re.compile(r'⟦([^⟧|]+)(?:\|([^⟧]+))?⟧')


def tokens(code):
    """코드를 (종류, 글자) 조각으로: 'mark'(text,key) / 'cm'(주석) / 'tx'(일반)."""
    out, i, n = [], 0, len(code)
    quote = None  # 현재 열린 따옴표: ', ", ''' , """
    buf = ''
    while i < n:
        if code[i] == '⟦':
            m = MARK.match(code, i)
            if buf: out.append(('tx', buf)); buf = ''
            out.append(('mark', (m.group(1), m.group(2) or m.group(1))))
            i = m.end(); continue
        c = code[i]
        if quote:
            if code.startswith(quote, i):
                buf += quote; i += len(quote); quote = None; continue
            if c == '\\' and i + 1 < n:
                buf += code[i:i + 2]; i += 2; continue
            if c == '\n' and len(quote) == 1:
                quote = None
            buf += c; i += 1; continue
        if code.startswith('"""', i) or code.startswith("'''", i):
            quote = code[i:i + 3]; buf += quote; i += 3; continue
        if c in '\'"':
            quote = c; buf += c; i += 1; continue
        if c == '#':
            j = code.find('\n', i)
            j = n if j < 0 else j
            if buf: out.append(('tx', buf)); buf = ''
            out.append(('cm', code[i:j])); i = j; continue
        buf += c; i += 1
    if buf: out.append(('tx', buf))
    return out


def html_code(code):
    s = ''
    for kind, v in tokens(code):
        if kind == 'tx': s += escape(v, quote=False)
        elif kind == 'cm': s += f'<span class="cm">{escape(v, quote=False)}</span>'
        else:
            text, key = v
            if key not in SYN: sys.exit(f'SYN에 없는 키: {key!r}')
            s += f'<mark data-s="{escape(key)}">{escape(text, quote=False)}</mark>'
    return s


class Blanks:
    def __init__(self): self.n = 0; self.answers = {}

    def code(self, code, hints):
        s = ''
        for kind, v in tokens(code):
            if kind == 'mark':
                text, key = v
                self.n += 1
                self.answers[str(self.n)] = [text]
                hints.append([self.n, SYN[key][1]])
                s += f'[[{self.n}]]'
            else:
                s += v
        return s


def count_marks(code): return len(MARK.findall(code))


def norm_line(line):
    """해석 찾기용 키: ⟦⟧ 표시와 주석을 빼고 띄어쓰기를 모두 지운 것."""
    s = ''.join(v if k == 'tx' else (v[0] if k == 'mark' else '') for k, v in tokens(line))
    return re.sub(r'\s+', '', s)


LINE_KO = {}
for _c, _t in LINES:
    _k = norm_line(_c)
    if _k in LINE_KO: sys.exit(f'해석이 두 번 있는 줄: {_c!r}')
    LINE_KO[_k] = _t
USED_LINES, MISSING = set(), []


def commented_html(code):
    """코드 덩어리 → 한 코드 블록 html. 줄마다 바로 위에 '# 해석' 주석을 단다.
    여러 줄에 걸친 문장(해석이 '(이어서)'로 시작하는 줄)은 해석을 첫 줄 위에 모아서 단다."""
    stmts = []          # [indent, [해석...], [코드 html...]]
    for line in code.split('\n'):
        if not line.strip():
            if stmts and stmts[-1] != 'blank': stmts.append('blank')
            continue
        k = norm_line(line)
        if not k:                                   # 원래 코드에 있던 주석 줄
            stmts.append([None, [], [html_code(line)]]); continue
        if k not in LINE_KO:
            MISSING.append(line); continue
        USED_LINES.add(k)
        t = LINE_KO[k]
        if t.startswith('(이어서)') and stmts and stmts[-1] != 'blank' and stmts[-1][0] is not None:
            stmts[-1][1].append('  ↳ ' + t[len('(이어서)'):].strip())
            stmts[-1][2].append(html_code(line))
        else:
            ind = line[:len(line) - len(line.lstrip())]
            stmts.append([ind, [t], [html_code(line)]])
    while stmts and stmts[-1] == 'blank': stmts.pop()
    out = []
    for st in stmts:
        if st == 'blank': out.append(''); continue
        ind, kos, codes = st
        for t in kos:
            out.append(f'<span class="ko">{ind}# {escape(t, quote=False)}</span>')
        out += codes
    return '\n'.join(out)


def chapter_html(ch):
    """장 하나 = 예제 프로그램 하나: 단계별 코드를 한 블록으로 잇고, 단계 제목은 구분 주석으로 넣는다.
    포인트는 블록 아래에 단계 번호를 붙여 모은다."""
    h = [f'<section id="{ch["id"]}">', f'<h2>{ch["title"]}</h2>',
         f'<p class="scope"><span>{ch["tag"]}</span>{ch["scope"]}</p>']
    nmark, parts, notes = 0, [], []
    for si, (title, items) in enumerate(ch['steps'], 1):
        if parts: parts.append('')
        parts.append(f'<span class="sec"># ━━ {si}. {escape(title, quote=False)} ━━</span>')
        for ii, (code, _read, exp) in enumerate(items):
            nmark += count_marks(code)
            if ii: parts.append('')
            parts.append(commented_html(code))
            notes.append(f'<li><span class="sn">{si}</span>{exp}</li>')
    h.append('<div class="card">')
    h.append(f'<pre class="code study"><code>{chr(10).join(parts)}</code></pre>')
    h.append(f'<div class="points"><p class="ph"><b>포인트</b></p><ol>{"".join(notes)}</ol></div>')
    h.append('</div>')
    h.append(f'<p class="go-quiz"><a href="{{{{ \'/bigdata/quiz/\' | relative_url }}}}#{ch["id"]}">{ch["short"]} 빈칸 문제 풀기 ({nmark}개) →</a></p>')
    h.append('</section>')
    return '\n'.join(h), nmark


POPUP_JS = r"""<script>
// 형광 단어: 누르면 문법 카드. '가리기' 모드에선 첫 탭에 정답 공개, 다음 탭에 카드
(function(){
  const body=document.body, bs=document.querySelectorAll('.lens [data-hide]');
  const pop=document.createElement('div'); pop.className='syn-pop'; pop.hidden=true; pop.setAttribute('role','dialog'); document.body.appendChild(pop);
  const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
  let cur=null;
  let tm=null;
  const close=()=>{ if(!cur&&pop.hidden) return; cur&&cur.classList.remove('on'); cur=null;
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){pop.hidden=true;return}
    pop.classList.add('out'); clearTimeout(tm); tm=setTimeout(()=>{pop.hidden=true;pop.classList.remove('out')},140)};
  const open=m=>{
    const c=window.SYN[m.dataset.s]; if(!c) return;
    if(cur===m){close();return} close(); cur=m; m.classList.add('on');
    pop.innerHTML=`<p class="t">${esc(m.textContent)}</p><p class="m">${esc(c[1])}</p><code>${esc(c[0])}</code>`;
    clearTimeout(tm); pop.classList.remove('out'); pop.hidden=true; void pop.offsetWidth; pop.hidden=false;
    const r=m.getBoundingClientRect(), W=Math.min(360,innerWidth-24);
    pop.style.width=W+'px';
    pop.style.left=Math.max(12,Math.min(r.left+scrollX,scrollX+innerWidth-W-12))+'px';
    pop.style.top=(r.bottom+scrollY+6)+'px';
  };
  const set=on=>{body.classList.toggle('hide-k',on);bs.forEach(b=>b.setAttribute('aria-pressed',(b.dataset.hide==='1')===on));close();
    document.querySelectorAll('pre.code mark.show').forEach(m=>m.classList.remove('show'));try{localStorage.setItem('bd-hide',on?'1':'0')}catch(e){}};
  bs.forEach(b=>b.onclick=()=>set(b.dataset.hide==='1'));
  document.addEventListener('click',e=>{
    const m=e.target.closest('pre.code mark[data-s]');
    if(m){ if(body.classList.contains('hide-k')&&!m.classList.contains('show')){m.classList.add('show');return} open(m); return }
    if(!e.target.closest('.syn-pop')) close();
  });
  addEventListener('keydown',e=>{if(e.key==='Escape')close()});
  addEventListener('resize',close);
  try{if(localStorage.getItem('bd-hide')==='1')set(true)}catch(e){}
})();
</script>"""


CIRCLED = '①②③④⑤⑥⑦⑧⑨⑩'


def main():
    # 챕터 순서: Ch11 → Ch12 (챕터 번호 순)
    chapters = [c for c in CHAPTERS if c['short'].startswith('Ch11')] + \
               [c for c in CHAPTERS if not c['short'].startswith('Ch11')]
    blanks = Blanks()
    sections = []
    parts, total = [], 0
    for ch in chapters:
        html, n = chapter_html(ch)
        total += n
        parts.append(html)
        st = STEPS.get(ch['id'])
        if not st or len(st) != len(ch['steps']):
            sys.exit(f'{ch["id"]}: STEPS 개수가 steps와 다름')
        # 문제도 장 하나 = 예제 프로그램 하나. 단계 제목·상황·요구사항은 코드 안 주석으로 넣는다.
        hints, lines = [], []
        for si, ((title, its), (situ, req)) in enumerate(zip(ch['steps'], st), 1):
            if lines: lines.append('')
            lines.append(f'# ━━ {si}. {title} ━━')
            lines.append(f'# [상황] {situ}')
            for ri, r in enumerate(req):
                lines.append(('# [요구] ' if ri == 0 else '#        ') + CIRCLED[ri] + ' ' + r)
            lines.append(blanks.code('\n'.join(c for c, _, _ in its), hints))
        items = [{'desc': f'예제 전체 코드 · 빈칸 {len(hints)}개',
                  'situ': re.sub(r'<[^>]+>', '', ch['scope']), 'req': [],
                  'code': '\n'.join(lines), 'hints': hints}]
        sections.append({'id': ch['id'], 'title': f'{ch["short"]} {ch["qtitle"]}', 'items': items})
    if MISSING:
        sys.exit('해석이 없는 줄 (bigdata_study.py LINES에 추가):\n' + '\n'.join(repr(l) for l in MISSING))
    unused = [c for c, _ in LINES if norm_line(c) not in USED_LINES]
    if unused: print('안 쓰는 해석:', unused)

    used = set()
    for src in [c for ch in chapters for _, its in ch['steps'] for c, _, _ in its]:
        for m in MARK.finditer(src): used.add(m.group(2) or m.group(1))
    syn = {k: SYN[k] for k in sorted(used)}

    page = '\n'.join([
        '---', 'layout: theory', 'subject: bigdata', 'mode: theory', 'permalink: /bigdata/theory/', '---',
        '<!-- 이 파일은 scripts/build_bigdata.py로 만듭니다 (코드는 scripts/bigdata_content.py, 줄별 해석·문제 상황은 scripts/bigdata_study.py). 직접 고치지 말고 스크립트를 고친 뒤 다시 실행하세요. -->',
        INTRO_HTML.strip(), '',
        '\n\n'.join(parts), '',
        '<script>window.SYN=' + json.dumps(syn, ensure_ascii=False) + ';</script>',
        POPUP_JS, ''])
    if '{{' in page.replace("{{ '/bigdata/quiz/' | relative_url }}", ''):
        bad = [l for l in page.split('\n') if '{{' in l and 'relative_url' not in l]
        sys.exit('Liquid 충돌 가능: ' + repr(bad[:3]))
    if '{%' in page: sys.exit('Liquid {% 충돌')
    with open(os.path.join(ROOT, 'bigdata', 'theory.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(page)
    quiz = {'key': 'quiz-bigdata-final-v2', 'answers': blanks.answers, 'sections': sections}
    os.makedirs(os.path.join(ROOT, '_data', 'bigdata'), exist_ok=True)
    with open(os.path.join(ROOT, '_data', 'bigdata', 'quiz.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(quiz, f, ensure_ascii=False, indent=1)
    nlines = sum(1 for _ in USED_LINES)
    print(f'theory: 형광 {total}곳 · 해석 {len(LINE_KO)}줄 / quiz: 빈칸 {blanks.n}개, 문제 {sum(len(s["items"]) for s in sections)}개, 문법 카드 {len(syn)}개')
    for s in sections: print(' ', s['id'], s['title'], sum(len(i['hints']) for i in s['items']))


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
