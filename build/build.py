#!/usr/bin/env python3
"""머니척척 정적 사이트 생성기. python3 build.py → ../site/*.html"""
import os, html, hashlib, time
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
SITE = '머니척척'
BASE = 'https://money.chuckchuck.kr/'
_d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site','assets')
VER=hashlib.md5((open(os.path.join(_d,'app.js'),'rb').read()+open(os.path.join(_d,'style.css'),'rb').read())).hexdigest()[:8]
E = html.escape

ICON = {'env':'M4 6h16v12H4zM4 7l8 6 8-6','won':'M4 7h16v10H4zM8 12h8','doc':'M6 4h12v16H6zM9 9h6M9 13h6','up':'M12 4v16M6 10l6-6 6 6','clock':'M12 6v6l4 2M12 21a9 9 0 1 1 0-18 9 9 0 0 1 0 18','chart':'M4 18h16M6 14l4-4 3 3 5-5','car':'M5 13l2-5h10l2 5v4H5zM7 17v2M17 17v2','lock':'M5 10h14v9H5zM8 10V7a4 4 0 0 1 8 0v3','pct':'M6 18L18 6M8 8h.01M16 16h.01','home':'M4 11l8-6 8 6v8H4z','grid':'M4 4h16v16H4zM4 12h16M12 4v16','cal':'M5 6h14v14H5zM5 10h14M9 4v4M15 4v4','shield':'M12 3l7 3v6c0 4-3 7-7 9-4-2-7-5-7-9V6z','gift':'M4 10h16v10H4zM12 10v10M4 10l2-4h12l2 4','bolt':'M13 3L5 14h6l-1 7 8-11h-6z','globe':'M12 21a9 9 0 1 1 0-18 9 9 0 0 1 0 18M3 12h18M12 3c3 3 3 15 0 18','tag':'M4 4h8l8 8-8 8-8-8zM8 8h.01'}

# (slug 또는 '', 이름, 한 줄 설명, 아이콘)
GROUPS = [
 ('급여·근로', [('salary','연봉 실수령액','세금 떼고 매달 얼마 받을까','won'),('severance','퇴직금','근속기간으로 바로 계산','doc'),('unemployment','실업급여','받을 수 있는 금액과 기간','up'),('weekly-pay','주휴수당·시급','알바 주급과 주휴수당','clock'),('insurance','4대보험료','월급에서 빠지는 보험료','shield'),('annual-leave','연차','입사일 기준 연차 일수','cal')]),
 ('세금', [('income-tax','종합소득세·3.3% 환급','프리랜서 세금과 환급액','doc'),('year-end-tax','연말정산','13월의 월급 미리 보기','won')]),
 ('대출·할부·저축', [('loan','대출 이자','상환 방식별 월 상환액','chart'),('car-loan','자동차 할부','신차·중고차 월 납입금','car'),('savings','예금·적금 이자','세후 만기 수령액','lock')]),
 ('자동차', [('car-tax','자동차세','배기량·연식별 연 자동차세','car'),('car-insurance','자동차 보험료','나이·차종별 대략적인 범위','shield'),('used-car','중고차 감가','연식별 예상 시세','chart')]),
 ('부동산', [('brokerage','중개수수료','매매·전월세 복비','home'),('acquisition-tax','취득세','집 살 때 내는 세금','doc'),('rent-conversion','전월세 전환','보증금 ↔ 월세 환산','pct'),('cheongyak','청약 가점','내 청약 점수 확인','home'),('pyeong','평수 변환','평 ↔ ㎡ 바로 바꾸기','grid')]),
 ('사업·쇼핑', [('vat','부가세','공급가액과 부가세 나누기','doc'),('discount','할인율','할인가와 중복 할인','tag'),('margin','마진율·원가','판매가와 남는 돈','chart')]),
 ('생활·가족', [('exchange','환율','오늘 환율로 바꾸기','globe'),('utility','전기·가스요금','사용량으로 요금 예상','bolt'),('gift-money','축의금·부의금','관계별 적정 금액','gift'),('sebaetdon','세뱃돈','나이별 세뱃돈과 신권 장수','env')]),
]

def money(k, label, d, chips=None, add=None, **kw): return dict(k=k, label=label, t='money', d=d, unit='원', chips=chips, add=add, **kw)
def number(k, label, d, unit='', chips=None, **kw): return dict(k=k, label=label, t='num', d=d, unit=unit, chips=chips, **kw)
def seg(k, label, opts, on=0, **kw): return dict(k=k, label=label, t='seg', opts=opts, on=on, **kw)
def date(k, label, d='', **kw): return dict(k=k, label=label, t='date', d=d, **kw)

M = lambda *v: [int(x) for x in v]

