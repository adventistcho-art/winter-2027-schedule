// 1주차 자료집 HTML 만들기: node "1주차_자료집_만들기.js" [주차번호=1]
// index.html의 데이터(BASE·SSL·WEEKS·QS·VD·VOC·OX)를 그대로 읽어 씁니다.
const fs = require('fs'), path = require('path'), vm = require('vm');
const W_IDX = +(process.argv[2] || 1);
const SITE = path.join(__dirname, '..', '방학 일정표');
const src = fs.readFileSync(path.join(SITE, 'index.html'), 'utf8');
const js = [...src.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).join('\n');
// 데이터를 꺼내려고 즉시실행 함수 껍데기를 벗깁니다
const body = js.replace(/^\s*\(function\(\)\{\s*"use strict";/, '').replace(/\}\)\(\);?\s*$/, '');
const anyEl = new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : anyEl, set: () => true, apply: () => anyEl });
const ctx = { console, Date, JSON, Math, String, Array, Object, location: { search: '', hash: '' }, localStorage: { getItem: () => null, setItem() {} },
  document: anyEl, navigator: anyEl, setTimeout() {}, addEventListener() {}, matchMedia: () => ({ matches: false }) };
ctx.window = ctx;
vm.createContext(ctx);
try { vm.runInContext(body, ctx); } catch (e) { if (process.env.DBG) console.error(e); }
const g = n => vm.runInContext(n, ctx);
const WEEKS = g('WEEKS'), DN = g('DN'), KIDS = g('KIDS'), itemsFor = g('itemsFor'), dateOf = g('dateOf'), md = g('md');
const VD = g('VD'), VOC = g('VOC'), OX = g('OX'), LIB = g('typeof LIB!=="undefined"?LIB:{}'), DRU = g('DRU');
const W = WEEKS[W_IDX];
const E = t => String(t ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const days = []; for (let i = W.from || 0; i < 6; i++) days.push(i);

let h = `<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>${E(W.name)} 자료집</title><style>
@page{size:A4;margin:12mm}body{font-family:"Apple SD Gothic Neo","Noto Sans KR",sans-serif;font-size:10pt;color:#1d2a26;line-height:1.5}
h1{font-size:20pt;margin:0 0 2mm}h2{font-size:14pt;border-bottom:2px solid #1d2a26;padding-bottom:1mm;margin:7mm 0 3mm}h3{font-size:11.5pt;margin:4mm 0 2mm}
.pb{page-break-before:always}table{width:100%;border-collapse:collapse}th,td{border:1px solid #b9c6bf;padding:1.5mm 2mm;vertical-align:top;text-align:left}
thead th{background:#e6eef6}.ss{background:#e3efff}.ck{display:inline-block;width:3.2mm;height:3.2mm;border:1px solid #555;margin-right:1.5mm;vertical-align:-.5mm}
small{color:#56655f}.hol{color:#c0392b;font-weight:700}.box{border:1.5px solid #1d2a26;border-radius:3mm;padding:4mm 5mm;margin-bottom:4mm;page-break-inside:avoid}
.ln{border-bottom:1px solid #9aa;height:8mm}.tag{display:inline-block;background:#1d2a26;color:#fff;border-radius:2mm;padding:0 2mm;font-size:9pt;margin-right:2mm}
.tt{font-size:8.4pt;line-height:1.3}.tt td{padding:1.1mm 1.8mm}.tt td div{margin:.6mm 0}
.lib{color:#1f6f3b;font-weight:700}a{color:#2d5f8a}.kpi{display:flex;gap:3mm;font-size:9pt}.kpi div{flex:1;background:#f3f5f4;border-radius:2mm;padding:1.5mm 2.5mm}
</style></head><body>`;
const s = md(dateOf(W, W.from || 0)), e = md(dateOf(W, 5));
h += `<h1>${E(W.name)} 자료집 <small>(${s} ~ ${e})</small></h1>
<div class="kpi"><div><b>과학</b><br>${E(W.sci.t)}</div><div><b>사회</b><br>${E(W.so.t)}</div><div><b>국어 · 수아</b><br>「${E(W.rs.t)}」${W.rs.part ? ' ' + E(W.rs.part) : ''}</div><div><b>국어 · 나단</b><br>「${E(W.rn.t)}」</div></div>`;

// ① 상세 주간 시간표
h += `<h2>① 상세 주간 시간표</h2><p>공통: 평일 오후 1~3시 음악학원. 파란 칸은 수아의 사회·과학입니다.</p>`;
KIDS.forEach((kid, ki) => {
  if (ki) h += `<h2 class="pb">① 상세 주간 시간표 <small>(${s} ~ ${e})</small></h2>`;
  h += `<h3>${E(kid.name)} <small>${E(kid.sub)}</small></h3><table class="tt"><thead><tr><th style="width:13%">날짜</th><th>할 일</th></tr></thead><tbody>`;
  for (const i of days) {
    const its = itemsFor(kid.k, W_IDX, i), hol = W.hol && W.hol[i];
    h += `<tr><td><b>${md(dateOf(W, i))} (${DN[i]})</b>${hol ? `<br><span class="hol">${E(hol)}</span>` : ''}</td><td>` +
      its.map(it => `<div${it.cls ? ' class="ss"' : ''}><span class="ck"></span><b>${E(it.n)}</b>${it.sub ? ` <small>— ${E(it.sub)}</small>` : ''}</div>`).join('') + `</td></tr>`;
  }
  h += `</tbody></table>`;
});

// ② 빌릴 책
const books = [
  ...W.sci.books.map((b, j) => ['과학 · 수아', b, j ? '더 읽기' : '주교재']),
  ...W.so.books.map((b, j) => ['사회 · 수아', b, j ? '더 읽기' : '주교재']),
  ['국어 · 수아', W.rs, '독서록'], ['국어 · 나단', W.rn, '독서록']];
// 요일별 독서록 책(1책 1독서록)
const DN2 = DN;
if (W.dly) for (const [k, who] of [['s', '국어 · 수아'], ['n', '국어 · 나단']]) for (const i in W.dly[k]) {
  const y = W.dly[k][i]; if (y.main) continue;
  books.push([who, { t: y.t, u: y.u, m: '' }, `${DN2[i]} 독서록 · ${y.w === '집' ? '집에 있는 책' : '빌림'}`]);
}
h += `<h2 class="pb">② 빌릴 책과 위치</h2><p>도서관: <b>남양주 진접푸른숲도서관</b>. 대출 가능 여부는 ${({1:'2026.12.20',2:'2026.12.27'})[W_IDX]||'2026.12.31'} 조회 기준이니 가기 전에 <a href="https://lib.nyj.go.kr">남양주시 도서관 누리집</a>에서 한 번 더 확인하세요.</p>
<table><thead><tr><th></th><th>책</th><th>구분</th><th>진접푸른숲 청구기호</th><th>YES24 독서지도안</th></tr></thead><tbody>`;
for (const [who, b, kind] of books) {
  const yes = b.u || DRU[b.t];
  h += `<tr><td><span class="ck"></span>${E(who)}</td><td><b>「${E(b.t)}」</b>${b.m && b.m !== '더 읽기' ? `<br><small>${E(b.m)}</small>` : ''}</td><td>${kind}</td><td class="lib">${E(LIB[b.t] || (kind.includes('집에 있는') ? '— (빌리지 않음)' : '조회 필요'))}</td><td>${yes ? (['깊은 밤 필통 안에서','어슬렁어슬렁 동네 관찰기','세상에 둘도 없는 반짝이 신발','디스코 팡팡 소시지','독도 바닷속으로 와 볼래?','아니, 방귀 뽕나무','겁보 만보','치과 의사 드소토 선생님'].includes(b.t) ? `<a href="${E(yes)}">있음 (뒤에 수록)</a>` : `<a href="${E(yes)}">있음 (링크)</a>`) : '없음'}</td></tr>`;
}
h += `</tbody></table><p><small>${W_IDX===1?'「깊은 밤 필통 안에서」는 2~4권이 함께 꽂혀 있으니 1권(2021)인지 확인하세요. 「반짝이 신발」과 「치과 의사 드소토 선생님」은 유아자료실에 있습니다.':W_IDX===2?'12/28(월)은 넷째 월요일이라 도서관 휴관입니다. 화요일(12/29) 오전에 한 번에 빌리세요. 「유아자료실」 표시 책 4권은 유아자료실에 있습니다. 1/1(금)도 휴관입니다.':'「유아자료실」 표시 책은 유아자료실에, 「보존서고」 책은 안내데스크에 요청하세요. 1/11(월)은 둘째 월요일 휴관입니다.'}</small></p>`;

// ③ 이번 주 활동
h += `<h2 class="pb">③ 이번 주 사회·과학 활동 (수아)</h2><table><thead><tr><th></th><th>과학 · ${E(W.sci.t)}</th><th>사회 · ${E(W.so.t)}</th></tr></thead><tbody>
<tr><th>월 · 독서·개념 질문</th><td>${E(W.sci.mon)}</td><td>${E(W.so.mon)}</td></tr>
<tr><th>금 · 문제집</th><td>${E(W.sci.wed)}</td><td>${E(W.so.wed)}</td></tr>
<tr><th>일 · 실습</th><td>${E(W.sci.fri)}</td><td>${E(W.so.fri)}</td></tr></tbody></table>
<h3>국어 읽기 방법</h3><table><tbody>
<tr><th style="width:18%">수아</th><td>「${E(W.rs.t)}」 ${E(W.rs.part)} — ${E(W.rs.p)}</td></tr>
<tr><th>나단</th><td>「${E(W.rn.t)}」 — ${E(W.rn.p)}</td></tr></tbody></table>`;

// ④ 질문지
const sheet = (tag, b, qs, part) => `<div class="box"><div><span class="tag">${E(tag)}</span><b>「${E(b)}」</b>${part ? ' ' + E(part) : ''} <small style="float:right">날짜 ____ 이름 ______</small></div>` +
  qs.map((q, i) => `<p>${i + 1}. ${E(q)}</p><div class="ln"></div><div class="ln"></div><small>찾은 쪽: ____쪽</small>`).join('') + `<p>＋ 질문 말고 새로 알게 된 것 하나</p><div class="ln"></div></div>`;
h += `<h2 class="pb">④ 질문지 · 과학 어휘</h2>`;
for (const b of W.sci.books) if (b.qs) h += sheet('과학 · 수아', b.t, b.qs);
for (const b of W.so.books) if (b.qs) h += sheet('사회 · 수아', b.t, b.qs);
h += sheet('국어 · 수아', W.rs.t, W.rs.qs, W.rs.part) + sheet('국어 · 나단', W.rn.t, W.rn.qs);
h += `<div class="box"><span class="tag">과학 어휘 · 수아</span><b>이번 주 낱말</b><table style="margin-top:2mm"><thead><tr><th>낱말</th><th>한자 · 훈</th><th>뜻 · 예</th><th style="width:35%">내 문장</th></tr></thead><tbody>` +
  VOC[W_IDX].map(k => { const v = VD[k]; return `<tr><td><b>${E(v.w)}</b></td><td>${E(v.h)}<br><small>${E(v.k)}</small></td><td>${E(v.m)}<br><small>예) ${E(v.e)}</small></td><td></td></tr>`; }).join('') +
  `</tbody></table><p><b>O·X 퀴즈</b></p>` + OX[W_IDX].map((x, i) => `<div>(　　) ${i + 1}. ${E(x[0])}</div>`).join('') +
  `<p><small>답: ${OX[W_IDX].map((x, i) => (i + 1) + '번 ' + x[1]).join(' · ')}</small></p></div>`;
h += `<h2 class="pb">⑤ YES24 독서지도안 (원본)</h2><p>다음 쪽부터 YES24에서 받은 출판사·교사 제작 독서지도안을 그대로 붙였습니다. 개인·비상업 학습용입니다.</p></body></html>`;
fs.writeFileSync(path.join(__dirname, `${W.name}_자료집.html`), h);
console.log('ok', W.name, books.length, 'books');
