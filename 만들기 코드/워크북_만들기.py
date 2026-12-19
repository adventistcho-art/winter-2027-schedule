import html
e=html.escape
B=[
("1주차","과학","sc","여름이의 개울 관찰 일기","신동경 · 천둥거인",
 "여름이가 관찰 일기에 적은 내용 중 한 부분을 골라 그대로 옮겨 적어 보세요. 날짜와 관찰한 것이 들어간 부분이면 좋아요.",
 "관찰할 때 눈 말고 어떤 감각을 쓸 수 있을까요? 책에 나온 예를 들어 내 말로 써 보세요.",
 "개울에서 관찰한 생물 하나를 크게 그려 보세요. 몸의 각 부분에 이름표를 붙이고, 크기와 색도 적어 보세요."),
("1주차","사회","so","어슬렁어슬렁 동네 관찰기","문체부 작은도서관 추천",
 "책에 나온 동네 장소를 다섯 곳 찾아 적어 보세요.",
 "그중 두 곳에서 사람들은 무엇을 하나요? 우리 동네에도 그런 곳이 있는지 함께 써 보세요.",
 "우리 집을 가운데에 놓고 우리 동네 그림지도를 그려 보세요. 학교, 놀이터, 가게 등 장소 다섯 곳을 넣어 보세요."),
("2주차","과학","sc","작지만 힘 센 도르래","김기연 · 한국삐아제",
 "책에서 도르래가 무엇인지 설명한 문장을 찾아 그대로 옮겨 적어 보세요.",
 "도르래를 쓰면 무엇이 편해지나요? 우리 주변에서 도르래를 볼 수 있는 곳 두 곳과 함께 써 보세요.",
 "도르래로 물건을 들어 올리는 모습을 그려 보세요. 바퀴, 줄, 물건을 그리고 당기는 방향과 물건이 움직이는 방향을 화살표로 표시해 보세요."),
("2주차","사회","so","종이 한 장의 마법, 지도","류재명 · 길벗어린이",
 "책에서 「지도」와 「범례」의 뜻을 설명한 부분을 찾아 옮겨 적어 보세요.",
 "지도에 기호를 쓰는 까닭은 무엇일까요? 기호가 없다면 어떤 점이 불편할지 내 말로 써 보세요.",
 "나만의 지도 기호를 다섯 개 만들어, 그 기호를 넣은 우리 집 근처 지도를 그려 보세요. 오른쪽 아래에 범례, 위쪽에 방위표도 넣어 보세요."),
("3주차","과학","sc","나는 3학년 2반 7번 애벌레","김원아 · 창비",
 "애벌레는 무엇을 먹고 자라나요? 그 내용이 나온 문장을 찾아 옮겨 적어 보세요.",
 "번데기 때는 왜 움직이지 않을까요? 책의 내용을 바탕으로 내 생각을 써 보세요.",
 "배추흰나비의 한살이를 네 칸으로 그려 보세요. 알 → 애벌레 → 번데기 → 어른벌레 순서로 화살표를 넣고, 칸마다 한 줄 설명을 붙여 보세요."),
("3주차","사회","so","우리 가족이 살아온 동네 이야기","문체부 작은도서관 추천",
 "책에서 옛날 동네와 지금 동네가 달라진 점을 두 가지 찾아 적어 보세요.",
 "동네가 바뀐 까닭은 무엇일까요? 엄마, 아빠께 어릴 때 우리 동네 이야기를 듣고 달라진 점도 함께 써 보세요.",
 "종이를 반으로 나눠 왼쪽에는 엄마, 아빠가 어릴 때 우리 동네를, 오른쪽에는 지금 우리 동네를 그려 보세요. 달라진 곳에 동그라미를 쳐 보세요."),
("4주차","과학","sc","너와 나의 강낭콩","김원아",
 "씨가 싹 트려면 무엇이 필요한가요? 책에서 그 내용이 나온 문장을 찾아 옮겨 적어 보세요.",
 "떡잎은 어떤 일을 할까요? 책 속 강낭콩과 내가 키운 강낭콩을 비교해서 써 보세요.",
 "강낭콩의 한살이를 순서대로 그려 보세요. 씨 → 싹 → 떡잎 → 본잎 → 꽃 → 꼬투리(열매). 내 관찰 일기에서 잰 키도 함께 적어 보세요."),
("4주차","사회","so","사회가 재밌어지는 3학년 맞춤사회","손혜령",
 "책에서 「고장」의 뜻과 「방위표, 기호, 범례」의 뜻을 찾아 옮겨 적어 보세요.",
 "옛날과 오늘날 달라진 생활 모습 두 가지를 쓰고, 어느 쪽이 더 좋은지 내 생각과 까닭을 써 보세요.",
 "4주 동안 배운 사회를 한 장의 마인드맵으로 그려 보세요. 가운데에 「우리 고장」을 쓰고, 장소·지도·옛날과 오늘날 세 가지로 가지를 뻗어 그림과 낱말을 채워 보세요."),
]
css='''@page{size:A4;margin:12mm 13mm}*{box-sizing:border-box}
body{font-family:"Noto Sans CJK KR",sans-serif;color:#1d2a26;margin:0;font-size:11pt}
.pg{height:272mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}.pg:last-child{page-break-after:auto}
.hd{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid #1d2a26;padding-bottom:2mm;margin-bottom:3mm}
.hd .t{font-size:15pt;font-weight:700}.hd .m{font-size:8.5pt;color:#56655f}
.tag{display:inline-block;font-size:9pt;font-weight:700;color:#fff;border-radius:2mm;padding:0 2.5mm;margin-right:2mm;vertical-align:3px}
.sc{background:#2d5f8a}.so{background:#1f6b52}
.half{flex:1 1 0;min-height:0;display:flex;flex-direction:column;border:1.5px solid #1d2a26;border-radius:3mm;padding:4mm 5mm;margin-bottom:4mm}
.half:last-child{margin-bottom:0}
.qt{display:flex;gap:3mm;align-items:flex-start;margin-bottom:3mm}
.ic{flex:none;font-size:8.5pt;font-weight:700;border-radius:2mm;padding:1mm 2.5mm;white-space:nowrap}
.k1{background:#fdf3cf;color:#7a5a00;border:1px solid #e3c75c}.k2{background:#e3efe9;color:#1f6b52;border:1px solid #9cc7b4}.k3{background:#fbe5de;color:#a3412a;border:1px solid #e9a994}
.q{font-weight:700;font-size:11pt;line-height:1.5}
.lines{flex:1 1 0;min-height:0;overflow:hidden;display:flex;flex-direction:column}.lines i{display:block;flex:none;height:9.5mm;border-bottom:1px solid #9aa8a2}
.pgno{font-size:9pt;color:#56655f;text-align:right;margin-top:1.5mm}
.frame{flex:1;border:2px dashed #9aa8a2;border-radius:3mm;margin:1mm 0 3mm}
.cap{height:20mm;overflow:hidden}.cap i{display:block;height:9.5mm;border-bottom:1px solid #9aa8a2}
.capl{font-size:9pt;color:#56655f;font-weight:700}
.new{border-top:1px solid #d5ddd8;margin-top:2mm;padding-top:2mm;font-size:9.5pt;color:#56655f}
.new .lines{height:9.8mm;flex:none}
h1{font-size:28pt;margin:30mm 0 4mm}.cv p{font-size:12pt;color:#56655f;margin:2mm 0}
.cv table{border-collapse:collapse;width:100%;margin-top:14mm;font-size:10.5pt}.cv th,.cv td{border:1px solid #b9c6bf;padding:3mm;text-align:left}.cv thead th{background:#e3efe9}
.how{display:flex;flex-direction:column;gap:5mm;margin-top:4mm}.how>div{border:1.5px solid #d5ddd8;border-radius:3mm;padding:5mm 6mm}
.how b{font-size:12.5pt}.how p{margin:2mm 0 0;line-height:1.6}
.name{margin-top:auto;font-size:12pt;border-top:2px solid #1d2a26;padding-top:4mm}'''
o=['<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>수아의 사회 과학 워크북</title><style>'+css+'</style></head><body>']
rows=''.join(f'<tr><td>{w}</td><td><span class="tag {c}">{s}</span>「{e(t)}」</td></tr>' for w,s,c,t,*_ in B)
o.append(f'<div class="pg cv"><h1>사회·과학 워크북</h1><p>겨울방학 4주 · 3학년 준비</p><p>월요일에 책을 읽고, 찾아 적고, 내 말로 쓰고, 그림으로 정리해요.</p><table><thead><tr><th style="width:24mm">주</th><th>책</th></tr></thead><tbody>{rows}</tbody></table><div class="name">이름 ______________________</div></div>')
o.append('''<div class="pg"><div class="hd"><span class="t">워크북 쓰는 법</span><span class="m">책 한 권에 2쪽</span></div><div class="how">
<div><span class="ic k1">책에서 찾아 적기</span> <b>반쪽</b><p>책에서 답이 나온 문장을 찾아 그대로 옮겨 적어요. 찾은 쪽수를 꼭 적어요. 다시 찾아볼 때 쓸 수 있어요.</p></div>
<div><span class="ic k2">내 말로 쓰기</span> <b>반쪽</b><p>책을 덮고 내 말로 써요. 책 문장을 베끼지 않아요. 「왜냐하면」을 넣으면 더 좋아요.</p></div>
<div><span class="ic k3">그림으로 정리하기</span> <b>한쪽</b><p>배운 것을 그림으로 그리고 이름표와 화살표를 붙여요. 아래 줄에는 그림을 한두 문장으로 설명해요.</p></div>
<div><b>언제 하나요?</b><p>월요일 사회·과학 시간에 책을 읽고 「찾아 적기」와 「내 말로 쓰기」를 해요. 그림 쪽은 월요일에 다 못 하면 금요일 실습 때 마저 해요. 마지막에 「새로 알게 된 것」 한 줄을 써요.</p></div>
<div><b>부모님께</b><p>질문은 책 소개와 그 주 주제에 맞춰 만들었습니다. 책에 답이 없는 질문은 다른 책이나 사전에서 찾게 하거나 바꿔 주세요. 「더 읽기」 책은 이 워크북에 넣지 않았습니다.</p></div>
</div></div>''')
for w,s,c,t,m,q1,q2,q3 in B:
    hd=f'<div class="hd"><span class="t"><span class="tag {c}">{s}</span>「{e(t)}」</span><span class="m">{w} · {e(m)} · ___월 ___일</span></div>'
    o.append(f'<div class="pg">{hd}<div class="half"><div class="qt"><span class="ic k1">책에서 찾아 적기</span><span class="q">{e(q1)}</span></div><div class="lines"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="pgno">찾은 쪽: ______쪽</div></div><div class="half"><div class="qt"><span class="ic k2">내 말로 쓰기</span><span class="q">{e(q2)}</span></div><div class="lines"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div></div>')
    o.append(f'<div class="pg">{hd}<div class="qt"><span class="ic k3">그림으로 정리하기</span><span class="q">{e(q3)}</span></div><div class="frame"></div><div class="capl">그림 설명</div><div class="cap"><i></i><i></i></div><div class="new">＋ 이 책에서 새로 알게 된 것 하나<div class="lines"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div></div>')
o.append('</body></html>')
open('wb.html','w').write(''.join(o))