PAGES = {
'salary': dict(name='연봉 실수령액', h1='연봉 실수령액 계산기',
  desc='2026년 4대보험 요율과 소득세 기준으로 연봉별 월 실수령액을 계산해요.',
  fields=[money('sal','연봉 (세전)',25900000,add=M(1e7,1e6,1e5)), money('meal','비과세 식대 (월, 최대 20만 원)',200000,opt=True),
          seg('fam','부양가족 수 (본인 포함)',[('1','1명'),('2','2명'),('3','3명'),('4','4명+')],opt=True),
          seg('kid','8~20세 자녀 수',[('0','없음'),('1','1명'),('2','2명'),('3','3명+')],opt=True)],
  more='부양가족·식대 입력 (선택)', nudge='부양가족이나 자녀가 있나요?', nudge_sub='넣으면 소득세가 줄어 더 정확해져요',
  note='참고용 추정치예요. 회사의 급여 계산 방식과 공제 항목에 따라 실제 금액은 조금 다를 수 있어요.',
  article='''<h2>실수령액은 이렇게 계산돼요</h2>
<p>월급에서 4대보험(국민연금, 건강보험, 장기요양보험, 고용보험)과 소득세, 지방소득세를 뺀 금액이 실수령액이에요. 식대처럼 비과세인 금액에는 보험료와 세금이 붙지 않아요.</p>
<table><tr><th>항목</th><th>근로자 부담 (2026년)</th></tr>
<tr><td>국민연금</td><td>4.75% (월 소득 41만~659만 원 범위)</td></tr>
<tr><td>건강보험</td><td>3.595%</td></tr><tr><td>장기요양보험</td><td>건강보험료의 약 13.14%</td></tr>
<tr><td>고용보험</td><td>0.9%</td></tr><tr><td>지방소득세</td><td>소득세의 10%</td></tr></table>
<p>소득세는 국세청 근로소득 간이세액표와 같은 방식(근로소득공제, 인적공제, 특별소득공제, 근로소득세액공제)으로 추정해요. 부양가족과 자녀가 많을수록 소득세가 줄어들어요.</p>'''),
'severance': dict(name='퇴직금', h1='퇴직금 계산기', grid2=True,
  desc='입사일, 퇴사일, 월급만 넣으면 법정 퇴직금을 바로 계산해요.',
  fields=[date('start','입사일','2020-01-01'), date('end','퇴사일',today=True),
          money('pay','월 급여 (세전)',2160000,add=M(1e6,1e5,1e4)), money('bonus','연간 상여금',0,add=M(1e6,1e5),opt=True), money('leave','연간 연차수당',0,add=M(1e6,1e5),opt=True)],
  more='상여금·연차수당 입력 (선택)', nudge='상여금·연차수당이 있나요?', nudge_sub='넣으면 퇴직금이 더 정확해져요',
  faq=[('퇴직금은 언제까지 받아야 하나요?','회사는 퇴사일로부터 14일 안에 퇴직금을 줘야 해요. 당사자끼리 합의하면 늦출 수 있어요.'),('수습 기간도 재직 기간에 들어가나요?','네. 수습 기간도 근무한 기간이라 재직일수에 포함돼요.'),('퇴직금에도 세금이 붙나요?','퇴직소득세가 붙어요. 근속 연수가 길수록 공제가 커서 세금은 보통 퇴직금의 몇 % 수준이에요.'),('계약직이나 알바도 받을 수 있나요?','1년 이상, 주 15시간 이상 일했다면 고용 형태와 상관없이 받을 수 있어요.')],
  note='법정 퇴직금 기준 추정치예요. 퇴직소득세는 빼지 않았어요. 회사의 퇴직연금 제도(DC형)에 따라 실제 금액은 다를 수 있어요.',
  article='''<h2>퇴직금 계산 방법</h2>
<p>퇴직금은 <b>1일 평균임금 × 30일 × (재직일수 ÷ 365)</b>로 계산해요. 1일 평균임금은 퇴직 전 3개월 동안 받은 임금 총액을 그 기간의 일수로 나눈 금액이에요.</p>
<ul><li>1년 이상, 주 15시간 이상 일했다면 받을 수 있어요.</li><li>상여금과 연차수당은 1년 치의 3/12만큼 3개월 임금에 더해요.</li><li>퇴사일은 마지막으로 일한 날의 다음 날이에요.</li></ul>'''),
'unemployment': dict(name='실업급여', h1='실업급여 계산기',
  desc='2026년 상한액·하한액 기준으로 실업급여(구직급여) 하루 금액과 받는 기간을 계산해요.',
  fields=[seg('age','퇴사 당시 나이',[('u50','50세 미만'),('o50','50세 이상·장애인')]),
          seg('ins','고용보험 가입 기간',[('0','~1년'),('1','1~3년'),('2','3~5년'),('3','5~10년'),('4','10년+')],1),
          money('pay','퇴직 전 3개월 월평균 급여 (세전)',2160000,add=M(1e6,1e5,1e4)), number('hours','하루 근무시간',8,'시간',opt=True)],
  more='근무시간 입력 (선택)', nudge='하루 8시간보다 적게 일했나요?', nudge_sub='근무시간을 넣으면 하한액이 정확해져요',
  note='참고용 추정치예요. 실제 금액과 수급 자격은 고용센터 심사로 정해져요.',
  article='''<h2>실업급여 계산 방법</h2>
<p>하루 구직급여는 <b>퇴직 전 평균임금의 60%</b>예요. 다만 2026년에는 하루 최대 68,100원, 최소 66,048원(최저시급 10,320원 × 80% × 8시간)으로 정해져 있어요.</p>
<table><tr><th>가입 기간</th><th>50세 미만</th><th>50세 이상·장애인</th></tr>
<tr><td>1년 미만</td><td>120일</td><td>120일</td></tr><tr><td>1~3년</td><td>150일</td><td>180일</td></tr>
<tr><td>3~5년</td><td>180일</td><td>210일</td></tr><tr><td>5~10년</td><td>210일</td><td>240일</td></tr><tr><td>10년 이상</td><td>240일</td><td>270일</td></tr></table>
<p>퇴사 전 18개월 동안 고용보험 가입일이 180일 이상이고, 비자발적으로 퇴사해야 받을 수 있어요.</p>'''),
'weekly-pay': dict(name='주휴수당·시급', h1='주휴수당·시급 계산기',
  desc='시급과 근무시간으로 주휴수당, 주급, 월급을 한 번에 계산해요. 2026년 최저시급 10,320원.',
  fields=[money('hourly','시급',10320), number('hpd','하루 근무시간',8,'시간'), number('dpw','주 근무일수',5,'일',[3,4,5,6])],
  note='주 40시간을 넘는 연장근로 수당은 빠져 있어요.',
  article='''<h2>주휴수당은 이렇게 계산돼요</h2>
<p>일주일에 15시간 이상 일하고 정해진 날을 모두 출근하면, 하루치 임금을 주휴수당으로 더 받아요. 계산식은 <b>(주 근무시간 ÷ 40) × 8 × 시급</b>이고, 주 40시간 이상이면 8시간분으로 고정돼요.</p>
<p>월급 환산은 1년 365일을 7일과 12개월로 나눈 4.345주를 곱해요. 2026년 최저시급 10,320원으로 주 40시간 일하면 월 약 215만 원이에요. 법정 월 환산 기준인 209시간으로 계산하면 2,156,880원이에요.</p>'''),
'insurance': dict(name='4대보험료', h1='4대보험료 계산기',
  desc='2026년 요율로 국민연금, 건강보험, 장기요양, 고용보험의 근로자·회사 부담액을 계산해요.',
  fields=[money('pay','월 급여 (비과세 제외)',2160000,add=M(1e6,1e5,1e4)),
          seg('size','회사 규모',[('0.25','150인 미만'),('0.65','150~999인'),('0.85','1,000인 이상')],opt=True)],
  more='회사 규모 입력 (선택)', nudge='회사 부담분도 궁금하다면', nudge_sub='회사 규모를 고르면 회사가 내는 보험료도 정확해져요',
  note='산재보험은 업종마다 요율이 달라 회사 부담에서 뺐어요.',
  article='''<h2>2026년 4대보험 요율</h2>
<table><tr><th>보험</th><th>근로자</th><th>회사</th></tr>
<tr><td>국민연금</td><td>4.75%</td><td>4.75%</td></tr><tr><td>건강보험</td><td>3.595%</td><td>3.595%</td></tr>
<tr><td>장기요양보험</td><td>건강보험료의 약 13.14%</td><td>같음</td></tr><tr><td>고용보험</td><td>0.9%</td><td>0.9% + 0.25~0.85%</td></tr></table>
<p>국민연금은 월 소득 41만~659만 원 사이에서만 계산해요. 그보다 많이 벌어도 659만 원 기준으로 내요.</p>'''),
'annual-leave': dict(name='연차', h1='연차 계산기',
  desc='입사일만 넣으면 근로기준법에 따른 내 연차 일수와 다음 발생일을 알려줘요.',
  fields=[date('join','입사일','2020-01-01'), date('base','기준일',today=True)],
  note='입사일 기준으로 계산했어요. 회계연도 기준으로 연차를 주는 회사는 다를 수 있어요.',
  article='''<h2>연차는 이렇게 생겨요</h2>
<ul><li><b>1년 미만:</b> 한 달을 개근할 때마다 1일씩, 최대 11일</li><li><b>1년 이상:</b> 매년 15일 (출근율 80% 이상)</li><li><b>3년 이상:</b> 2년마다 1일씩 늘어서 최대 25일</li></ul>
<p>5인 미만 사업장은 연차 규정이 적용되지 않아요.</p>'''),
'loan': dict(name='대출 이자', h1='대출 이자 계산기',
  desc='원리금균등, 원금균등, 만기일시 상환 방식별 월 상환액과 총 이자를 비교해요.',
  fields=[money('amt','대출 금액',100000000,add=M(1e8,1e7,1e6)), number('rate','연 이자율',4.5,'%'),
          number('months','대출 기간',360,'개월',[12,36,60,120,360]),
          seg('method','상환 방식',[('eq','원리금균등'),('pr','원금균등'),('bu','만기일시')])],
  note='고정금리 기준 추정치예요. 중도상환수수료와 금리 변동은 빠져 있어요.',
  article='''<h2>상환 방식, 뭐가 다를까</h2>
<ul><li><b>원리금균등:</b> 매달 같은 금액을 내요. 주택담보대출에서 가장 흔해요.</li><li><b>원금균등:</b> 원금을 똑같이 나눠 갚아서 처음엔 많이 내고 점점 줄어요. 총 이자가 가장 적어요.</li><li><b>만기일시:</b> 매달 이자만 내고 마지막에 원금을 한 번에 갚아요. 총 이자가 가장 많아요.</li></ul>'''),
'car-loan': dict(name='자동차 할부', h1='자동차 할부 계산기',
  desc='신차·중고차 할부의 월 납입금, 총 이자, 취득세까지 한 번에 계산해요.',
  fields=[seg('type','차량',[('new','신차'),('used','중고차')]),
          seg('credit','내 신용점수 (KCB·NICE)',[('0','900점+'),('1','800점대'),('2','700점대'),('3','600점대'),('4','600점 미만')],1),
          money('price','차량 가격',30000000,add=M(1e7,1e6,1e5)),
          seg('term','할부 기간',[('24','24개월'),('36','36개월'),('48','48개월'),('60','60개월')],3),
          number('rate','예상 연 이자율 (직접 고칠 수 있어요)',6.0,'%'),
          money('down','선수금',0,add=M(1e7,1e6,1e5),opt=True), seg('tax','취득세 (7%)',[('0','따로 낼게요'),('1','할부에 포함')],opt=True)],
  more='선수금·취득세 입력 (선택)', nudge='선수금을 낼 계획인가요?', nudge_sub='선수금과 취득세를 넣으면 월 납입금이 정확해져요',
  note='예상 금리는 여신금융협회 공시와 보도된 평균 금리를 바탕으로 한 추정치예요. 실제 금리는 금융사·차종·선수금·신용점수에 따라 달라요. 견적 금리를 알면 직접 고쳐 넣으세요.',
  article='''<h2>할부, 이것만 알면 돼요</h2>
<p>할부 원금은 차량 가격에서 선수금을 뺀 금액이에요. 기간을 늘리면 매달 내는 돈은 줄지만 전체 이자는 늘어나요. 중고차는 보통 신차보다 금리가 높아서 같은 금액이라도 이자 부담이 커요.</p>
<p>승용차 취득세는 차량 가격의 7%예요. 경차와 친환경차는 감면이 있으니 따로 확인하세요.</p>
<h2>신용점수별 예상 금리</h2>
<table><tr><th>신용점수</th><th>신차</th><th>중고차</th></tr>
<tr><td>900점 이상</td><td>연 5.0%</td><td>연 7.5%</td></tr><tr><td>800~899점</td><td>연 6.0%</td><td>연 9.0%</td></tr>
<tr><td>700~799점</td><td>연 7.5%</td><td>연 11.0%</td></tr><tr><td>600~699점</td><td>연 9.5%</td><td>연 13.5%</td></tr><tr><td>600점 미만</td><td>연 12.0%</td><td>연 16.0%</td></tr></table>
<p>신차는 여신금융협회 자동차할부 공시(2026년 10월 기준, 국산 신차 36개월·선수금 30%)에서 최저금리 평균이 연 5.68%, 회사별 실제 평균 금리가 연 4%~7%대였어요. 중고차는 신용점수 900점 이상도 평균 연 7.5%로 신차보다 2%p 넘게 높았어요(2025년 2분기). 점수가 낮아질수록 금리가 오르는 폭은 금융사 공시 금리 범위를 참고한 추정이에요.</p>
<p class="note">출처: <a href="https://gongsi.crefia.or.kr">여신금융협회 공시정보포털</a> · <a href="https://www.econovill.com/news/articleView.html?idxno=709213">이코노믹리뷰 (2025.8.28)</a></p>'''),
'savings': dict(name='예금·적금 이자', h1='예금·적금 이자 계산기',
  desc='예금과 적금의 세전·세후 이자와 만기 수령액을 계산해요. 일반과세 15.4%, 세금우대, 비과세.',
  fields=[seg('kind','상품',[('dep','예금'),('ins','적금')]), money('amt','예치 금액',10000000,add=M(1e7,1e6,1e5)),
          seg('months','기간',[('6','6개월'),('12','12개월'),('24','24개월'),('36','36개월')],1),
          number('rate','연 이자율',3.5,'%'), seg('tax','이자 과세',[('15.4','일반 15.4%'),('9.5','세금우대 9.5%'),('0','비과세')],opt=True)],
  more='이자 과세 방식 (선택)', nudge='비과세나 세금우대 상품인가요?', nudge_sub='과세 방식을 바꾸면 세후 금액이 달라져요',
  note='단리 기준이에요. 월복리 상품은 조금 더 많이 받아요.',
  article='''<h2>적금 이자가 생각보다 적은 이유</h2>
<p>적금은 매달 넣은 돈마다 맡긴 기간이 달라요. 첫 달 돈은 12개월, 마지막 달 돈은 1개월만 이자가 붙어서, 연 3.5% 적금의 실제 이자는 예금의 절반 정도예요.</p>
<p>이자에는 소득세 14%와 지방소득세 1.4%를 합쳐 15.4%가 붙어요.</p>'''),
'car-tax': dict(name='자동차세', h1='자동차세 계산기',
  desc='배기량과 연식으로 올해 자동차세를 계산해요. 차령 경감과 지방교육세 포함.',
  fields=[seg('kind','차 종류',[('gas','내연기관·하이브리드'),('ev','전기차')]), number('cc','배기량',1998,'cc',[998,1598,1998,2497,3470],show='kind=gas'), number('year','최초 등록 연도',2022,'년')],
  note='비영업용 승용차 기준이에요. 1월에 1년 치를 미리 내면(연납) 할인받을 수 있어요.',
  article='''<h2>자동차세 계산 방법</h2>
<table><tr><th>배기량</th><th>cc당 세액</th></tr><tr><td>1,000cc 이하</td><td>80원</td></tr><tr><td>1,600cc 이하</td><td>140원</td></tr><tr><td>1,600cc 초과</td><td>200원</td></tr></table>
<p>여기에 지방교육세 30%가 붙어요. 전기차는 배기량과 상관없이 연 10만 원(교육세 포함 13만 원)이에요. 차를 산 지 3년째부터 매년 5%씩, 최대 50%까지 깎아줘요.</p>'''),
'brokerage': dict(name='중개수수료', h1='부동산 중개수수료 계산기',
  desc='매매, 전세, 월세 거래금액으로 법정 상한 중개수수료(복비)를 계산해요.',
  fields=[seg('deal','거래 종류',[('sale','매매'),('jeonse','전세'),('wolse','월세')]),
          money('price','매매가 또는 보증금',100000000,add=M(1e8,1e7,1e6)), money('rent','월세',0,add=M(1e5,1e4),show='deal=wolse')],
  note='주택 기준 법정 상한이에요. 실제 수수료는 이 금액 안에서 중개사와 협의해요.',
  article='''<h2>주택 중개수수료 상한 요율</h2>
<table><tr><th>거래금액</th><th>매매</th><th>전·월세</th></tr>
<tr><td>5천만 원 미만</td><td>0.6% (한도 25만)</td><td>0.5% (한도 20만)</td></tr>
<tr><td>5천만~1억</td><td>0.5% (한도 80만)</td><td>0.4% (한도 30만)</td></tr>
<tr><td>1억~2억</td><td>0.5% (한도 80만)</td><td>0.3%</td></tr>
<tr><td>2억~6억</td><td>0.4%</td><td>0.3%</td></tr><tr><td>6억~9억</td><td>0.4%</td><td>0.4%</td></tr>
<tr><td>9억~12억</td><td>0.5%</td><td>0.4%</td></tr><tr><td>12억~15억</td><td>0.6%</td><td>0.5%</td></tr><tr><td>15억 이상</td><td>0.7%</td><td>0.6%</td></tr></table>
<p>월세는 <b>보증금 + 월세 × 100</b>을 거래금액으로 봐요. 이 금액이 5천만 원 미만이면 월세 × 70으로 다시 계산해요.</p>'''),
'rent-conversion': dict(name='전월세 전환', h1='전월세 전환 계산기',
  desc='전세를 월세로 바꿀 때 적정 월세와 법정 상한 전환율을 계산해요.',
  fields=[money('jeonse','전세 보증금',100000000,add=M(1e8,1e7,1e6)), money('depo','월세 보증금',10000000,add=M(1e7,1e6)), number('rate','전환율',5.25,'%'),
          money('rent','제시받은 월세',0,add=M(1e5,1e4),opt=True)],
  more='제시받은 월세 입력 (선택)', nudge='집주인이 월세를 제시했나요?', nudge_sub='넣으면 법정 상한을 넘는지 알려줘요',
  note='계약 기간 중 전세를 월세로 바꿀 때 법정 상한은 한국은행 기준금리 + 2%p예요 (2026년 11월 기준 3.25% + 2%p).',
  article='''<h2>전월세 전환율이란</h2>
<p>전세 보증금 일부를 월세로 바꿀 때 적용하는 연 이율이에요. 계산식은 <b>(전세 보증금 − 월세 보증금) × 전환율 ÷ 12</b>예요.</p>
<p>제시받은 월세를 넣으면 실제 전환율이 몇 %인지 알려줘요. 법정 상한보다 높다면 조정을 요청할 수 있어요.</p>'''),
'pyeong': dict(name='평수 변환', h1='평수 변환 계산기',
  desc='평을 ㎡로, ㎡를 평으로 바로 바꿔요. 1평은 3.3058㎡.',
  fields=[seg('mode','변환',[('p2m','평 → ㎡'),('m2p','㎡ → 평')]), number('val','평수',25,'',[18,24,25,32,34])],
  note='1평 = 400/121㎡ ≈ 3.3058㎡',
  article='''<h2>자주 보는 아파트 면적</h2>
<table><tr><th>전용면적</th><th>전용 평수</th><th>흔히 부르는 평형 (공급)</th></tr>
<tr><td>59㎡</td><td>약 17.8평</td><td>24~25평형</td></tr><tr><td>84㎡</td><td>약 25.4평</td><td>32~34평형</td></tr><tr><td>114㎡</td><td>약 34.5평</td><td>42~45평형</td></tr></table>
<p>아파트 광고의 "34평"은 보통 복도와 계단까지 더한 공급면적 기준이에요. 실제로 쓰는 공간은 전용면적이에요.</p>'''),
'vat': dict(name='부가세', h1='부가세 계산기',
  desc='합계금액에서 공급가액과 부가세를 나누거나, 공급가액에 부가세 10%를 더해요.',
  fields=[seg('mode','계산 방식',[('total','합계금액에서 나누기'),('supply','공급가액에 더하기')]), money('amt','금액',110000,add=M(1e6,1e5,1e4))],
  note='부가세율 10% 기준이에요.',
  article='''<h2>부가세 계산 방법</h2>
<p>합계금액(부가세 포함)이 있을 때 <b>공급가액 = 합계금액 ÷ 1.1</b>, <b>부가세 = 합계금액 − 공급가액</b>이에요. 공급가액에서 시작한다면 부가세는 공급가액의 10%예요.</p>'''),
'discount': dict(name='할인율', h1='할인율 계산기',
  desc='할인가, 할인 금액, 중복 할인의 실제 할인율을 계산해요.',
  fields=[money('price','원래 가격',50000,add=M(1e5,1e4,1e3)), number('r1','할인율',20,'%',[10,20,30,50]), number('r2','추가 할인율 (중복 할인)',0,'%',[0,5,10],opt=True)],
  more='추가 할인 입력 (선택)', nudge='쿠폰이나 카드 할인이 또 있나요?', nudge_sub='중복 할인의 실제 할인율을 알려줘요',
  note='중복 할인은 먼저 할인된 가격에 다시 할인이 적용돼요.',
  article='''<h2>20% + 10% 할인은 30%가 아니에요</h2>
<p>중복 할인은 두 번째 할인이 이미 깎인 가격에 적용돼요. 20% 할인 후 10%를 더 깎으면 원래 가격의 72%를 내니까 실제 할인율은 28%예요.</p>'''),
'margin': dict(name='마진율·원가', h1='마진율 계산기',
  desc='원가와 판매가로 마진율, 원가율, 마크업률을 계산하고 목표 마진에 맞는 판매가를 알려줘요.',
  fields=[money('cost','원가',7000,add=M(1e4,1e3,1e2)), money('price','판매가',10000,add=M(1e4,1e3,1e2)), number('target','목표 마진율',30,'%',[20,30,40,50],opt=True)],
  more='목표 마진율 입력 (선택)', nudge='목표 마진율이 있나요?', nudge_sub='맞는 판매가를 계산해 드려요',
  note='부가세와 카드 수수료, 배송비는 빠져 있어요.',
  article='''<h2>마진율과 마크업률의 차이</h2>
<ul><li><b>마진율</b> = 이익 ÷ 판매가. 7천 원짜리를 1만 원에 팔면 30%예요.</li><li><b>마크업률</b> = 이익 ÷ 원가. 같은 경우 약 42.9%예요.</li></ul>
<p>목표 마진율로 판매가를 정할 때는 <b>원가 ÷ (1 − 마진율)</b>로 계산해요. 원가에 30%를 더하는 것과 다르니 주의하세요.</p>'''),
'gift-money': dict(name='축의금·부의금', h1='축의금·부의금 계산기',
  desc='관계, 친한 정도, 참석 여부로 결혼식 축의금과 장례식 부의금 적정 금액을 알려줘요. 2026년 설문 기준.',
  fields=[seg('event','경조사',[('wed','결혼식'),('fun','장례식')]),
          seg('rel','관계',[('family','가족'),('close','절친'),('friend','친구'),('acq','지인'),('cowork','동료'),('client','거래처')],2),
          seg('close','친한 정도',[('-1','가끔 연락'),('0','보통'),('1','아주 친함')],1,opt=True),
          seg('attend','참석 여부',[('yes','참석'),('no','못 가요 (송금)')],show='event=wed'),
          seg('hall','예식 장소',[('normal','일반 예식장'),('hotel','호텔')],show='event=wed&attend=yes',opt=True),
          number('people','함께 가는 인원 (본인 포함)',1,'명',[1,2,3,4],show='event=wed&attend=yes',opt=True)],
  more='친한 정도·예식 장소·동반 인원 (선택)', nudge='호텔 예식이거나 같이 가나요?', nudge_sub='친한 정도와 동반 인원까지 반영해요',
  note='정답은 없어요. 2026년 설문과 흔한 관례를 바탕으로 한 무난한 금액이에요.',
  article="""<h2>요즘 축의금, 얼마나 낼까</h2>
<p>2026년 5월 전국 성인 1,500명 설문(틸리언 프로)에서 축의금 평균은 97,900원, 조의금 평균은 95,300원이었어요. 두 경우 모두 10만 원을 내는 사람이 가장 많았어요(축의금 65.3%, 조의금 61.8%).</p>
<ul><li>금액을 정하는 기준은 친밀도(86.7%)가 압도적이에요.</li><li>호텔 결혼식에 참석한다면 10만 원(55.9%), 15만 원(18.7%), 20만 원(15.2%) 순이었어요.</li><li>배우자나 가족과 함께 간다면 식대를 생각해 1명당 5만~10만 원을 더하는 경우가 많아요.</li></ul>
<p>부의금과 축의금은 보통 5만, 10만, 15만, 20만, 30만 원처럼 끊어서 내요.</p>
<p class="note">출처: <a href="https://v.daum.net/v/20260516003319431">조선일보 「10만원 봉투도 그저 그렇다」 (2026.5.16)</a></p>"""),
'sebaetdon': dict(name='세뱃돈', h1='세뱃돈 계산기', grid2=True,
  desc='아이들 나이별로 세뱃돈 적정 금액과 총액, 은행에서 바꿀 신권 장수까지 계산해요.',
  fields=[number('pre','미취학 아이',0,'명',[0,1,2]), number('e1','초등 저학년',1,'명',[0,1,2]), number('e2','초등 고학년',1,'명',[0,1,2]),
          number('m','중학생',1,'명',[0,1,2]), number('h','고등학생',0,'명',[0,1,2]), number('u','대학생·취준생',1,'명',[0,1,2]),
          seg('level','얼마나 줄까요',[('0','알뜰하게'),('1','보통으로'),('2','넉넉하게')],1)],
  note='2026년 설 설문의 나이별 적정 금액 범위를 바탕으로 했어요.',
  article="""<h2>나이별 세뱃돈 적정 금액 (2026년 설)</h2>
<table><tr><th>나이</th><th>적정 금액</th></tr><tr><td>미취학·초등 저학년</td><td>1만~3만 원</td></tr><tr><td>초등 고학년</td><td>3만~5만 원</td></tr><tr><td>중·고등학생</td><td>5만~10만 원</td></tr><tr><td>대학생·취준생</td><td>10만~20만 원</td></tr></table>
<p>"보통으로"는 범위의 가운데, "알뜰하게"는 아래쪽, "넉넉하게"는 위쪽 금액이에요. 신권은 설 전 1~2주 동안 은행 창구에서 바꿀 수 있어요.</p>
<p class="note">출처: <a href="https://www.imaeil.com/page/view/2026021217150788280">매일신문 2026 설 세뱃돈 적정 금액</a></p>"""),
'income-tax': dict(name='종합소득세·3.3% 환급', h1='3.3% 환급 계산기',
  desc='3.3% 떼고 받은 프리랜서·알바 수입으로 5월 종합소득세 환급액이나 추가 납부액을 미리 계산해요.',
  fields=[seg('job','하는 일',[('64.1','일반 프리랜서'),('61.7','강사·과외'),('79.4','배달·퀵')]),
          money('inc','1년 수입 (3.3% 떼기 전)',25900000,add=M(1e7,1e6,1e5)),
          seg('fam','부양가족 수 (본인 포함)',[('1','1명'),('2','2명'),('3','3명'),('4','4명+')],opt=True)],
  more='부양가족 입력 (선택)', nudge='부양가족이 있나요?', nudge_sub='가족 수만큼 공제돼서 환급이 늘어요',
  note='단순경비율로 신고한다고 가정한 추정치예요. 다른 소득(근로소득 등)이 있거나 수입이 3,600만 원 이상이면 결과가 달라져요.',
  article='''<h2>3.3% 환급, 이렇게 계산해요</h2>
<p>프리랜서 수입에서 떼는 3.3%는 소득세 3%와 지방소득세 0.3%를 <b>미리 낸 세금</b>이에요. 5월 종합소득세 신고 때 실제 세금을 다시 계산해서, 미리 낸 돈이 더 많으면 돌려받고 적으면 더 내요.</p>
<ol><li><b>필요경비</b> = 수입 × 단순경비율 (일반 프리랜서 64.1%, 강사 61.7%, 배달·퀵 79.4%)</li>
<li><b>과세표준</b> = 수입 − 필요경비 − 기본공제(1명당 150만 원)</li>
<li><b>세금</b> = 과세표준 × 세율 − 누진공제 − 표준세액공제 7만 원, 여기에 지방소득세 10%</li>
<li><b>환급액</b> = 미리 낸 3.3% − 실제 세금</li></ol>
<h2>2026년 종합소득세 세율</h2>
<table><tr><th>과세표준</th><th>세율</th><th>누진공제</th></tr>
<tr><td>1,400만 원 이하</td><td>6%</td><td>−</td></tr><tr><td>1,400만~5,000만</td><td>15%</td><td>126만 원</td></tr>
<tr><td>5,000만~8,800만</td><td>24%</td><td>576만 원</td></tr><tr><td>8,800만~1.5억</td><td>35%</td><td>1,544만 원</td></tr>
<tr><td>1.5억~3억</td><td>38%</td><td>1,994만 원</td></tr><tr><td>3억~5억</td><td>40%</td><td>2,594만 원</td></tr>
<tr><td>5억~10억</td><td>42%</td><td>3,594만 원</td></tr><tr><td>10억 초과</td><td>45%</td><td>6,594만 원</td></tr></table>
<p>단순경비율은 직전 연도 수입이 3,600만 원 미만인 인적용역 사업자가 쓸 수 있어요. 수입이 그보다 많으면 기준경비율이나 장부로 신고해야 해서 세금이 더 나올 수 있어요. 정확한 금액은 홈택스 신고 화면에서 확인하세요.</p>'''),
'year-end-tax': dict(name='연말정산', h1='연말정산 계산기',
  desc='연봉과 카드 사용액으로 13월의 월급, 연말정산 환급액을 미리 계산해요.',
  fields=[money('sal','연봉 (세전)',25900000,add=M(1e7,1e6,1e5)),
          money('card','신용카드 사용액 (1년)',0,add=M(1e7,1e6,1e5)),
          money('check','체크카드·현금영수증 (1년)',0,add=M(1e7,1e6,1e5)),
          seg('fam','부양가족 수 (본인 포함)',[('1','1명'),('2','2명'),('3','3명'),('4','4명+')],opt=True),
          seg('kid','8~20세 자녀 수',[('0','없음'),('1','1명'),('2','2명'),('3','3명+')],opt=True),
          money('pens','연금저축·IRP 납입액 (1년)',0,add=M(1e6,1e5),opt=True),
          money('rent','월세 (1년 합계)',0,add=M(1e6,1e5),opt=True)],
  more='부양가족·연금저축·월세 입력 (선택)', nudge='연금저축이나 월세가 있나요?', nudge_sub='넣으면 환급액이 크게 달라질 수 있어요',
  note='매달 간이세액표대로 떼었다고 가정한 추정치예요. 보험료·의료비·교육비·기부금 공제는 빠져 있어서, 실제로는 환급이 더 많을 수 있어요.',
  article='''<h2>연말정산 환급, 이렇게 정해져요</h2>
<p>회사는 매달 월급에서 <b>간이세액표</b>대로 소득세를 미리 떼요. 연말정산은 1년 동안 실제로 낼 세금을 다시 계산해서, 미리 뗀 세금이 더 많으면 돌려주고 적으면 더 떼는 과정이에요.</p>
<ol><li>총급여 − 근로소득공제 − 인적공제(1명당 150만) − 4대보험료 − 카드 소득공제 = <b>과세표준</b></li>
<li>과세표준 × 세율 − 누진공제 = 산출세액</li>
<li>산출세액 − 근로소득세액공제 − 자녀·연금저축·월세 세액공제 = <b>결정세액</b></li>
<li>미리 뗀 세금 − 결정세액 = <b>환급액</b> (지방소득세 10% 포함)</li></ol>
<h2>카드 소득공제</h2>
<p>카드를 총급여의 <b>25%보다 많이</b> 써야 그 넘는 부분부터 공제돼요. 신용카드는 15%, 체크카드·현금영수증은 30%를 공제해요. 한도는 총급여 7천만 원 이하면 300만 원, 넘으면 250만 원이에요.</p>
<h2>세액공제 한눈에</h2>
<table><tr><th>항목</th><th>공제</th></tr>
<tr><td>자녀 (8~20세)</td><td>1명 25만, 2명 55만, 셋째부터 1명당 40만 원</td></tr>
<tr><td>연금저축·IRP</td><td>최대 900만 원의 15% (총급여 5,500만 초과는 12%)</td></tr>
<tr><td>월세 (무주택 세대주)</td><td>최대 1,000만 원의 17% (총급여 5,500만 초과~8,000만은 15%)</td></tr>
<tr><td>표준세액공제</td><td>월세 공제를 안 받으면 13만 원</td></tr></table>'''),
'car-insurance': dict(name='자동차 보험료', h1='자동차 보험료 계산기',
  desc='나이, 차종, 가입 경력으로 1년 자동차 보험료가 대략 얼마쯤인지 범위로 알려드려요.',
  fields=[seg('age','운전자 나이',[('2.3','21~25세'),('1.75','26~29세'),('1','30대'),('0.92','40대'),('0.9','50대'),('1.05','60대+')],2),
          seg('car','차종',[('0.72','경차'),('0.86','준중형'),('1','중형'),('1.2','대형·SUV'),('1.6','수입차')],2),
          seg('exp','보험 가입 경력',[('1.6','처음 가입'),('1.2','1~3년'),('1','3년 이상')],2),
          seg('who','운전자 범위',[('1','나만'),('1.08','부부'),('1.2','가족'),('1.45','누구나')],0,opt=True),
          seg('km','1년 주행거리 (마일리지 할인)',[('1','1만km 넘게'),('0.85','1만km 이하'),('0.75','5천km 이하')],0,opt=True)],
  more='운전자 범위·주행거리 (선택)', nudge='가족도 같이 운전하나요?', nudge_sub='운전자 범위와 주행거리로 보험료가 달라져요',
  note='보험사 공시 견적이 아니라, 보도된 평균 보험료와 할인·할증 비율로 만든 대략적인 범위예요. 사고 이력, 차량 가격, 특약에 따라 크게 달라지니 보험사 다이렉트 견적으로 꼭 확인하세요.',
  article='''<h2>보험료를 좌우하는 것들</h2>
<ul><li><b>나이</b>: 20대 초반이 가장 비싸요. 만 26세, 30세, 35세처럼 연령 구간이 바뀔 때마다 보험료가 내려가요.</li>
<li><b>가입 경력</b>: 처음 가입하면 할증이 붙어요. 부모님 보험에 운전자로 올라가 있던 기간도 경력으로 인정받을 수 있어요.</li>
<li><b>차종</b>: 차 값과 수리비가 비쌀수록 자기차량손해(자차) 보험료가 올라가요. 수입차는 부품값 때문에 특히 비싸요.</li>
<li><b>운전자 범위</b>: 나만 운전하면 가장 싸고, 누구나 운전하게 하면 가장 비싸요.</li>
<li><b>주행거리</b>: 덜 탈수록 마일리지 특약으로 연말에 일부를 돌려받아요.</li></ul>
<h2>이 계산기의 기준</h2>
<p>30대·중형차·가입 경력 3년 이상·본인 한정을 연 80만 원 정도로 보고, 나이·차종·경력별 비율을 곱해 범위로 보여드려요. 실제 보험료는 보험사마다 수십만 원씩 차이 나니 여러 곳을 비교해 보세요.</p>'''),
'used-car': dict(name='중고차 감가', h1='중고차 시세 계산기',
  desc='신차 가격, 연식, 주행거리로 내 차를 팔 때 받을 수 있는 대략적인 중고차 시세를 계산해요.',
  fields=[seg('brand','제조사',[('dom','국산차'),('imp','수입차')]),
          money('price','신차 가격 (출고가)',30000000,add=M(1e7,1e6,1e5)),
          number('year','최초 등록 연도',2022,'년'),
          number('km','주행거리',6,'만km',[3,6,10]),
          seg('acc','사고 이력',[('0','없음'),('5','단순 교환'),('15','사고 있음')],0,opt=True)],
  more='사고 이력 입력 (선택)', nudge='사고나 부품 교환 이력이 있나요?', nudge_sub='사고 이력은 시세를 크게 낮춰요',
  note='국산·수입차 평균 감가 흐름으로 만든 추정치예요. 인기 차종, 색상, 옵션, 관리 상태에 따라 실제 시세는 위아래로 많이 달라져요.',
  article='''<h2>중고차 값은 이렇게 떨어져요</h2>
<p>차는 출고하자마자 가장 많이 떨어지고, 그 뒤로는 해마다 조금씩 떨어져요.</p>
<table><tr><th>차령</th><th>국산차 잔존가치</th><th>수입차 잔존가치</th></tr>
<tr><td>1년</td><td>약 80%</td><td>약 72%</td></tr><tr><td>3년</td><td>약 64%</td><td>약 53%</td></tr>
<tr><td>5년</td><td>약 51%</td><td>약 39%</td></tr><tr><td>7년</td><td>약 41%</td><td>약 29%</td></tr></table>
<p>주행거리는 1년에 1만5천km를 보통으로 봐요. 이보다 많이 탔으면 1만km마다 약 2%씩 낮게, 적게 탔으면 조금 높게 쳐요. 사고 이력은 단순 교환이면 약 5%, 골격 사고가 있으면 15% 넘게 낮아질 수 있어요.</p>
<p>정확한 시세는 중고차 플랫폼의 내 차 팔기 견적으로 확인하세요.</p>'''),
'acquisition-tax': dict(name='취득세', h1='주택 취득세 계산기',
  desc='집값과 주택 수로 2026년 주택 취득세와 지방교육세, 농어촌특별세를 계산해요.',
  fields=[money('price','집값 (취득가액)',300000000,add=M(1e8,1e7,1e6)),
          seg('n','이 집을 사면 몇 주택?',[('1','1주택'),('2','2주택'),('3','3주택'),('4','4주택+')]),
          seg('adj','조정대상지역인가요?',[('no','아니요'),('yes','예')],show='n=2|3'),
          seg('big','전용면적',[('s','85㎡ 이하'),('b','85㎡ 초과')],opt=True),
          seg('first','생애최초 주택 구입',[('no','아니요'),('yes','예')],opt=True,show='n=1')],
  more='면적·생애최초 입력 (선택)', nudge='생애 첫 집인가요?', nudge_sub='생애최초면 최대 200만 원 감면돼요',
  note='개인이 주택을 유상으로 살 때 기준이에요. 일시적 2주택, 분양권·입주권, 법인 취득은 세율이 다를 수 있어요.',
  article='''<h2>2026년 주택 취득세율</h2>
<table><tr><th>구분</th><th>조정대상지역</th><th>그 외 지역</th></tr>
<tr><td>1주택</td><td colspan="2">6억 이하 1% · 6~9억 1~3% · 9억 초과 3%</td></tr>
<tr><td>2주택</td><td>8%</td><td>1~3%</td></tr><tr><td>3주택</td><td>12%</td><td>8%</td></tr>
<tr><td>4주택 이상</td><td>12%</td><td>12%</td></tr></table>
<p>6억~9억 원 구간은 <b>(집값 ÷ 1억 × 2/3 − 3)%</b>로 세율이 조금씩 올라가요. 예를 들어 7.5억이면 2%예요.</p>
<h2>같이 내는 세금</h2>
<ul><li><b>지방교육세</b>: 일반세율이면 취득세율의 10%(0.1~0.3%), 8%·12% 중과면 0.4%</li>
<li><b>농어촌특별세</b>: 전용 85㎡ 초과일 때만. 일반 0.2%, 8% 중과 0.6%, 12% 중과 1.0%</li></ul>
<p>생애최초로 12억 원 이하 주택을 사면 취득세를 최대 200만 원까지 감면받을 수 있어요(요건 확인 필요). 조정대상지역은 정부 발표에 따라 바뀌니, 계약 전 꼭 확인하세요.</p>'''),
'cheongyak': dict(name='청약 가점', h1='청약 가점 계산기',
  desc='무주택 기간, 부양가족 수, 청약통장 가입 기간으로 내 청약 가점(84점 만점)을 계산해요.',
  fields=[number('home','무주택 기간',5,'년',[1,3,5,10,15]),
          seg('dep','부양가족 수 (본인 제외)',[('0','0명'),('1','1명'),('2','2명'),('3','3명'),('4','4명'),('5','5명'),('6','6명+')],1),
          number('acct','청약통장 가입 기간',5,'년',[1,2,5,10,15])],
  note='무주택 기간은 만 30세(그 전에 결혼했으면 혼인신고일)부터 세요. 만 30세 미만 미혼이면 무주택 점수는 0점이에요. 최종 점수는 청약홈에서 확인하세요.',
  article='''<h2>청약 가점 배점표 (84점 만점)</h2>
<table><tr><th>항목</th><th>점수</th><th>계산</th></tr>
<tr><td>무주택 기간</td><td>최대 32점</td><td>1년 미만 2점, 1년마다 2점씩, 15년 이상 32점</td></tr>
<tr><td>부양가족 수</td><td>최대 35점</td><td>0명 5점, 1명마다 5점씩, 6명 이상 35점</td></tr>
<tr><td>청약통장 가입 기간</td><td>최대 17점</td><td>6개월 미만 1점, 1년 미만 2점, 이후 1년마다 1점, 15년 이상 17점</td></tr></table>
<h2>부양가족으로 인정되는 사람</h2>
<ul><li>배우자 (따로 살아도 인정)</li><li>자녀 (만 30세 이상은 1년 이상 같은 등본에 있어야 해요)</li>
<li>부모님 등 직계존속 (내가 세대주이고, 3년 이상 같은 등본에 있어야 해요)</li></ul>
<p>인기 단지는 당첨 가점이 60~70점대까지 올라가기도 해요. 가점이 낮다면 추첨제 물량이나 특별공급도 함께 알아보세요.</p>'''),
'exchange': dict(name='환율', h1='환율 계산기',
  desc='오늘 환율로 달러, 엔화, 유로, 위안화를 원화로, 원화를 외화로 바로 바꿔요.',
  fields=[seg('cur','통화',[('USD','달러'),('JPY','엔 (100엔)'),('EUR','유로'),('CNY','위안')]),
          seg('dir','바꾸는 방향',[('f2k','외화 → 원'),('k2f','원 → 외화')]),
          number('amt','금액',100,'달러'),
          number('rate','기준 환율 (직접 고칠 수 있어요)',1351.5,'원'),
          seg('mode','어떻게 바꾸나요?',[('mid','기준 환율'),('buy','현찰 살 때'),('sell','현찰 팔 때')],0,opt=True),
          number('pref','환율 우대',0,'%',[30,50,80,90],opt=True)],
  more='현찰 환전·환율 우대 (선택)', nudge='여행 가려고 환전하나요?', nudge_sub='은행 현찰 환율과 우대율까지 계산해요',
  note='기준 환율은 매일 자동으로 갱신되는 국제 기준 환율(유럽중앙은행 고시)이라 은행 매매기준율과 조금 다를 수 있어요. 은행 고시 환율을 알면 직접 고쳐 넣으세요.',
  article='''<h2>은행에서 환전하면 왜 더 비쌀까?</h2>
<p>은행은 <b>매매기준율</b>에 수수료(스프레드)를 붙여서 팔고, 빼서 사요. 그래서 현찰을 살 때는 기준 환율보다 비싸고, 팔 때는 싸요.</p>
<table><tr><th>통화</th><th>현찰 수수료 (대략)</th></tr>
<tr><td>달러, 엔</td><td>약 1.75%</td></tr><tr><td>유로</td><td>약 1.99%</td></tr><tr><td>위안</td><td>약 5%</td></tr></table>
<p><b>환율 우대</b>는 이 수수료를 깎아주는 거예요. 우대 90%면 수수료가 1.75%에서 0.175%로 줄어요. 은행 앱 환전이나 환전 우대 쿠폰을 쓰면 우대율이 높아요.</p>'''),
'utility': dict(name='전기·가스요금', h1='전기·가스요금 계산기',
  desc='한 달 사용량으로 2026년 주택용 전기요금(누진제)과 서울 도시가스 요금을 계산해요.',
  fields=[seg('kind','요금 종류',[('elec','전기요금'),('gas','가스요금')]),
          number('kwh','한 달 전기 사용량',300,'kWh',[200,300,400],show='kind=elec'),
          seg('season','사용 시기',[('n','7·8월 말고'),('s','7·8월 (여름)')],show='kind=elec'),
          number('m3','한 달 가스 사용량',50,'㎥',[30,50,100],show='kind=gas')],
  note='전기는 주택용 저압, 가스는 서울 주택용 요금 기준 추정치예요. 지역, 아파트 종합계약, 복지 할인에 따라 고지서와 다를 수 있어요.',
  article='''<h2>주택용 전기요금 누진제 (저압)</h2>
<table><tr><th>구간</th><th>사용량 (7·8월)</th><th>기본요금</th><th>1kWh당</th></tr>
<tr><td>1단계</td><td>200kWh 이하 (300 이하)</td><td>910원</td><td>120.0원</td></tr>
<tr><td>2단계</td><td>201~400kWh (301~450)</td><td>1,600원</td><td>214.6원</td></tr>
<tr><td>3단계</td><td>400kWh 초과 (450 초과)</td><td>7,300원</td><td>307.3원</td></tr></table>
<p>여기에 기후환경요금(1kWh당 9원)과 연료비조정요금(1kWh당 5원)을 더하고, 부가세 10%와 전력산업기반기금 2.7%가 붙어요. 400kWh를 넘기는 순간 3단계 요금이 적용되니 여름철 에어컨 사용량을 조심하세요.</p>
<h2>서울 도시가스 요금</h2>
<p>주택용은 1MJ당 약 22.53원, 기본요금은 월 1,250원이에요. 계량기의 ㎥ 사용량에 열량(1㎥당 약 42.7MJ)을 곱해 MJ로 바꾼 뒤 요금을 매기고, 부가세 10%가 붙어요.</p>'''),
}

