# -*- coding: utf-8 -*-
"""빅데이터 기말 이론(bigdata/theory.html)과 빈칸 문제(_data/bigdata/quiz.json)를 한 번에 만듭니다.

코드 안의 ⟦단어⟧ 또는 ⟦단어|키⟧ = 이론에서는 형광 표시(누르면 문법 카드), 문제에서는 빈칸.
키를 생략하면 단어 자체가 문법 카드(SYN) 키입니다.

실행: python scripts/build_bigdata.py   (저장소 루트에서)
"""
import json, os, re, sys
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from bigdata_content import SYN, PY_HTML, LIB_HTML, AI_HTML, CHAPTERS, IMPORTS, INTRO_HTML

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


def chapter_html(ch):
    h = [f'<section id="{ch["id"]}">', f'<h2>{ch["title"]}</h2>',
         f'<p class="scope"><span>{ch["tag"]}</span>{ch["scope"]}</p>']
    # ① 라이브러리
    h += ['<div class="card key">', '<h3>① 쓰는 라이브러리</h3>', '<div class="tbl"><table>',
          '<tr><th>import 문</th><th>무엇에 쓰나</th><th>이 챕터에서 쓰는 문법</th></tr>']
    for a, b, c in ch['libs']:
        h.append(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>')
    h += ['</table></div>', '</div>']
    # ② 전체 코드
    full, nmark = [], 0
    for si, (title, items) in enumerate(ch['steps'], 1):
        part = '\n'.join(c for c, _, _ in items)
        nmark += count_marks(part)
        full.append(f'# ── {si}. {title} ──\n' + part)
    h += ['<div class="card">', '<h3>② 전체 예제 코드</h3>',
          f'<p class="note">교재 노트북 <code>{ch["nb"]}</code> 기준 · 형광 {nmark}곳 = 문제의 빈칸 · 형광 단어를 누르면 뜻이 나옵니다</p>',
          '<details class="full" open><summary>전체 코드 접기 / 펼치기</summary><pre class="code"><code>'
          + html_code('\n\n'.join(full)) + '</code></pre></details>', '</div>']
    # ③ 한 줄씩 해석
    h += ['<div class="card">', '<h3>③ 한 줄씩 해석</h3>']
    for si, (title, items) in enumerate(ch['steps'], 1):
        h.append(f'<h4><span>{si}</span>{title}</h4>')
        h.append('<ol class="walk">')
        for code, read, exp in items:
            h.append(f'<li><pre class="code"><code>{html_code(code)}</code></pre>'
                     f'<p class="read"><span>읽기</span>{read}</p><p>{exp}</p></li>')
        h.append('</ol>')
    h.append('</div>')
    # ④ 개념
    h += ['<div class="card">', '<h3>④ 알아둘 개념</h3>', ch['concept'].strip(), '</div>']
    # ⑤ 요약
    h += ['<div class="card">', '<h3>⑤ 복습용 문법 요약</h3>',
          '<details class="sum"><summary>펼쳐서 한눈에 보기 (위 해석과 같은 내용)</summary>',
          '<div class="tbl"><table>', '<tr><th>문법</th><th>쓰는 법</th><th>포인트</th></tr>']
    for a, b, c in ch['sum']:
        h.append(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>')
    h += ['</table></div>', '</details>', '</div>']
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


def main():
    blanks = Blanks()
    sections = []
    # 0. import 총정리
    items = []
    for title, code in IMPORTS:
        hints = []
        items.append({'desc': title, 'code': blanks.code(code, hints), 'hints': hints})
    sections.append({'id': 'imp', 'title': '0. import 문 총정리', 'items': items})

    parts, total = [], 0
    for ch in CHAPTERS:
        html, n = chapter_html(ch)
        total += n
        parts.append(html)
        if ch.get('before'): parts.insert(len(parts) - 1, ch['before'])
        items = []
        for si, (title, its) in enumerate(ch['steps'], 1):
            hints = []
            code = blanks.code('\n'.join(c for c, _, _ in its), hints)
            items.append({'desc': f'{si}. {title}', 'code': code, 'hints': hints})
        sections.append({'id': ch['id'], 'title': f'{ch["short"]} {ch["qtitle"]}', 'items': items})

    used = set()
    for src in [c for _, c in IMPORTS] + [c for ch in CHAPTERS for _, its in ch['steps'] for c, _, _ in its]:
        for m in MARK.finditer(src): used.add(m.group(2) or m.group(1))
    syn = {k: SYN[k] for k in sorted(used)}

    page = '\n'.join([
        '---', 'layout: theory', 'subject: bigdata', 'mode: theory', 'permalink: /bigdata/theory/', '---',
        '<!-- 이 파일은 scripts/build_bigdata.py로 만듭니다 (내용은 scripts/bigdata_content.py). 직접 고치지 말고 스크립트를 고친 뒤 다시 실행하세요. -->',
        INTRO_HTML.strip(), '', PY_HTML.strip(), '', LIB_HTML.strip(), '',
        '\n\n'.join(parts), '',
        '<script>window.SYN=' + json.dumps(syn, ensure_ascii=False) + ';</script>',
        POPUP_JS, ''])
    if '{{' in page.replace("{{ '/bigdata/quiz/' | relative_url }}", '').replace("{{ '/ml/theory/' | relative_url }}", ''):
        bad = [l for l in page.split('\n') if '{{' in l and 'relative_url' not in l]
        sys.exit('Liquid 충돌 가능: ' + repr(bad[:3]))
    if '{%' in page: sys.exit('Liquid {% 충돌')
    with open(os.path.join(ROOT, 'bigdata', 'theory.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(page)
    quiz = {'key': 'quiz-bigdata-final-v1', 'answers': blanks.answers, 'sections': sections}
    os.makedirs(os.path.join(ROOT, '_data', 'bigdata'), exist_ok=True)
    with open(os.path.join(ROOT, '_data', 'bigdata', 'quiz.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(quiz, f, ensure_ascii=False, indent=1)
    print(f'theory: 형광 {total}곳 / quiz: 빈칸 {blanks.n}개 (import {blanks.n - total}개 포함), 문법 카드 {len(syn)}개')
    for s in sections: print(' ', s['id'], s['title'], sum(len(i['hints']) for i in s['items']))


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
