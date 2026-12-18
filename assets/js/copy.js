// 이론 페이지 코드 칸 오른쪽 위 '복사' 버튼.
// 빅데이터 해석 코드(pre.code.study)는 해석 주석(# …)과 실행 결과 그림을 빼고 코드만 복사한다.
(function(){
  const ICON='<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="5.5" y="5.5" width="8" height="8" rx="1.5"/><path d="M10.5 3.5v-.5A1.5 1.5 0 0 0 9 1.5H3A1.5 1.5 0 0 0 1.5 3v6A1.5 1.5 0 0 0 3 10.5h.5"/></svg>';
  const OK='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3 3 7-7"/></svg>';
  const textOf=pre=>{
    if(!pre.classList.contains('study')) return pre.querySelector('code')?.innerText ?? pre.innerText;
    const out=[];
    pre.querySelectorAll('.row').forEach(r=>{
      if(r.classList.contains('fig')) return;
      if(r.classList.contains('gap')){ if(out.length&&out[out.length-1]!=='') out.push(''); return }
      const c=r.querySelector('.c');
      out.push(' '.repeat(+r.dataset.i||0)+(c?c.textContent:r.textContent));
    });
    return out.join('\n').replace(/\n+$/,'')+'\n';
  };
  const copy=async s=>{
    try{ await navigator.clipboard.writeText(s); return true }catch(e){}
    const t=document.createElement('textarea'); t.value=s; t.setAttribute('readonly','');
    t.style.cssText='position:fixed;top:0;left:0;opacity:0'; document.body.appendChild(t); t.select();
    let ok=false; try{ ok=document.execCommand('copy') }catch(e){} t.remove(); return ok;
  };
  document.querySelectorAll('pre.code').forEach(pre=>{
    if(pre.closest('.syn-pop')||pre.querySelector('input')) return;
    if(!(pre.textContent||'').trim()) return;
    const b=document.createElement('button');
    b.type='button'; b.className='copy-btn'; b.innerHTML=ICON+'<span>복사</span>';
    b.setAttribute('aria-label','코드 복사');
    let tm=null;
    b.addEventListener('click',async e=>{
      e.stopPropagation();
      const ok=await copy(textOf(pre));
      b.classList.toggle('done',ok); b.innerHTML=(ok?OK:ICON)+'<span>'+(ok?'복사됨':'실패')+'</span>';
      clearTimeout(tm); tm=setTimeout(()=>{b.classList.remove('done');b.innerHTML=ICON+'<span>복사</span>'},1600);
    });
    const wrap=document.createElement('div'); wrap.className='copy-wrap';
    pre.parentNode.insertBefore(wrap,pre); wrap.appendChild(pre); wrap.appendChild(b);
  });
})();