def head(title, desc, path=''):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light only">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="apple-mobile-web-app-title" content="머니척척">
<meta name="naver-site-verification" content="c2d9fecf3d003e7d2068947ac73479c16fdaa080" />
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9525174569093022" crossorigin="anonymous"></script>
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="claude:search" content="{E(desc)} 한국어 돈 계산기 사이트 머니척척의 페이지로, 흰 바탕에 초록 포인트의 둥근 카드 디자인입니다.">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{path}">
<link rel="canonical" href="{BASE}{path}">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.css">
<link rel="stylesheet" href="assets/style.css?v={VER}">
</head>'''

HEADER = '''<header><div class="wrap">
  <a class="logo" href="index.html"><i>₩</i>머니척척</a>
  SEARCHBOX
  <button class="sbtn" type="button" aria-label="계산기 검색"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M11 18a7 7 0 1 1 0-14 7 7 0 0 1 0 14M20 20l-4-4"/></svg></button>
  MENU
</div></header>'''
FOOTER = '''<footer><div class="wrap">
  <div class="links"><a href="about.html">소개</a><a href="privacy.html">개인정보처리방침</a><a href="contact.html">문의하기</a><a href="index.html#all">전체 계산기</a></div>
  <div>머니척척의 모든 계산 결과는 참고용이며 법적 효력이 없습니다. 2026년 기준.</div>
