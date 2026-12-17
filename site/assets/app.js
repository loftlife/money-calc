/* 머니척척 공통 스크립트 · 2026년 기준 */
{
const $=id=>document.getElementById(id);
const won=n=>Math.round(n).toLocaleString('ko-KR');
const W=n=>(n<0?'− ':'')+won(Math.abs(n))+'원';
const P=(n,d=1)=>(+n).toFixed(d).replace(/\.0+$/,'')+'%';
const num=el=>Number(String(el.value).replace(/[^0-9.]/g,''))||0;
const kor=n=>{n=Math.round(n);if(n<10000)return n?won(n)+'원':'';const e=Math.floor(n/1e8),m=Math.floor(n%1e8/1e4);return (e?e+'억 ':'')+(m?won(m)+'만 ':'')+'원'};
const pd=s=>{const [y,m,d]=String(s).split('-').map(Number);return y?new Date(y,m-1,d):null};
const ymd=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const kdate=d=>d.getFullYear()+'년 '+(d.getMonth()+1)+'월 '+d.getDate()+'일';
const addM=(d,m)=>{const x=new Date(d);x.setMonth(x.getMonth()+m);return x};
const DAY=864e5;
const MIN_WAGE=10320;           // 2026 최저시급
const BASE_RATE=3.25;           // 한국은행 기준금리 (2026.11)

/* 연봉 실수령액 */
function salaryCore(S,meal,fam,kid){
 const M=S/12,T=Math.max(0,M-meal),A=T*12;
 const pen=T>0?Math.floor(Math.min(Math.max(T,410000),6590000)*0.0475/10)*10:0;
 const hea=Math.floor(T*0.03595/10)*10;
 const ltc=Math.floor(hea*0.9448/7.19/10)*10;
 const emp=Math.floor(T*0.009/10)*10;
 const ded=A<=5e6?A*.7:A<=15e6?35e5+(A-5e6)*.4:A<=45e6?75e5+(A-15e6)*.15:A<=1e8?12e6+(A-45e6)*.05:Math.min(2e7,14.75e6+(A-1e8)*.02);
 let sp;
 if(fam===1)sp=A<=3e7?31e5+A*.04:A<=45e6?31e5+A*.04-(A-3e7)*.05:A<=7e7?31e5+A*.015:A<=12e7?31e5+A*.005:0;
 else if(fam===2)sp=A<=3e7?36e5+A*.04:A<=45e6?36e5+A*.04-(A-3e7)*.05:A<=7e7?36e5+A*.02:A<=12e7?36e5+A*.01:0;
 else sp=(A<=3e7?5e6+A*.07:A<=45e6?5e6+A*.07-(A-3e7)*.05:A<=7e7?5e6+A*.05:A<=12e7?5e6+A*.03:0)+(A>4e7&&A<=12e7?(A-4e7)*.04:0);
 const base=Math.max(0,A-ded-15e5*fam-pen*12-sp);
 const br=[[14e6,.06,0],[5e7,.15,126e4],[88e6,.24,576e4],[15e7,.35,1544e4],[3e8,.38,1994e4],[5e8,.4,2594e4],[1e9,.42,3594e4],[Infinity,.45,6594e4]];
 const b=br.find(x=>base<=x[0]),calc=base*b[1]-b[2];
 let cr=calc<=13e5?calc*.55:715e3+(calc-13e5)*.3;
 cr=Math.min(cr,A<=33e6?74e4:A<=7e7?Math.max(66e4,74e4-(A-33e6)*.008):A<=12e7?Math.max(5e5,66e4-(A-7e7)/2):Math.max(2e5,5e5-(A-12e7)/2));
 const kidM=kid===0?0:kid===1?12500:kid===2?29160:29160+25000*(kid-2);
 const tax=Math.max(0,Math.floor((Math.max(0,calc-cr)/12-kidM)/10)*10);
 const loc=Math.floor(tax*.1/10)*10,total=pen+hea+ltc+emp+tax+loc;
 return {M,pen,hea,ltc,emp,tax,loc,total,net:M-total};
}
const pay=(p,y,n)=>{const r=y/100/12;return r?p*r/(1-(1+r)**-n):p/n};

const C={
salary(v){
 const r=salaryCore(v.sal,Math.min(v.meal,2e5),+v.fam,+v.kid);
 return {label:'월 예상 실수령액',main:won(r.net),unit:'원',sub:'연 환산 약 '+kor(r.net*12)+' · 월 공제액 '+W(r.total),
  sec:[{rows:[['월 급여 (세전)',W(r.M)],['국민연금 (4.75%)',W(-r.pen)],['건강보험 (3.595%)',W(-r.hea)],['장기요양보험',W(-r.ltc)],['고용보험 (0.9%)',W(-r.emp)],['소득세',W(-r.tax)],['지방소득세',W(-r.loc)],['공제 합계',W(r.total),'tot']]}]};
},
'car-loan'(v){
 const price=v.price,down=Math.min(v.down,price),n=+v.term,tax=Math.floor(price*.07),inTax=v.tax==='1';
 const p=price-down+(inTax?tax:0),m=pay(p,v.rate,n),it=m*n-p;
 const terms=[24,36,48,60].map(t=>[t,pay(p,v.rate,t)]),mx=terms[0][1]||1;
 return {label:'월 납입금',main:won(m),unit:'원',sub:(v.type==='used'?'중고차':'신차')+' · '+n+'개월 · 연 '+v.rate+'% · 할부 원금 '+kor(p),
  sec:[{rows:[['차량 가격',W(price)],['선수금',W(-down)],['할부 원금',W(p)],['총 이자',W(it)],['취득세 (7%)'+(inTax?' · 할부 포함':' · 별도 납부'),W(tax)],['총 부담액',W(price+it+(inTax?0:tax)+(inTax?tax:0)),'tot']]}],
  bars:{t:'기간별 월 납입금 비교',items:terms.map(([t,x])=>[t+'개월',x/mx*100,W(x),t===n])}};
},
severance(v){
 const s=pd(v.start),e=pd(v.end);if(!s||!e||e<=s)return {label:'예상 퇴직금',main:'0',unit:'원',warn:'입사일과 퇴사일을 확인해 주세요.'};
 const days=Math.round((e-s)/DAY),d3=Math.round((e-addM(e,-3))/DAY);
 const w3=v.pay*3+v.bonus*3/12+v.leave*3/12,avg=w3/d3,sev=avg*30*days/365;
 const y=Math.floor(days/365),dd=days-y*365;
 return {label:'예상 퇴직금 (세전)',main:won(days<365?0:sev),unit:'원',sub:'재직 '+y+'년 '+dd+'일 · 총 '+won(days)+'일',
  warn:days<365?'재직 기간이 1년 미만이면 퇴직금을 받을 수 없어요.':'',
  sec:[{rows:[['재직일수',won(days)+'일'],['퇴직 전 3개월 임금 총액',W(w3)],['3개월 일수',d3+'일'],['1일 평균임금',W(avg)],['퇴직금',W(days<365?0:sev),'tot']]}]};
},
unemployment(v){
 const tbl={u50:[120,150,180,210,240],o50:[120,180,210,240,270]};
 const days=tbl[v.age][+v.ins],avg=v.pay*3/91,lo=MIN_WAGE*.8*Math.min(8,v.hours||8);
 let d=avg*.6,cap='';if(d>68100){d=68100;cap='상한액 적용'}else if(d<lo){d=lo;cap='하한액 적용'}
 return {label:'총 예상 수령액',main:won(d*days),unit:'원',sub:'하루 '+W(d)+' × '+days+'일'+(cap?' · '+cap:''),
  sec:[{rows:[['1일 평균임금',W(avg)],['1일 구직급여 (평균임금의 60%)',W(d)],['한 달(30일) 기준',W(d*30)],['받는 기간',days+'일'],['총 수령액',W(d*days),'tot']]}]};
},
'weekly-pay'(v){
 const wh=v.hpd*v.dpw,ju=wh>=15?Math.min(wh,40)/40*8*v.hourly:0,wk=wh*v.hourly+ju,mo=wk*365/7/12;
 return {label:'월 예상 급여 (주휴수당 포함)',main:won(mo),unit:'원',sub:'주 '+wh+'시간 · 주휴수당 '+(ju?'받아요':'대상 아님 (주 15시간 미만)'),
  warn:v.hourly&&v.hourly<MIN_WAGE?'2026년 최저시급 10,320원보다 적어요.':'',
  sec:[{rows:[['주 근로시간',wh+'시간'],['주급 (기본)',W(wh*v.hourly)],['주휴수당',W(ju)],['주급 합계',W(wk),'tot'],['월 환산 (주급 × 4.345주)',W(mo)]]}]};
},
insurance(v){
 const T=v.pay,pen=T>0?Math.floor(Math.min(Math.max(T,410000),6590000)*0.0475/10)*10:0,hea=Math.floor(T*0.03595/10)*10,ltc=Math.floor(hea*0.9448/7.19/10)*10,emp=Math.floor(T*0.009/10)*10;
 const extra=Math.floor(T*(+v.size)/100/10)*10,me=pen+hea+ltc+emp,co=pen+hea+ltc+emp+extra;
 return {label:'근로자 월 부담액',main:won(me),unit:'원',sub:'회사 부담 '+W(co)+' · 합계 '+W(me+co),
  sec:[{t:'근로자 부담',rows:[['국민연금 (4.75%)',W(pen)],['건강보험 (3.595%)',W(hea)],['장기요양보험',W(ltc)],['고용보험 (0.9%)',W(emp)],['합계',W(me),'tot']]},
   {t:'회사 부담 (산재보험 제외)',rows:[['국민연금 (4.75%)',W(pen)],['건강보험 (3.595%)',W(hea)],['장기요양보험',W(ltc)],['고용보험 (0.9%)',W(emp)],['고용안정·직업능력개발 ('+v.size+'%)',W(extra)],['합계',W(co),'tot']]}]};
},
'annual-leave'(v){
 const j=pd(v.join),b=pd(v.base);if(!j||!b||b<j)return {label:'올해 연차',main:'0',unit:'일',warn:'입사일과 기준일을 확인해 주세요.'};
 let m=(b.getFullYear()-j.getFullYear())*12+b.getMonth()-j.getMonth();if(b.getDate()<j.getDate())m--;
 const y=Math.floor(m/12);let cnt,next,nextCnt;
 if(y<1){cnt=Math.min(11,m);next=addM(j,m+1);nextCnt=m+1>=12?15:Math.min(11,m+1)}
 else{cnt=Math.min(25,15+Math.floor((y-1)/2));next=addM(j,(y+1)*12);nextCnt=Math.min(25,15+Math.floor(y/2))}
 return {label:y<1?'지금까지 생긴 연차':'올해 연차',main:String(cnt),unit:'일',sub:'근속 '+y+'년 '+(m%12)+'개월 · 입사일 기준',
  sec:[{rows:[['근속기간',y+'년 '+(m%12)+'개월'],['현재 연차',cnt+'일','tot'],['다음 연차 발생일',kdate(next)],['그때 생기는 연차',(y<1&&m+1<12?'1일 추가 (누적 '+nextCnt+'일)':nextCnt+'일')]]}]};
},
loan(v){
 const p=v.amt,r=v.rate/100/12,n=Math.max(1,v.months);
 const eq=pay(p,v.rate,n),A={eq:{first:eq,last:eq,int:eq*n-p},pr:{first:p/n+p*r,last:p/n*(1+r),int:p*r*(n+1)/2},bu:{first:p*r,last:p+p*r,int:p*r*n}};
 const x=A[v.method],names={eq:'원리금균등',pr:'원금균등',bu:'만기일시'},mx=Math.max(A.bu.int,1);
 return {label:v.method==='pr'?'첫 달 상환액':'월 상환액',main:won(x.first),unit:'원',sub:names[v.method]+' · '+n+'개월 · 연 '+v.rate+'%',
  sec:[{rows:[['대출 원금',W(p)],['첫 달 상환액',W(x.first)],['마지막 달 상환액',W(x.last)],['총 이자',W(x.int)],['총 상환액',W(p+x.int),'tot']]}],
  bars:{t:'상환 방식별 총 이자',items:['eq','pr','bu'].map(k=>[names[k],A[k].int/mx*100,W(A[k].int),k===v.method])}};
},
savings(v){
 const n=+v.months,r=v.rate/100,dep=v.kind==='dep',prin=dep?v.amt:v.amt*n;
 const it=dep?v.amt*r*n/12:v.amt*r/12*n*(n+1)/2,tx=Math.floor(it*(+v.tax)/100/10)*10;
 return {label:'세후 만기 수령액',main:won(prin+it-tx),unit:'원',sub:(dep?'예금':'적금')+' · '+n+'개월 · 연 '+v.rate+'% 단리',
  sec:[{rows:[['원금 합계',W(prin)],['세전 이자',W(it)],['이자 과세 ('+v.tax+'%)',W(-tx)],['세후 이자',W(it-tx)],['만기 수령액',W(prin+it-tx),'tot']]}]};
},
'car-tax'(v){
 const yr=new Date().getFullYear(),age=Math.max(1,yr-v.year+1),red=Math.min(50,Math.max(0,(age-2)*5)),ev=v.kind==='ev';
 const unit=v.cc<=1000?80:v.cc<=1600?140:200,base=ev?100000:v.cc*unit,after=base*(1-red/100),edu=after*.3,tot=Math.floor((after+edu)/10)*10;
 return {label:yr+'년 자동차세 (연간)',main:won(tot),unit:'원',sub:'6월·12월에 '+W(tot/2)+'씩 · 차령 '+age+'년',
  sec:[{rows:[[ev?'전기차 정액':'배기량 세액 ('+won(v.cc)+'cc × '+unit+'원)',W(base)],['차령 경감 ('+red+'%)',W(-(base-after))],['지방교육세 (30%)',W(edu)],['연간 합계',W(tot),'tot'],['6월분 / 12월분',W(tot/2)+' / '+W(tot/2)]]}]};
},
brokerage(v){
 const w=v.deal==='wolse',a=w?(v.price+v.rent*100<5e7?v.price+v.rent*70:v.price+v.rent*100):v.price;
 const sale=[[5e7,.6,25e4],[2e8,.5,80e4],[9e8,.4],[12e8,.5],[15e8,.6],[Infinity,.7]],lease=[[5e7,.5,20e4],[1e8,.4,30e4],[6e8,.3],[12e8,.4],[15e8,.5],[Infinity,.6]];
 const t=(v.deal==='sale'?sale:lease).find(x=>a<x[0]),fee=Math.floor(Math.min(a*t[1]/100,t[2]||Infinity));
 return {label:'최대 중개수수료',main:won(fee),unit:'원',sub:'부가세 10% 포함 시 '+W(fee*1.1),
  sec:[{rows:[[w?'거래금액 (월세 환산)':'거래금액',W(a)],['상한 요율',t[1]+'%'],['한도액',t[2]?W(t[2]):'없음'],['중개수수료 (상한)',W(fee),'tot'],['부가세 포함',W(fee*1.1)]]}]};
},
'rent-conversion'(v){
 const diff=Math.max(0,v.jeonse-v.depo),fair=diff*v.rate/100/12,lim=BASE_RATE+2;
 const act=v.rent&&diff?v.rent*12/diff*100:0;
 return {label:'전환율 '+v.rate+'% 기준 적정 월세',main:won(fair),unit:'원',sub:'월세로 바꾸는 금액 '+kor(diff),
  warn:act>lim?'제시받은 월세의 전환율('+P(act,2)+')이 법정 상한 '+P(lim,2)+'보다 높아요.':'',
  sec:[{rows:[['전세 보증금',W(v.jeonse)],['월세 보증금',W(v.depo)],['월세로 바꾸는 금액',W(diff)],['적정 월세',W(fair),'tot'],['법정 상한 전환율 (기준금리 '+BASE_RATE+'% + 2%p)',P(lim,2)],...(act?[['제시받은 월세의 전환율',P(act,2)]]:[])]}]};
},
pyeong(v){
 const k=3.305785,p2m=v.mode==='p2m',out=p2m?v.val*k:v.val/k;
 return {label:p2m?'제곱미터':'평',main:out.toLocaleString('ko-KR',{maximumFractionDigits:2}),unit:p2m?'㎡':'평',sub:'1평 = 3.3058㎡',
  sec:[{rows:[[p2m?'입력한 평수':'입력한 면적',v.val+(p2m?'평':'㎡')],['변환 결과',out.toLocaleString('ko-KR',{maximumFractionDigits:2})+(p2m?'㎡':'평'),'tot']]}]};
},
vat(v){
 const t=v.mode==='total',sup=t?Math.round(v.amt/1.1):v.amt,vat=t?v.amt-sup:Math.round(v.amt*.1);
 return {label:t?'공급가액':'합계금액 (부가세 포함)',main:won(t?sup:sup+vat),unit:'원',sub:'부가세 '+W(vat),
  sec:[{rows:[['공급가액',W(sup)],['부가세 (10%)',W(vat)],['합계금액',W(sup+vat),'tot']]}]};
},
discount(v){
 const f=v.price*(1-v.r1/100)*(1-v.r2/100),tr=v.price?(1-f/v.price)*100:0;
 return {label:'최종 결제 금액',main:won(f),unit:'원',sub:W(v.price-f)+' 할인 · 실제 할인율 '+P(tr),
  sec:[{rows:[['원래 가격',W(v.price)],['1차 할인 ('+v.r1+'%)',W(-v.price*v.r1/100)],...(v.r2?[['추가 할인 ('+v.r2+'%)',W(-v.price*(1-v.r1/100)*v.r2/100)]]:[]),['최종 가격',W(f),'tot'],['실제 총 할인율',P(tr)]]}]};
},
'gift-money'(v){
 const ST=[5,10,15,20,30,50],wed=v.event==='wed';
 const REL={family:[2,2],close:[2,1],friend:[1,1],acq:[0,0],cowork:[1,1],client:[1,1]};
 const names={family:'가족·친척',close:'친한 친구',friend:'친구',acq:'지인',cowork:'직장 동료',client:'거래처'};
 let i=REL[v.rel][wed?0:1]+(+v.close),why=[names[v.rel]+' 기준 '+ST[Math.max(0,Math.min(5,REL[v.rel][wed?0:1]))]+'만 원'];
 if(+v.close)why.push(+v.close>0?'아주 친한 사이라 한 단계 위':'가끔 연락하는 사이라 한 단계 아래');
 if(wed&&v.attend==='no'){i--;why.push('불참이라 식대 몫 한 단계 아래')}
 if(wed&&v.attend==='yes'&&v.hall==='hotel'){i++;why.push('호텔 예식이라 한 단계 위')}
 i=Math.max(0,Math.min(5,i));let amt=ST[i]*1e4;
 const extra=wed&&v.attend==='yes'?Math.max(0,Math.round(v.people)-1)*5e4:0;
 if(extra)why.push('함께 가는 '+(Math.round(v.people)-1)+'명 × 5만 원 추가');
 const lo=ST[Math.max(0,i-1)]*1e4+extra,hi=ST[Math.min(5,i+1)]*1e4+extra;
 return {label:(wed?'추천 축의금':'추천 부의금'),main:won(amt+extra),unit:'원',sub:'무난한 범위 '+kor(lo)+' ~ '+kor(hi),
  sec:[{t:'이렇게 정했어요',rows:why.map(w=>[w,''])},{t:'2026년 설문 평균 (성인 1,500명)',rows:[[wed?'축의금 평균':'조의금 평균',wed?'97,900원':'95,300원'],['가장 많이 내는 금액','10만 원 ('+(wed?'65.3%':'61.8%')+')']]}]};
},
sebaetdon(v){
 const G=[['pre','미취학',[1,2,3]],['e1','초등 저학년',[2,3,5]],['e2','초등 고학년',[3,5,7]],['m','중학생',[5,7,10]],['h','고등학생',[5,10,15]],['u','대학생·취준생',[10,15,20]]];
 const t=+v.level;let tot=0,b5=0,b1=0,kids=0;const rows=[];
 G.forEach(([k,n,a])=>{const c=Math.round(v[k]||0);if(!c)return;const per=a[t]*1e4;tot+=per*c;kids+=c;b5+=Math.floor(per/5e4)*c;b1+=(per%5e4)/1e4*c;rows.push([n+' '+c+'명 × '+kor(per),W(per*c)])});
 if(!rows.length)rows.push(['아이 수를 입력해 주세요','']);
 return {label:'올해 세뱃돈 총액',main:won(tot),unit:'원',sub:'아이 '+kids+'명 · '+['알뜰하게','보통으로','넉넉하게'][t],
  sec:[{rows:[...rows,['합계',W(tot),'tot']]},{t:'은행에서 바꿀 신권',rows:[['5만 원권',b5+'장'],['1만 원권',b1+'장']]}]};
},
margin(v){
 const m=v.price-v.cost,rt=v.price?m/v.price*100:0,mk=v.cost?m/v.cost*100:0,tp=v.target<100?v.cost/(1-v.target/100):0;
 return {label:'마진율',main:P(rt),unit:'',sub:'개당 남는 돈 '+W(m),warn:m<0?'판매가가 원가보다 낮아 손해예요.':'',
  sec:[{rows:[['원가',W(v.cost)],['판매가',W(v.price)],['마진 (이익)',W(m),'tot'],['마진율 (이익 ÷ 판매가)',P(rt)],['원가율',P(100-rt)],['마크업률 (이익 ÷ 원가)',P(mk)],['목표 마진율 '+v.target+'%의 판매가',W(tp)]]}]};
}
};

/* 페이지별 연동 */
const CAR_RATE={new:[5.0,6.0,7.5,9.5,12.0],used:[7.5,9.0,11.0,13.5,16.0]};  // 신용점수 구간별 예상 금리 (추정)
function carRate(){const t=document.querySelector('.seg[data-k=type] .on').dataset.v,c=+document.querySelector('.seg[data-k=credit] .on').dataset.v;$('f-rate').value=CAR_RATE[t][c].toFixed(1)}
const HOOK={
 'car-loan':{type:()=>carRate(),credit:()=>carRate()},
 savings:{kind:x=>{$('l-amt').textContent=x==='dep'?'예치 금액':'월 납입액'}},
 pyeong:{mode:x=>{$('l-val').textContent=x==='p2m'?'평수':'면적 (㎡)'}}
};

const id=document.body.dataset.calc;
function vals(){const v={};document.querySelectorAll('[data-k]').forEach(el=>{const k=el.dataset.k;if(el.classList.contains('seg'))v[k]=el.querySelector('.on').dataset.v;else if(el.type==='date')v[k]=el.value;else v[k]=num(el)});return v}
function vis(v){document.querySelectorAll('[data-show]').forEach(el=>{el.hidden=!el.dataset.show.split('&').every(c=>{const [k,x]=c.split('=');return x.split('|').includes(v[k])})})}
function run(){
 const v=vals();vis(v);
 document.querySelectorAll('[data-t=money]').forEach(el=>{const h=$('h-'+el.dataset.k);if(h)h.textContent=kor(num(el))});
 const r=C[id](v);
 $('r-label').textContent=r.label;$('r-main').innerHTML=r.main+'<small>'+r.unit+'</small>';$('r-sub').textContent=r.sub||'';
 const w=$('r-warn');w.hidden=!r.warn;w.textContent=r.warn||'';
 $('r-sec').innerHTML=(r.sec||[]).map(s=>(s.t?`<div class="sec-t">${s.t}</div>`:'')+'<ul class="rows">'+s.rows.map(([a,b,c])=>`<li${c?' class="'+c+'"':''}><span>${a}</span><b>${b}</b></li>`).join('')+'</ul>').join('');
 $('r-bars').innerHTML=r.bars?`<h3 style="margin-top:22px">${r.bars.t}</h3><div class="bars">`+r.bars.items.map(([a,p,t,cur])=>`<div class="bar${cur?' cur':''}"><span>${a}</span><div class="t"><div class="f" style="width:${Math.max(32,p)}%">${t}</div></div></div>`).join('')+'</div>':'';
}
if(id&&C[id]){
 document.querySelectorAll('input[type=date][data-today]').forEach(el=>{if(!el.value)el.value=ymd(new Date())});
 document.querySelectorAll('[data-t=money]').forEach(el=>{el.value=num(el)?won(num(el)):'';el.addEventListener('input',()=>{const v=num(el);el.value=v?won(v):'';run()})});
 document.querySelectorAll('[data-t=num],input[type=date]').forEach(el=>el.addEventListener('input',run));
 document.querySelectorAll('.seg[data-k]').forEach(s=>s.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;s.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));const h=HOOK[id]&&HOOK[id][s.dataset.k];if(h)h(b.dataset.v);run()}));
 document.querySelectorAll('.chips[data-for]').forEach(c=>c.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const el=$('f-'+c.dataset.for);
  if(b.dataset.add)el.value=won(num(el)+(+b.dataset.add));else if('reset' in b.dataset)el.value='';else el.value=el.dataset.t==='money'?won(+b.dataset.v):b.dataset.v;run()}));
 run();
}

