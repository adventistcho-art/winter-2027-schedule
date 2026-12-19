import html, json, subprocess, pathlib
HERE=pathlib.Path(__file__).resolve().parent
SITE=HERE.parent/'방학 일정표'
PRINT=HERE.parent/'인쇄용 PDF'
# 사용법: pip install playwright && playwright install chromium 후 python3 질문지_일정표_PDF_만들기.py
from playwright.sync_api import sync_playwright
E=html.escape
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page()
    pg.goto((SITE/'index.html').as_uri())
    data=pg.evaluate("""()=>{const {WEEKS,VD,VOC,OX,WBT,md,dateOf}=window.__plan;return ({W:WEEKS.map((W,w)=>({name:W.name,s:md(dateOf(W,W.from||0)),e:md(dateOf(W,4)),rs:W.rs,rn:W.rn,
        ex:[].concat(W.sci.books.map(b=>['과학','sc',b]),W.so.books.map(b=>['사회','so',b])).filter(x=>x[2].qs&&WBT.indexOf(x[2].t)<0)})),VD:VD,VOC:VOC,OX:OX})}""")
    css=open(HERE/'질문지_스타일.html',encoding='utf-8').read()
    css=css[css.index('<style>')+7:css.index('</style>')]
    css+=""".vs{border:1.5px solid #1d2a26;border-radius:3mm;padding:5mm 6mm;margin-bottom:5mm;page-break-inside:avoid}
.vt{width:100%;border-collapse:collapse;font-size:10pt}.vt th,.vt td{border:1px solid #b9c6bf;padding:1.6mm 2.2mm;vertical-align:top;text-align:left}.vt thead th{background:#e6eef6}
.vt td.w{font-weight:700;font-size:12pt;white-space:nowrap}.vt td.h{color:#2d5f8a;white-space:nowrap}.vt td.s{height:11mm}
.oxl{margin-top:3mm;font-size:10pt}.oxl div{margin:1.4mm 0}.src{font-size:8pt;color:#56655f;margin-top:2mm}"""
    def sheet(tag,cls,title,qs,openq):
        h='<div class="sh"><div class="hd"><div><span class="tag %s">%s</span><b>「%s」</b></div><span class="r">날짜 ____ 이름 ______</span></div>'%(cls,E(tag),E(title))
        for i,q in enumerate(qs):
            h+='<div class="q"><p>%d. %s</p><div class="ln"></div><div class="ln"></div><div class="pg">찾은 쪽: ____쪽</div></div>'%(i+1,E(q))
        h+='<div class="q open" style="flex:.6"><p>＋ %s</p><div class="ln"></div></div></div>'%E(openq)
        return h
    def bt(b): return b['t']+(' ('+b['part']+')' if b.get('part') else '')
    def voc(w,W):
        words=data['VOC'][w]
        h='<div class="vs"><div class="hd"><div><span class="tag sc">과학 어휘 · 수아</span><b>%s</b></div><span class="r">날짜 ____ 이름 ______</span></div>'%(E('3학년 1학기 과학 낱말 12개 미리 보기' if w==0 else '이번 주 과학 낱말'))
        h+='<table class="vt"><thead><tr><th style="width:15%">낱말</th><th style="width:20%">한자 · 훈</th><th>뜻 · 예</th>'+('' if w==0 else '<th style="width:36%">이 낱말을 넣은 내 문장</th>')+'</tr></thead><tbody>'
        for k in words:
            v=data['VD'][k]
            h+='<tr><td class="w">%s</td><td class="h">%s<br><small>%s</small></td><td>%s<br><small>예) %s</small></td>%s</tr>'%(E(v['w']),E(v['h']),E(v['k']),E(v['m']),E(v['e']),'' if w==0 else '<td class="s"></td>')
        h+='</tbody></table><div class="oxl"><b>O·X 퀴즈</b> (맞으면 O, 틀리면 X)'
        for i,x in enumerate(data['OX'][w]):
            h+='<div>(　　) %d. %s</div>'%(i+1,E(x[0]))
        h+='</div><div class="src">답: '+' · '.join('%d번 %s'%(i+1,x[1]) for i,x in enumerate(data['OX'][w]))+' &nbsp;|&nbsp; 낱말 출처: 밤비쌤 3학년 과학 교과 어휘 활동지'+(', hi_science_ 3학년 1학기 과학 용어' if w==4 else '')+'</div></div>'
        return h
    out='<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>방학 국어 질문지</title><style>'+css+'</style></head><body>'
    out+='<div class="cover"><h1>방학 국어 · 과학 어휘 · 더 읽기 질문지</h1><p>2026.12.16 ~ 2027.1.17 · 주차마다 국어(수아, 나단) → 과학 어휘(수아) → 사회·과학 더 읽기 순서입니다. 국어 책은 1학기 교과 수록 책 가운데 YES24 독서지도안이 있는 책만 넣었습니다. 사회·과학 주교재 책은 「수아 사회 과학 워크북」에 있습니다.</p>'
    out+='<table><thead><tr><th>주차</th><th>국어 수아</th><th>국어 나단</th><th>과학 어휘 (수아)</th><th>더 읽기 (수아, 시간 날 때)</th></tr></thead><tbody>'
    for w,W in enumerate(data['W']):
        out+='<tr><td>%s (%s~%s)</td><td>「%s」</td><td>「%s」</td><td>%s</td><td>%s</td></tr>'%(E(W['name']),W['s'],W['e'],E(bt(W['rs'])),E(bt(W['rn'])),E(', '.join(data['VOC'][w]) if w else '12개 미리 보기'),'<br>'.join('「'+E(x[2]['t'])+'」' for x in W['ex']) or '–')
    out+='</tbody></table></div>'
    for w,W in enumerate(data['W']):
        out+='<div class="wk">%s (%s~%s)</div>'%(E(W['name']),W['s'],W['e'])
        out+=sheet('국어 · 수아','ko',bt(W['rs']),W['rs']['qs'],'이 책을 읽고 새로 알게 된 것이나 느낀 점 하나')
        out+=sheet('국어 · 나단','ko',bt(W['rn']),W['rn']['qs'],'이 책을 읽고 새로 알게 된 것이나 느낀 점 하나')
        out+=voc(w,W)
        for x in W['ex']:
            out+=sheet(x[0]+' · 더 읽기',x[1],x[2]['t'],x[2]['qs'],'질문 말고 새로 알게 된 것 하나')
    out+='</body></html>'
    open(HERE/'질문지_결과.html','w',encoding='utf-8').write(out)
    p2=b.new_page();p2.goto((HERE/'질문지_결과.html').as_uri());p2.pdf(path=str(SITE/'worksheets.pdf'),format='A4',prefer_css_page_size=True,print_background=True)
    p3=b.new_page(viewport={'width':1400,'height':1000});p3.goto((SITE/'index.html').as_uri()+'?printmode');p3.wait_for_timeout(300)
    p3.pdf(path=str(SITE/'schedule-print.pdf'),prefer_css_page_size=True,print_background=True)
    b.close()
import shutil
shutil.copy(SITE/'worksheets.pdf',PRINT/'방학 국어 질문지.pdf');shutil.copy(SITE/'schedule-print.pdf',PRINT/'방학 일정표 인쇄본.pdf')
print('done')