</div></footer>
CALCSJS
<script src="assets/app.js?v=VERSION"></script>
</body>
</html>'''
AD = '<div class="ad">광고 영역</div>'

ALIAS = {'salary':'월급 세후 실수령 연봉표 급여','severance':'퇴직 퇴사','unemployment':'구직급여 실직 퇴사','weekly-pay':'알바 시급 주급 최저임금 아르바이트','insurance':'국민연금 건강보험 고용보험 장기요양','annual-leave':'휴가 연차수당 월차','loan':'주택담보 신용대출 상환 이자 원리금','car-loan':'차 할부 신차 중고차 신용점수','savings':'이자 예금 적금 만기','car-tax':'자동차세 연납','brokerage':'복비 부동산 수수료','rent-conversion':'전세 월세 전환율 보증금','pyeong':'평 제곱미터 면적 ㎡','vat':'부가가치세 세금계산서 공급가액','discount':'세일 할인가 퍼센트','margin':'마진 원가 판매가 수익','income-tax':'종소세 종합소득세 프리랜서 삼쩜삼 3.3 환급 5월','year-end-tax':'13월의 월급 연말정산 환급 카드 공제','car-insurance':'자동차보험 차보험 보험료','used-car':'중고차 시세 감가상각 내차팔기','acquisition-tax':'취득세 집 살때 세금 아파트','cheongyak':'청약 가점 청약통장 아파트 분양','exchange':'환율 달러 엔화 유로 위안 환전','utility':'전기세 전기요금 가스비 도시가스 누진세 관리비','gift-money':'축의금 부의금 조의금 결혼식 장례식 경조사','sebaetdon':'세뱃돈 설날 용돈 신권'}
SVG_FIND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M11 18a7 7 0 1 1 0-14 7 7 0 0 1 0 14M20 20l-4-4"/></svg>'

def searchbox(cls):
    return f'<div class="search {cls}">{SVG_FIND}<input class="find" type="search" placeholder="계산기 찾기 (예: 월급, 복비)" autocomplete="off" aria-label="계산기 검색"><div class="sres" hidden></div></div>'

def menu():
    cols = ''.join(f'<div><b>{E(g)}</b>' + ''.join(f'<a href="{s}.html">{E(n)}</a>' if s else f'<span>{E(n)} · 준비 중</span>' for s, n, *_ in items) + '</div>' for g, items in GROUPS)
    return f'<details class="menu"><summary><i aria-hidden="true">☰</i>전체 메뉴</summary><div class="mpanel"><div class="wrap">{searchbox("ms")}<div class="mcols">{cols}</div></div></div></details>'

def calcs_js():
    import json
    idx = [[s, nm, d + ' ' + ALIAS.get(s, ''), g] for g, it in GROUPS for s, nm, d, _ in it]
    return '<script>window.CALCS=' + json.dumps(idx, ensure_ascii=False) + '</script>'


def card(slug, name, d, ic):
    href = f'{slug}.html' if slug else '#'
    tag = '' if slug else '<span class="tag">준비 중</span>'
    return f'<a class="tool{"" if slug else " soon"}" href="{href}">{tag}<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{ICON[ic]}"/></svg></div><h3>{E(name)}</h3><p>{E(d)}</p></a>'

def field(f):
    k = f['k']; t = f['t']
    show = f' data-show="{f["show"]}"' if f.get('show') else ''
    if t == 'seg':
        btns = ''.join(f'<button type="button" data-v="{v}"{" class=\"on\"" if i == f["on"] else ""}>{E(l)}</button>' for i, (v, l) in enumerate(f['opts']))
        return f'<div class="fw"{show}><label>{E(f["label"])}</label><div class="seg" data-k="{k}">{btns}</div></div>'
    if t == 'date':
        tod = ' data-today' if f.get('today') else ''
        return f'<div class="fw"{show}><label for="f-{k}">{E(f["label"])}</label><div class="field"><input type="date" id="f-{k}" data-k="{k}" value="{f["d"]}"{tod}></div></div>'
    mode = 'numeric' if t == 'money' else 'decimal'
    val = f'{f["d"]:,}' if t == 'money' else f['d']
    hint = f'<div class="hint" id="h-{k}"></div>' if t == 'money' else ''
    chips = ''
    if f.get('chips'):
        def lab(v):
            if t != 'money': return f'{v}{f["unit"]}'
            return (f'{v//100000000}억' if v >= 1e8 and v % 100000000 == 0 else f'{v/10000:,.0f}만' if v >= 10000 else f'{v:,}') + ('원' if v < 10000 else '')
        chips = f'<div class="chips" data-for="{k}">' + ''.join(f'<button type="button" data-v="{v}">{lab(v)}</button>' for v in f['chips']) + '</div>'
    if f.get('add'):
        al = lambda v: '+' + (f'{v//100000000}억' if v >= 1e8 else f'{v//10000000}천만' if v >= 1e7 else f'{v//10000}만' if v >= 1e4 else f'{v//1000}천' if v >= 1e3 else f'{v}')
        chips = f'<div class="chips add" data-for="{k}">' + ''.join(f'<button type="button" data-add="{v}">{al(v)}</button>' for v in f['add']) + '<button type="button" class="reset" data-reset>초기화</button></div>'
    unit = f'<span>{f["unit"]}</span>' if f['unit'] else ''
    return f'<div class="fw"{show}><label for="f-{k}" id="l-{k}">{E(f["label"])}</label><div class="field"><input id="f-{k}" data-k="{k}" data-t="{t}" inputmode="{mode}" value="{val}">{unit}</div>{hint}{chips}</div>'

def group_of(slug):
    for g, items in GROUPS:
        if any(s == slug for s, *_ in items): return g, items

POP = ['salary','severance','weekly-pay','loan','car-loan','brokerage','gift-money','sebaetdon']
HERO_CHIPS = ['salary','severance','unemployment','loan','car-loan','car-tax','brokerage','rent-conversion','vat','margin','gift-money','sebaetdon']

def hero_chips(cur=''):
    names = {s: n for _, it in GROUPS for s, n, *_ in it if s}
    total = sum(len(it) for _, it in GROUPS)
    return ''.join(f'<a href="{s}.html"' + (' class="cur" aria-current="page"' if s == cur else '') + f'>{E(names[s])}</a>' for s in HERO_CHIPS) + f'<a class="allc" href="#all">계산기 {total}개 전체 보기 ↓</a>'

def all_groups():
    n = sum(1 for _, it in GROUPS for s, *_ in it if s)
    total = sum(len(it) for _, it in GROUPS)
    groups = ''.join(f'<div class="grp"><h3 class="gh">{E(g)}</h3><div class="grid">{"".join(card(*it) for it in items)}</div></div>' for g, items in GROUPS)
    return f'''<section class="band" id="all"><div class="wrap">
    <h2>전체 계산기</h2>
    <div class="muted">{f'계산기 {total}개 중 {n}개 이용 가능 · 나머지는 차례로 추가돼요' if n < total else f'돈 계산기 {total}개, 모두 무료로 쓸 수 있어요'}</div>
    {groups}
    {AD}
  </div></section>'''

def calc_page(slug, p, variant=None):
    g, items = group_of(slug)
    title = f'{p["h1"]} 2026 | {SITE}'
    chips = hero_chips(slug)
    main_f = ''.join(field(f) for f in p["fields"] if not f.get('opt'))
    opt_f = ''.join(field(f) for f in p["fields"] if f.get('opt'))
    if p.get('grid2'): main_f = '<div class="f2">' + main_f + '</div>'
    faq = ''
    if p.get('faq') or FAQS.get(slug):
        faq = '<h2>자주 묻는 질문</h2>' + ''.join(f'<details class="faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in (p.get('faq') or FAQS[slug]))
    sec = '<div id="r-sec"></div><div id="r-bars"></div>'
    note = f'<div class="note">{E(p["note"])}</div>'
    if opt_f:
        nb, ns = p.get('nudge', '더 정확하게 계산하기'), p.get('nudge_sub', '아래에서 추가 항목을 넣을 수 있어요')
        cards = f'<div class="calc"><div class="card"><h3>자세히 계산</h3><div class="muted">{E(p.get("more","추가 항목"))}. 바꾸면 위 결과에 바로 반영돼요.</div><form onsubmit="return false">{opt_f}</form></div><div class="card"><h3>계산 내역</h3>{sec}{note}</div></div>'
    else:
        nb, ns = '계산 내역 자세히 보기', '항목별로 얼마인지 아래에서 볼 수 있어요'
        cards = f'<div class="card dcard"><h3>계산 내역</h3>{sec}{note}</div>'
    RES = f'<a class="nudge" href="#detail"><span><b>{E(nb)}</b><small>{E(ns)}</small></span><i aria-hidden="true">↓</i></a>'
    detail = f'<section class="band" id="detail"><div class="wrap">{cards}</div></section>'
    return f'''{head(title, p["desc"], slug + ".html")}
