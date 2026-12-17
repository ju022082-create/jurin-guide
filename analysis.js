/* Deterministic rule and result calculations. Available in browsers and Node tests. */
(function(root){
'use strict';
const avg=a=>a.reduce((s,v)=>s+v,0)/a.length;
const pct=(a,b)=>(a/b-1)*100;
const median=a=>{const z=a.slice().sort((x,y)=>x-y),i=Math.floor(z.length/2);return !z.length?null:z.length%2?z[i]:(z[i-1]+z[i])/2};
const prettyDate=s=>`${s.slice(0,4)}-${s.slice(4,6)}-${s.slice(6,8)}`;
const rules={
 rise:{label:'큰 폭 상승',desc:'전일 종가보다 설정한 비율 이상 상승한 날.',need:20},
 fall:{label:'큰 폭 하락',desc:'전일 종가보다 설정한 비율 이상 하락한 날.',need:20},
 hammer:{label:'망치형 캔들',desc:'아래꼬리가 몸통의 2배 이상이며 위꼬리가 몸통 이하인 날. 몸통은 전체 범위의 1/3 이하이며 0보다 커야 함.',need:20},
 engulf:{label:'상승 장악형',desc:'전일 음봉 이후 양봉 몸통이 전일 몸통을 완전히 감싸는 날. 시가 ≤ 전일 종가, 종가 ≥ 전일 시가.',need:20},
 breakout:{label:'20일 고점 돌파',desc:'오늘 종가가 직전 20거래일의 최고가를 초과한 날.',need:20},
 cross:{label:'5일·20일 이동평균 상향 교차',desc:'전일에는 5일 평균 ≤ 20일 평균, 오늘은 5일 평균 > 20일 평균인 날.',need:20},
 double:{label:'쌍바닥 돌파 (근사)',desc:'직전 40일 내 두 저점이 5~30거래일 간격, 가격 차이 5% 이하, 둘째 저점 이후 15거래일 이내이고, 중간 고점이 높은 저점보다 3% 이상 높으며 오늘 종가가 그 고점을 처음 상회한 경우.',need:40}
};
function normalize(ds){
  const cut=(ds.breaks||[]).reduce((s,b)=>{const d=typeof b==='string'?b:(b.date||b.as_of||'');return d>s?d:s},ds.breaks_checked_from||'');
  const seen=new Set();const rows=[];
  for(const r of ds.rows){const [date,c,v,o,h,l]=r;if(date<cut||seen.has(date)||![c,v,o,h,l].every(Number.isFinite)||v<=0||l<=0||l>Math.min(c,o)||h<Math.max(c,o))continue;seen.add(date);rows.push({d:date,c,v,o,h,l});}
  rows.sort((a,b)=>a.d.localeCompare(b.d));return {code:ds.code,name:ds.name_ko,rows,rawCount:ds.count,asOf:ds.as_of};
}
function ma(rows,i,n){return i<n-1?null:avg(rows.slice(i-n+1,i+1).map(r=>r.c));}
function volumeRatio(rows,i){return i<20?null:rows[i].v/avg(rows.slice(i-20,i).map(r=>r.v));}
function doubleBottom(rows,i){
  const first=Math.max(1,i-40);const lows=[];
  for(let j=first;j<=i-2;j++)if(rows[j].l<=rows[j-1].l&&rows[j].l<rows[j+1].l)lows.push(j);
  for(let k=0;k<lows.length;k++)for(let m=k+1;m<lows.length;m++){
    const a=lows[k],b=lows[m];if(b-a<5||b-a>30||i-b>15)continue;
    const x=rows[a].l,y=rows[b].l;if(Math.abs(x-y)/Math.min(x,y)>.05)continue;
    const neck=Math.max(...rows.slice(a+1,b).map(r=>r.h));
    if(neck<Math.max(x,y)*1.03||rows[i].c<=neck||rows[i-1].c>neck)continue;
    if(rows.slice(b+1,i).some(r=>r.c>neck))continue;return true;
  }return false;
}
function match(rows,i,rule,threshold){
 const t=rows[i],p=rows[i-1],body=Math.abs(t.c-t.o),range=t.h-t.l;
 switch(rule){
  case 'rise': return pct(t.c,p.c)>=threshold-1e-10;
  case 'fall': return pct(t.c,p.c)<=-threshold+1e-10;
  case 'hammer': return body>0&&range>0&&body<=range/3&&Math.min(t.o,t.c)-t.l>=2*body&&t.h-Math.max(t.o,t.c)<=body;
  case 'engulf': return p.c<p.o&&t.c>t.o&&t.o<=p.c&&t.c>=p.o;
  case 'breakout': return t.c>Math.max(...rows.slice(i-20,i).map(x=>x.h));
  case 'cross': return ma(rows,i-1,5)<=ma(rows,i-1,20)&&ma(rows,i,5)>ma(rows,i,20);
  case 'double': return doubleBottom(rows,i);
 }return false;
}
function summarize(items){const ret=items.map(x=>x.ret),n=ret.length;const up=ret.filter(x=>x>1e-9).length,down=ret.filter(x=>x< -1e-9).length;return {n,up,down,flat:n-up-down,rate:n?up/n*100:null,mean:n?avg(ret):null,median:median(ret)};}
function calculate(datasets,opts){
 const baseline=[],matches=[],rule=rules[opts.rule];if(!rule)throw Error('Unknown rule');
 for(const ds of datasets){const rows=ds.rows;
  for(let i=rule.need;i+opts.horizon<rows.length;i++){
   if(rows[i].d<opts.start||rows[i+opts.horizon].d>opts.end)continue;
   const item={code:ds.code,name:ds.name,i,date:rows[i].d,endDate:rows[i+opts.horizon].d,ret:pct(rows[i+opts.horizon].c,rows[i].c),dayChange:pct(rows[i].c,rows[i-1].c),vr:volumeRatio(rows,i)};
   baseline.push(item);
   if((opts.volume<=0||item.vr>=opts.volume)&&match(rows,i,opts.rule,opts.threshold))matches.push(item);
  }
 }
 matches.sort((a,b)=>b.date.localeCompare(a.date)||a.code.localeCompare(b.code));
 return {baseline:summarize(baseline),matches:summarize(matches),cases:matches};
}
const A={rules,normalize,calculate,match,ma,volumeRatio,summarize,pct,prettyDate};if(typeof module!=='undefined')module.exports=A;else root.JurinAnalysis=A;
})(typeof window!=='undefined'?window:globalThis);