/* 메인 빠른 계산 */
const q=$('q-sal');
if(q){q.addEventListener('focus',()=>q.select());const go=()=>{const v=num(q);q.value=v?won(v):'';$('q-sal-h').textContent=kor(v);$('q-out').innerHTML=won(salaryCore(v,2e5,1,0).net)+'<small>원</small>'};q.addEventListener('input',go);go()}

/* 계산기 검색 + 전체 메뉴 */
const norm=t=>t.replace(/\s+/g,'').toLowerCase();
document.querySelectorAll('.search').forEach(w=>{
 const f=w.querySelector('.find'),box=w.querySelector('.sres');let list=[];
 if(!f||!window.CALCS)return;
 const show=()=>{const q=norm(f.value);if(!q){box.hidden=true;return}
  list=CALCS.filter(c=>norm(c[1]+c[2]+c[3]).includes(q)).sort((a,b)=>!a[0]-!b[0]);
  box.innerHTML=list.length?list.map((c,i)=>`<a href="${c[0]?c[0]+'.html':'index.html#all'}" class="${c[0]?'':'off'}${i===0&&c[0]?' hi':''}">${c[1]}<small>${c[0]?c[3]:'준비 중'}</small></a>`).join(''):'<p>찾는 계산기가 없어요. 전체 메뉴에서 확인해 보세요.</p>';box.hidden=false};
 f.addEventListener('input',show);f.addEventListener('focus',show);
 f.addEventListener('keydown',e=>{if(e.key==='Enter'&&list[0]&&list[0][0]){location.href=list[0][0]+'.html'}else if(e.key==='Escape'){box.hidden=true;f.blur()}});
 document.addEventListener('click',e=>{if(!w.contains(e.target))box.hidden=true});
});
const menuEl=document.querySelector('.menu');
if(menuEl){
 document.querySelectorAll('.mcols a').forEach(a=>a.addEventListener('click',()=>menuEl.open=false));
 const sb=document.querySelector('.sbtn');
 if(sb)sb.addEventListener('click',()=>{menuEl.open=true;setTimeout(()=>menuEl.querySelector('.find').focus(),30)});
 menuEl.addEventListener('toggle',()=>document.body.classList.toggle('mopen',menuEl.open));
}

if(typeof module!=='undefined')module.exports={C,salaryCore};
}