<body data-calc="{slug}">
{HEADER}
<main>
  <section class="hero"><div class="wrap hgrid">
    <div class="ht">
      <div class="hcrumb"><a href="index.html">홈</a> · {E(g)}</div>
      <h1>{E(p.get("hero", p["h1"]))}</h1>
      <p>{E(p["desc"])}</p>
    </div>
    <div class="card hc" aria-live="polite">
      <h3>{E(p["h1"])}</h3>
      <form onsubmit="return false">{main_f}</form>
      <div class="hres">
        <div class="res-top"><div class="muted" id="r-label"></div><div class="big" id="r-main"></div><div class="muted" id="r-sub"></div></div>
        <div class="warn" id="r-warn" hidden></div>
        {RES}
      </div>
    </div>
    <div class="hero-links hk">{chips}</div>
  </div></section>
  {detail}
  <section class="band"><div class="wrap article">{p["article"]}{faq}</div></section>
  <div class="wrap">{AD}</div>
  {all_groups()}
</main>
{FOOTER}'''

def index_page():
    n = sum(1 for _, it in GROUPS for s, *_ in it if s)
    total = sum(len(it) for _, it in GROUPS)
    info = {sl: (nm, ic) for _, it in GROUPS for sl, nm, d, ic in it if sl}
    pop = ''.join(f'<a href="{sl}.html"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{ICON[info[sl][1]]}"/></svg></span>{E(info[sl][0])}</a>' for sl in POP)
    return f'''{head(f"{SITE} - 연봉 실수령액, 퇴직금, 대출 이자 등 돈 계산기 모음", "연봉 실수령액, 퇴직금, 실업급여, 대출 이자, 자동차 할부까지. 2026년 기준 돈 계산기를 한곳에서 무료로 쓰세요.")}
<body>
{HEADER}
<main>
  <section class="hero"><div class="wrap hgrid home">
    <div class="ht">
      <h1>내 돈 계산,<br>숫자만 넣으면 끝.</h1>
      <p>2026년 기준 돈 계산기 {n}개를 한곳에서 무료로.</p>
    </div>
    <div class="card hc popcard">
      <h3>많이 찾는 계산기</h3>
      <div class="pop">{pop}</div>
      <a class="allbtn" href="#all">계산기 {total}개 전체 보기 ↓</a>
    </div>
  </div></section>
  {all_groups()}
</main>
{FOOTER}'''

def text_page(slug, title, inner):
    return f'''{head(f"{title} | {SITE}", f"{SITE} {title}", slug + ".html")}
<body>
{HEADER}
<main><div class="wrap prose article">{inner}</div></main>
{FOOTER}'''

FAQS = {
'salary': [('실수령액이 회사에서 받는 금액과 조금 달라요.','비과세 항목(식대, 차량유지비 등), 부양가족 수, 회사가 고른 원천징수 비율(80·100·120%)에 따라 매달 떼는 세금이 달라져요. 차이는 연말정산 때 정산돼요.'),('비과세 식대는 얼마까지 인정되나요?','월 20만 원까지 소득세가 붙지 않아요. 식대를 넣으면 그만큼 세금과 4대보험료가 줄어요.'),('연봉에 퇴직금이 포함돼 있으면요?','퇴직금 포함 연봉이면 연봉을 13으로 나눈 금액이 실제 월급에 가까워요. 계약서에 퇴직금 포함 여부가 적혀 있는지 확인하세요.')],
'weekly-pay': [('주휴수당은 누가 받을 수 있나요?','1주에 15시간 이상 일하기로 했고, 그 주에 정해진 근무일을 모두 나왔다면 받을 수 있어요. 알바, 계약직도 똑같아요.'),('5인 미만 가게에서 일해도 받나요?','네. 주휴수당은 사업장 규모와 관계없이 적용돼요.'),('그만두는 주에도 받나요?','고용노동부 해석으로는 다음 주에 일할 예정이 없으면 마지막 주에는 주휴수당이 생기지 않아요.')],
'unemployment': [('자진 퇴사해도 받을 수 있나요?','원칙적으로는 안 돼요. 다만 임금 체불, 회사 이전으로 출퇴근이 어려워진 경우처럼 정당한 사유가 있으면 받을 수 있어요.'),('받으려면 어떤 조건이 필요한가요?','퇴사 전 18개월 동안 고용보험 가입 기간(피보험단위기간)이 180일 이상이고, 비자발적으로 퇴사했으며, 적극적으로 일자리를 찾아야 해요.'),('언제 신청해야 하나요?','퇴사 다음 날부터 12개월 안에 다 받아야 해서, 퇴사하면 바로 고용24에서 신청하는 게 좋아요. 처음 7일은 대기 기간이라 지급되지 않아요.')],
'insurance': [('회사도 4대보험료를 내나요?','국민연금과 건강보험은 회사와 근로자가 반씩 내요. 고용보험은 회사가 조금 더 내고, 산재보험은 회사가 전부 내요.'),('국민연금은 월급이 많아도 계속 오르나요?','아니요. 2026년 7월부터 기준소득월액 상한이 659만 원이라, 그보다 많이 벌어도 보험료는 같아요.')],
'annual-leave': [('입사 1년이 안 됐는데 연차가 있나요?','한 달을 개근할 때마다 1일씩 생겨서 첫해에 최대 11일이에요.'),('5인 미만 회사도 연차가 있나요?','상시 근로자 5인 미만 사업장은 법정 연차휴가 규정이 적용되지 않아요. 회사 규정이 따로 있는지 확인하세요.'),('못 쓴 연차는 어떻게 되나요?','회사가 연차 사용을 촉진하지 않았다면, 못 쓴 연차는 연차수당으로 받을 수 있어요.')],
'loan': [('원리금균등과 원금균등 중 뭐가 유리한가요?','총이자는 원금균등이 더 적어요. 대신 처음 몇 달 상환액이 커요. 매달 같은 금액이 편하면 원리금균등을 많이 골라요.'),('대출을 일찍 갚으면 수수료가 있나요?','보통 대출 후 3년 안에 갚으면 중도상환수수료가 붙어요. 요율은 상품마다 다르니 약정서를 확인하세요.')],
'car-loan': [('할부와 리스는 뭐가 다른가요?','할부는 차가 내 명의가 되고 매달 원금과 이자를 갚아요. 리스는 금융사 명의로 빌려 타다가 기간이 끝나면 반납하거나 인수해요.'),('선수금을 내면 얼마나 줄어드나요?','선수금만큼 할부 원금이 줄어서 월 납입금과 총이자가 같이 줄어요. 금융사에 따라 선수금이 많으면 금리를 낮춰 주기도 해요.')],
'brokerage': [('중개수수료에 부가세가 붙나요?','중개사무소가 일반과세자면 수수료의 10%를 부가세로 더 낼 수 있어요. 간이과세자면 더 적어요.'),('복비는 언제 내나요?','보통 잔금을 치르는 날 내요. 계약할 때 금액과 지급 시점을 미리 정해 두면 좋아요.')],
'gift-money': [('요즘 축의금 평균은 얼마인가요?','2026년 설문에서 평균은 약 9만 8천 원이었고, 가장 많이 내는 금액은 10만 원이었어요.'),('결혼식에 못 가면 얼마를 보내나요?','식사를 하지 않으니 참석할 때보다 한 단계 낮게 보내는 경우가 많아요. 가까운 사이가 아니면 5만 원이 무난해요.'),('부의금은 왜 홀수로 내나요?','3만, 5만, 7만 원처럼 홀수로 내는 관례가 있어요. 10만 원은 짝수지만 흔히 써요.')],
'sebaetdon': [('신권은 어디서 바꾸나요?','설 전 2주쯤부터 은행 창구에서 신권 교환을 해 줘요. 1인당 한도가 있으니 일찍 가는 게 좋아요.'),('세뱃돈은 보통 얼마나 주나요?','초등학생은 1만~3만 원, 중고등학생은 5만~10만 원, 대학생은 10만 원 이상을 많이 줘요.')],
'income-tax': [('3.3% 환급은 언제 받나요?','5월에 종합소득세를 신고하면 보통 6월 말쯤 신고한 계좌로 들어와요.'),('수입이 3,600만 원 이상이면요?','단순경비율 대신 기준경비율이나 장부로 신고해야 해서, 이 계산기보다 세금이 더 나올 수 있어요.')],
'year-end-tax': [('연말정산은 언제 하나요?','1월 중순 홈택스 간소화 서비스가 열리면 자료를 내고, 보통 2월이나 3월 월급에 환급액이 들어와요.'),('카드는 얼마나 써야 공제되나요?','총급여의 25%를 넘게 쓴 부분부터 공제돼요. 그 전까지는 혜택이 많은 신용카드, 넘은 뒤에는 공제율이 높은 체크카드가 유리해요.')],
'acquisition-tax': [('취득세는 언제까지 내야 하나요?','잔금을 치른 날(취득일)부터 60일 안에 신고하고 내야 해요. 늦으면 가산세가 붙어요.'),('일시적 2주택도 중과되나요?','이사 등으로 잠시 2주택이 된 경우, 정해진 기간 안에 기존 집을 팔면 1주택 세율을 적용받을 수 있어요.')],
'cheongyak': [('만 30세 전에는 무주택 점수가 없나요?','미혼이면 만 30세부터 세요. 그 전에 결혼했다면 혼인신고일부터 무주택 기간이 시작돼요.'),('배우자 통장 기간도 더해지나요?','배우자의 청약통장 가입 기간 일부를 최대 3점까지 더할 수 있어요. 자세한 기준은 모집공고를 확인하세요.')],
'exchange': [('환율은 언제 바뀌나요?','이 계산기의 기준 환율은 매일 아침 자동으로 갱신돼요. 은행 환율은 하루에도 여러 번 바뀌어요.'),('환전은 어디서 하는 게 싸요?','은행 앱으로 미리 신청하면 환율 우대를 크게 받을 수 있어요. 공항 환전소는 보통 가장 비싸요.')],
'utility': [('전기요금이 갑자기 많이 나왔어요.','사용량이 400kWh(7·8월은 450kWh)를 넘으면 3단계 단가가 적용돼 요금이 크게 올라요. 에어컨·전기난방을 많이 쓴 달인지 확인해 보세요.'),('가스 사용량은 어디서 보나요?','고지서나 계량기의 ㎥ 숫자를 보면 돼요. 지난달 숫자를 빼면 한 달 사용량이에요.')],
}
CONTACT = '''<h1>문의하기</h1>
<p>머니척척을 이용하면서 계산이 이상하거나, 바뀐 기준이 반영되지 않았거나, 추가했으면 하는 계산기가 있으면 언제든 알려 주세요.</p>
<h2>이메일</h2>
<p><a href="mailto:loftlife@naver.com">loftlife@naver.com</a></p>
<p>보내 주실 때 어떤 계산기에서, 어떤 값을 넣었는지 함께 적어 주시면 빨리 확인할 수 있어요. 보통 2~3일 안에 답장드려요.</p>
<h2>광고·제휴 문의</h2>
<p>머니척척에 배너 광고를 싣거나, 서비스 소개·제휴를 원하시는 개인과 업체도 환영해요. 같은 이메일로 보내 주시되, 메일 제목 앞에 <b>[광고문의]</b>를 붙여 주세요.</p>
<p><a class="btn" href="mailto:loftlife@naver.com?subject=%5B%EA%B4%91%EA%B3%A0%EB%AC%B8%EC%9D%98%5D%20">광고 문의 메일 쓰기</a></p>
<p>아래 내용을 함께 적어 주시면 빠르게 답변드릴 수 있어요.</p>
<ul><li>업체명 또는 이름</li><li>광고 형태 (배너, 소개글, 제휴 등)와 원하는 위치</li><li>희망 기간과 예산</li><li>회신받을 연락처</li></ul>
<h2>운영자 정보</h2>
<table><tr><th>상호</th><td>로프트라이프</td></tr><tr><th>대표자</th><td>오승현</td></tr><tr><th>이메일</th><td>loftlife@naver.com</td></tr></table>'''

ABOUT = '''<h1>머니척척 소개</h1>
<p>머니척척은 연봉 실수령액, 퇴직금, 실업급여, 대출 이자처럼 생활에 꼭 필요한 돈 계산을 쉽고 빠르게 할 수 있도록 만든 무료 계산기 모음이에요.</p>
<p>모든 계산은 이용자의 브라우저 안에서만 이루어지고, 입력한 숫자는 서버로 전송되거나 저장되지 않아요.</p>
<p>계산 기준은 2026년 법령과 공시된 요율이에요. 기준이 바뀌면 업데이트하지만, 결과는 참고용이며 정확한 금액은 관련 기관에서 확인해 주세요.</p>
<h2>이런 기준으로 만들어요</h2>
<ul><li>국세청, 고용노동부, 국민연금공단, 한국전력 등 공공기관이 발표한 기준을 먼저 확인해요.</li>
<li>공식 표가 없는 계산기(자동차 보험료, 중고차 시세 등)는 추정치라고 분명히 적어 둬요.</li>
<li>세율과 요율이 바뀌면 계산기와 설명글을 함께 고쳐요.</li></ul>
<h2>운영</h2>
<p>머니척척은 로프트라이프(대표 오승현)가 운영해요. 오류 제보와 제안은 <a href="contact.html">문의하기</a>로 보내 주세요.</p>'''
PRIVACY = '''<h1>개인정보처리방침</h1>
<p>로프트라이프(이하 "운영자")가 운영하는 머니척척(money.chuckchuck.kr, 이하 "사이트")은 이용자의 개인정보를 소중히 여기며, 「개인정보 보호법」 등 관련 법령을 지킵니다.</p>
<h2>1. 수집하는 개인정보</h2>
<p>사이트는 회원가입이 없으며 이름, 연락처 같은 개인정보를 직접 수집하지 않습니다. 계산기에 입력한 값은 이용자의 브라우저 안에서만 계산되고, 서버로 전송되거나 저장되지 않습니다.</p>
<p>이메일로 문의하는 경우, 답변을 위해 이용자가 보낸 이메일 주소와 문의 내용을 받게 되며 답변이 끝나면 지체 없이 삭제합니다.</p>
<h2>2. 쿠키와 광고</h2>
<p>사이트는 Google AdSense를 통해 광고를 게재합니다.</p>
<ul><li>Google을 포함한 제3자 광고 공급업체는 쿠키를 사용하여 이용자가 이 사이트나 다른 웹사이트를 방문한 기록을 바탕으로 광고를 게재합니다.</li>
<li>Google은 광고 쿠키를 사용하여 이용자가 이 사이트 및 인터넷의 다른 사이트를 방문한 기록을 기반으로 이용자에게 적절한 광고를 게재할 수 있습니다.</li>
<li>이용자는 <a href="https://adssettings.google.com" rel="nofollow">Google 광고 설정</a>에서 맞춤 광고를 끌 수 있습니다. 또는 <a href="https://www.aboutads.info/choices" rel="nofollow">www.aboutads.info</a>에서 제3자 공급업체의 맞춤 광고용 쿠키를 거부할 수 있습니다.</li>
<li>쿠키는 브라우저 설정에서 언제든 삭제하거나 저장을 거부할 수 있습니다. 다만 일부 기능이나 광고 표시가 달라질 수 있습니다.</li></ul>
<p>Google이 광고 쿠키로 수집하는 정보의 처리에 대해서는 <a href="https://policies.google.com/technologies/ads" rel="nofollow">Google 광고 정책</a>을 참고하세요.</p>
<h2>3. 방문 통계</h2>
<p>사이트 개선을 위해 방문 수, 접속 기기, 유입 경로 같은 익명 통계를 수집할 수 있으며, 이 정보로 개인을 식별하지 않습니다.</p>
<h2>4. 개인정보의 제3자 제공</h2>
<p>운영자는 이용자의 개인정보를 제3자에게 제공하지 않습니다. 다만 법령에 따라 요구되는 경우는 예외로 합니다.</p>
<h2>5. 개인정보 보호책임자</h2>
<table><tr><th>상호</th><td>로프트라이프</td></tr><tr><th>책임자</th><td>오승현</td></tr><tr><th>이메일</th><td>loftlife@naver.com</td></tr></table>
<h2>6. 방침의 변경</h2>
<p>이 방침이 바뀌면 사이트에 공지합니다.</p>
<p>시행일: 2026년 12월 17일</p>'''

def main():
    os.makedirs(OUT, exist_ok=True)
    files = {'index.html': index_page(), 'about.html': text_page('about', '소개', ABOUT), 'privacy.html': text_page('privacy', '개인정보처리방침', PRIVACY), 'contact.html': text_page('contact', '문의하기', CONTACT)}
    for slug, p in PAGES.items():
        files[f'{slug}.html'] = calc_page(slug, p)
    urls = [BASE] + [BASE + n for n in sorted(files) if n != 'index.html']
    files['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>{__import__("datetime").date.today().isoformat()}</lastmod></url>\n' for u in urls) + '</urlset>\n'
    files['ads.txt'] = 'google.com, pub-9525174569093022, DIRECT, f08c47fec0942fa0\n'
    files['robots.txt'] = f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n'
    for name, s in files.items():
        open(os.path.join(OUT, name), 'w').write(s.replace('VERSION', VER).replace('  SEARCHBOX\n', '  ' + searchbox('hs') + '\n').replace('  MENU\n', '  ' + menu() + '\n').replace('CALCSJS\n', calcs_js() + '\n'))
    print(len(files), 'pages')

if __name__ == '__main__':
    main()
