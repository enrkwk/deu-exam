# -*- coding: utf-8 -*-
"""빅데이터 기말 내용. 교재3 Ch12 데이터 시각화 + 교재2 Ch11 인공지능 분석 (강의 노트북 · 교안 PDF 기준).
코드 안 ⟦단어⟧ / ⟦단어|키⟧ = 형광(문법 카드) = 문제 빈칸.

지금 페이지는 예제 코드만 씁니다: 챕터의 title·tag·scope·short·qtitle, steps(코드·포인트)와 SYN만 사용.
INTRO_HTML·PY_HTML·LIB_HTML·AI_HTML·IMPORTS와 챕터의 libs·concept·sum은 예전 이론판 내용으로 지금은 페이지에 안 나옵니다.
"""

INTRO_HTML = r'''
<p class="intro">기말 범위는 <b>교재3 Ch12 데이터 시각화</b>(11~12주차)와 <b>교재2 Ch11 인공지능 분석</b>(13~14주차)입니다. 중간고사판과 같은 양식으로 각 챕터는 <b>① 쓰는 라이브러리 → ② 전체 코드 → ③ 한 줄씩 해석(읽는 법 + 설명) → ④ 알아둘 개념 → ⑤ 문법 요약</b> 순서입니다. 코드의 <mark class="demo">형광 단어</mark>를 누르면 그 문법의 뜻이 바로 뜨고, <b>문제</b> 메뉴에서 같은 자리가 빈칸으로 나옵니다.</p>
<p class="intro">import · 클래스 → 객체 → 메서드 같은 파이썬 기초는 중간고사 때 정리한 것과 같습니다. 아래 <a href="#py">준비 1</a>은 <b>이번 범위에 새로 나오는 문법</b>만 모았습니다.</p>

<div class="lens" role="toolbar" aria-label="핵심 문법 보기">
  <span class="lens-label">핵심 문법</span>
  <button type="button" data-hide="0" aria-pressed="true">보이기</button>
  <button type="button" data-hide="1" aria-pressed="false">가리기 <span class="n">눌러서 하나씩 확인</span></button>
</div>
'''

PY_HTML = r'''
<section id="py">
<h2>준비 1 · 이번 범위에 새로 나오는 파이썬 문법</h2>
<p class="scope"><span>먼저 읽기</span>시각화·워드 클라우드·인공지능 코드에서 처음 보는 문법만 골랐습니다. 예시는 전부 강의 노트북 코드입니다.</p>
<div class="card">
<h3>enumerate · zip (번호 붙이기 · 짝짓기)</h3>
<ol class="walk">
<li><pre class="code"><code>xs=[i for i, _ in enumerate(error)]</code></pre><p class="read"><span>읽기</span>error의 각 값에 0부터 번호를 붙여, 번호만 모아 xs를 만들어라.</p><p><code>enumerate(리스트)</code>는 <b>(번호, 값)</b> 쌍을 줍니다. 값은 안 쓰니까 이름 대신 <code>_</code>(버리는 변수)로 받음 → <code>[0, 1, 2, …]</code>.</p></li>
<li><pre class="code"><code>error=[(x - y) for x, y in zip(actual, predicted)]</code></pre><p class="read"><span>읽기</span>actual과 predicted를 같은 위치끼리 짝지어 (실제 − 예측)을 모아라.</p><p><code>zip(a, b)</code>: 같은 위치끼리 묶음. 중간고사 상관분석 <code>dot</code> 함수와 같은 모양.</p></li>
<li><pre class="code"><code>for i, j, k in zip(labels, height, weight):</code></pre><p class="read"><span>읽기</span>이름·키·몸무게를 같은 순서끼리 하나씩 꺼내 i, j, k라 하자.</p><p>zip은 세 개 이상도 묶을 수 있음.</p></li>
</ol>
</div>
<div class="card">
<h3>// 몫 · min · range</h3>
<ol class="walk">
<li><pre class="code"><code>min(grade // 10 * 10, 90)</code></pre><p class="read"><span>읽기</span>점수를 10으로 나눈 몫에 10을 곱한 값과 90 중 작은 것.</p><p><code>//</code>는 <b>몫</b>(소수점 버림): 87 // 10 = 8 → ×10 = 80. 100점은 100이 되지만 <code>min(…, 90)</code>으로 90 구간에 넣음.</p></li>
<li><pre class="code"><code>[10 * i for i in range(11)]</code></pre><p class="read"><span>읽기</span>0~10까지의 i에 10을 곱한 리스트.</p><p><code>range(11)</code> = 0, 1, …, 10 (11은 포함 안 됨) → <code>[0, 10, 20, …, 100]</code>.</p></li>
<li><pre class="code"><code>np.arange(1, 10, 0.1)</code></pre><p class="read"><span>읽기</span>1부터 10 전까지 0.1 간격의 배열.</p><p>range는 정수 간격만, numpy <code>arange</code>는 <b>소수 간격</b>도 됨.</p></li>
</ol>
</div>
<div class="card">
<h3>파일 열기 모드 (w · a · r)</h3>
<ol class="walk">
<li><pre class="code"><code>file=open("./proverb.txt", 'w')
file.write(contents)
file.close()</code></pre><p class="read"><span>읽기</span>proverb.txt를 쓰기 모드로 열어 contents를 쓰고 닫아라.</p><p><code>'w'</code> = write: 새로 씀(<b>있던 내용은 지워짐</b>). 다 쓰면 <code>close()</code>.</p></li>
<li><pre class="code"><code>file=open("./hello.txt",'a')</code></pre><p class="read"><span>읽기</span>hello.txt를 이어 쓰기 모드로 열어라.</p><p><code>'a'</code> = append: <b>기존 내용 뒤에 덧붙임</b>. 그래서 셀을 두 번 실행하면 fruits.txt에 과일이 두 줄 들어감.</p></li>
<li><pre class="code"><code>with open(file, 'r', newline='') as filereader:</code></pre><p class="read"><span>읽기</span>file을 읽기 모드로 열어 filereader라 부르자 (블록이 끝나면 자동으로 닫힘).</p><p><code>'r'</code> = read. <code>with</code>를 쓰면 close를 안 써도 됨.</p></li>
</ol>
</div>
<div class="card">
<h3>문자열 다루기 (split · strip · 특수 문자)</h3>
<ol class="walk">
<li><pre class="code"><code>contents=row.split()</code></pre><p class="read"><span>읽기</span>한 줄을 공백 기준으로 잘라 단어 리스트로 만들어라.</p><p>괄호 안을 비우면 스페이스·탭·줄바꿈 모두 기준.</p></li>
<li><pre class="code"><code>i.strip('.').strip(',')</code></pre><p class="read"><span>읽기</span>양 끝의 마침표를 떼고, 다시 양 끝의 쉼표를 떼라.</p><p><code>strip</code>은 <b>양 끝</b>만 지움(가운데는 그대로). 점으로 이어 여러 번.</p></li>
<li><pre class="code"><code>fruits[i]+'\t'
content+ '\n'</code></pre><p class="read"><span>읽기</span>과일 이름 뒤에 탭, 내용 뒤에 줄바꿈.</p><p><code>'\t'</code> 탭, <code>'\n'</code> 줄바꿈. 문자열끼리 <code>+</code>는 이어 붙이기.</p></li>
<li><pre class="code"><code>autopct='%.2f%%'</code></pre><p class="read"><span>읽기</span>소수점 둘째 자리 숫자 뒤에 % 기호.</p><p><code>%.2f</code> = 소수 둘째 자리, <code>%%</code> = 글자 % 하나 → <code>55.00%</code>.</p></li>
</ol>
</div>
<div class="card">
<h3>딕셔너리 · Counter · sorted + lambda</h3>
<ol class="walk">
<li><pre class="code"><code>word_counts=Counter(f1)
dict(word_counts)</code></pre><p class="read"><span>읽기</span>f1의 단어마다 몇 번 나왔는지 세어라.</p><p><code>Counter</code>는 <b>{단어: 개수}</b> 딕셔너리처럼 동작. <code>.items()</code> (키, 값) 쌍 · <code>.keys()</code> 키 · <code>.values()</code> 값.</p></li>
<li><pre class="code"><code>wc=sorted(word_counts.items(), key=lambda count:count[1], reverse=True)</code></pre><p class="read"><span>읽기</span>(단어, 개수) 쌍들을 개수 기준으로 큰 것부터 정렬해라.</p><p><code>lambda 입력: 결과</code> = 이름 없는 한 줄 함수. <code>count[1]</code> = 쌍의 1번(개수). <code>reverse=True</code> 내림차순.</p></li>
<li><pre class="code"><code>arrowprops={'color':'green'}
df_wine.astype({'label':'int'})</code></pre><p class="read"><span>읽기</span>화살표 색은 초록. label 열을 정수로 바꿔라.</p><p>설정을 <b>{이름: 값}</b> 딕셔너리로 넘기는 인자가 자주 나옴.</p></li>
</ol>
</div>
<div class="card">
<h3>튜플 · 줄 잇기(\) · 느낌표 명령</h3>
<ol class="walk">
<li><pre class="code"><code>xy=(2, 1)
figsize=(20,5)</code></pre><p class="read"><span>읽기</span>좌표 (2, 1). 가로 20, 세로 5.</p><p>소괄호로 묶은 값 = <b>튜플</b>. 좌표·크기처럼 묶음 값에 씀.</p></li>
<li><pre class="code"><code>train, test = train_test_split(df_wine, test_size=0.3, random_state=0,\
                               stratify=df_wine['label'])</code></pre><p class="read"><span>읽기</span>(한 줄이 길어서 다음 줄로 이어짐)</p><p>줄 끝의 <code>\</code> = <b>다음 줄과 이어진 한 문장</b>. 괄호 안에서는 <code>\</code> 없이도 이어짐.</p></li>
<li><pre class="code"><code>!pip install folium</code></pre><p class="read"><span>읽기</span>folium을 설치해라.</p><p><code>!</code>로 시작 = 파이썬이 아닌 명령어(코랩·주피터).</p></li>
</ol>
</div>
</section>
'''

LIB_HTML = r'''
<section id="lib">
<h2>준비 2 · 라이브러리 · import 총정리</h2>
<p class="scope"><span>손코딩 핵심</span>기말 범위 코드의 import 문을 전부 모았습니다. <b>문제</b> 메뉴 맨 위 “0. import 문 총정리”가 이 표의 빈칸 문제입니다.</p>
<div class="card key">
<h3>시각화 (Ch12)</h3>
<div class="tbl"><table>
<tr><th>import 문</th><th>무엇</th><th>쓰는 곳</th></tr>
<tr><td><code>import seaborn as sns</code></td><td>통계 시각화 (lmplot · pairplot · heatmap)</td><td>12-1 · 11장</td></tr>
<tr><td><code>from matplotlib import pyplot as plt</code><br><code>import matplotlib.pyplot as plt</code></td><td>차트 그리기 (두 줄은 같은 뜻)</td><td>12-2 ~ 11장 전체</td></tr>
<tr><td><code>import numpy as np</code></td><td>배열 · arange · sin · nan</td><td>전체</td></tr>
<tr><td><code>from collections import Counter</code></td><td>개수 세기</td><td>히스토그램 · 워드 클라우드</td></tr>
<tr><td><code>import glob</code></td><td>파일 이름 패턴으로 찾기 (<code>*.txt</code>)</td><td>12-3</td></tr>
<tr><td><code>import matplotlib.font_manager as fm</code></td><td>글꼴 설정</td><td>12-3</td></tr>
<tr><td><code>from wordcloud import WordCloud</code></td><td>워드 클라우드</td><td>12-3</td></tr>
<tr><td><code>from PIL import Image</code></td><td>이미지 열기 (마스크)</td><td>12-3</td></tr>
<tr><td><code>import folium</code></td><td>지도 시각화</td><td>12-4</td></tr>
<tr><td><code>import requests</code></td><td>웹에 요청 보내기</td><td>12-4</td></tr>
<tr><td><code>from pandas.io.json import json_normalize</code></td><td>JSON → 표 (지금 판다스는 <code>pd.json_normalize</code>)</td><td>12-4</td></tr>
</table></div>
</div>
<div class="card key">
<h3>인공지능 분석 (Ch11)</h3>
<div class="tbl"><table>
<tr><th>import 문</th><th>무엇</th><th>쓰는 곳</th></tr>
<tr><td><code>from sklearn.datasets import load_wine</code></td><td>사이킷런 내장 와인 데이터</td><td>11-1~6</td></tr>
<tr><td><code>from sklearn.model_selection import train_test_split</code></td><td>학습 / 테스트 나누기</td><td>전체</td></tr>
<tr><td><code>from sklearn.neighbors import KNeighborsClassifier</code></td><td>K-NN 분류</td><td>11-4</td></tr>
<tr><td><code>from sklearn.ensemble import RandomForestClassifier</code></td><td>랜덤 포레스트</td><td>11-6 · 13 · 20 · LAB</td></tr>
<tr><td><code>from sklearn import svm</code></td><td>SVM (<code>svm.SVC</code>)</td><td>11-12</td></tr>
<tr><td><code>from sklearn import metrics</code></td><td>평가 (<code>metrics.accuracy_score</code>)</td><td>전체</td></tr>
<tr><td><code>from sklearn.metrics import classification_report</code><br><code>from sklearn.metrics import f1_score</code></td><td>정밀도·재현율·F1 표 / F1 점수</td><td>11-11</td></tr>
<tr><td><code>import plotly.express as px</code></td><td>인터랙티브 차트 (히스토그램)</td><td>11-14</td></tr>
<tr><td><code>from statsmodels.formula.api import ols, glm</code></td><td>공식(문자열)으로 회귀</td><td>11-17</td></tr>
<tr><td><code>from keras.models import Sequential</code><br><code>from keras.layers import Dense</code></td><td>인공신경망 틀 / 층</td><td>11-21</td></tr>
<tr><td><code>from sklearn.preprocessing import LabelEncoder</code><br><code>from keras.utils import np_utils</code></td><td>레이블 → 번호 / 원핫 인코딩</td><td>11-26</td></tr>
</table></div>
</div>
<div class="card">
<h3>손코딩에서 자주 틀리는 것</h3>
<ul>
<li><code>from matplotlib import pyplot as plt</code> = <code>import matplotlib.pyplot as plt</code> (둘 다 정답). <code>import matplotlib as plt</code>는 틀림.</li>
<li>모듈 이름: <code>neighbors</code>(복수) · <code>ensemble</code> · <code>svm</code> · <code>metrics</code>(복수) · <code>model_selection</code> · <code>preprocessing</code> · <code>datasets</code>(복수)</li>
<li>평가 함수 순서: 교재 11장은 <code>accuracy_score(pred, test_Y)</code> (예측이 먼저). 정확도는 순서가 바뀌어도 값이 같지만 <code>classification_report</code>는 정밀도·재현율이 서로 바뀝니다.</li>
<li>시각화는 <code>plt.show()</code> <b>전에</b> <code>savefig</code>해야 그림이 저장됨.</li>
<li>folium 좌표 순서는 <b>[위도, 경도]</b> = [37.56…, 126.97…].</li>
<li>keras 출력층 뉴런 수 = 클래스 수(7), 활성화는 <code>softmax</code>. 손실은 <code>categorical_crossentropy</code>.</li>
</ul>
</div>
</section>
'''

AI_HTML = r'''
<section id="ai">
<h2>Ch11 개념 · 인공지능을 활용한 데이터 분석</h2>
<p class="scope"><span>교재2 11장 1절</span>코드 전에 나오는 용어 정리입니다. 교안 그대로의 정의를 표로 모았습니다.</p>
<div class="card key">
<h3>데이터의 특성과 인공지능 학습</h3>
<div class="tbl"><table>
<tr><th>용어</th><th>뜻</th></tr>
<tr><td><b>특성 (Feature)</b></td><td>수집된 데이터를 가장 잘 설명할 수 있게 뽑은 항목. 데이터를 적절히 표현했는지가 인공지능 분석의 <b>성패를 좌우</b>함</td></tr>
<tr><td><b>원시 데이터 (Raw data)</b></td><td>어떤 주제로 수집한 데이터 원본</td></tr>
<tr><td><b>학습 데이터 (Training data)</b></td><td>문제에 맞게 데이터 특성을 정의하고 추출하여 재구성한 데이터</td></tr>
<tr><td><b>데이터 가공</b></td><td>원시 데이터를 학습 데이터로 만드는 과정</td></tr>
<tr><td><b>학습 (Learning)</b></td><td>수학적 알고리즘(틀)에 특성(재료)을 충분히 입력하여 일정한 모양의 <b>모형(Model)</b>을 만드는 과정</td></tr>
</table></div>
<p>인공지능으로 분석하려면 ① 수집한 데이터 <b>양이 충분</b>해야 하고 ② 알고리즘에 입력할 데이터를 <b>적절한 방식으로 표현</b>해야 합니다.</p>
</div>
<div class="card key">
<h3>분류 문제와 예측 문제 (둘 다 지도학습)</h3>
<div class="tbl"><table>
<tr><th></th><th>분류 (Classification)</th><th>예측 (Prediction)</th></tr>
<tr><td>결과</td><td>정해진 클래스(범주) 중 하나</td><td>가격·확률 같은 <b>연속적인 값</b></td></tr>
<tr><td>예</td><td>강아지 / 고양이, 와인 경작자, 화이트 / 레드</td><td>고양이 나이(개월), 와인 등급 점수</td></tr>
<tr><td>알고리즘</td><td>K-NN, SVM, 의사결정 트리, 랜덤 포레스트, 나이브 베이즈, 심층신경망(DBM, DBN, RNN, CNN)</td><td>주로 <b>회귀</b>: 선형 회귀, 로지스틱 회귀, 리지(Ridge), 라쏘(Lasso), 다항(Polynomial) 회귀</td></tr>
</table></div>
<p>학습할 때 데이터에서 <b>어떤 특성을 선택하는지</b>가 매우 중요합니다.</p>
</div>
<div class="card">
<h3>대표적인 분류 알고리즘</h3>
<div class="tbl"><table>
<tr><th>알고리즘</th><th>원리 (교안 정의)</th><th>sklearn</th></tr>
<tr><td><b>K-NN</b></td><td>거리가 가까운 데이터 k개의 레이블을 참조하여 <b>많은 수</b>에 해당하는 클래스로 분류</td><td><code>KNeighborsClassifier()</code></td></tr>
<tr><td><b>SVM</b></td><td>두 클래스를 구분하는 가상의 결정경계면(<b>Hyperplane, 초평면</b>)을 계산하여 분류. 이진분류 성능이 좋다고 알려짐</td><td><code>svm.SVC(kernel=, C=, gamma=)</code></td></tr>
<tr><td><b>의사결정 트리</b></td><td>스무고개를 하듯이 데이터를 나무 형태로 분류해 내려감</td><td><code>DecisionTreeClassifier()</code></td></tr>
<tr><td><b>랜덤 포레스트</b></td><td>의사결정 트리를 다중으로 엮어 만든 숲. 학습 데이터를 최대한 중복되지 않게 나눠 트리마다 학습 → 트리 간 상관관계 최소화 → 분류 성능 극대화</td><td><code>RandomForestClassifier(n_estimators=)</code></td></tr>
<tr><td><b>나이브 베이즈</b></td><td>베이즈 확률 이론을 활용</td><td>(중간고사 10-3 <code>GaussianNB</code>)</td></tr>
</table></div>
</div>
<div class="card">
<h3>이 장의 결과 한눈에 (정확도)</h3>
<div class="tbl"><table>
<tr><th>실습</th><th>문제</th><th>모델</th><th>정확도</th></tr>
<tr><td>11-4</td><td rowspan="2">와인 경작자 (3클래스, 다중분류)</td><td>K-NN</td><td>0.722 (72.2%)</td></tr>
<tr><td>11-6</td><td>랜덤 포레스트 (트리 3, 특성 3개 제거)</td><td>0.963 (96.3%)</td></tr>
<tr><td>11-12</td><td rowspan="2">화이트 / 레드 (이진분류)</td><td>SVM</td><td>0.9846 (98.46%)</td></tr>
<tr><td>11-13</td><td>랜덤 포레스트 (트리 10)</td><td>0.9918 (99.2%)</td></tr>
<tr><td>11-19</td><td rowspan="3">와인 등급 3~9 (예측)</td><td>다중 선형 회귀 (OLS)</td><td>0.457 (약 46%)</td></tr>
<tr><td>11-20</td><td>랜덤 포레스트 (트리 100)</td><td>0.664 (교안 글: 약 65%)</td></tr>
<tr><td>11-28</td><td>인공신경망 (keras)</td><td>테스트 0.549 (약 55%)</td></tr>
<tr><td>LAB-3</td><td>심장질환 정도 0~3</td><td>랜덤 포레스트 (트리 100)</td><td>0.567</td></tr>
</table></div>
<p>흐름: 같은 데이터라도 <b>알고리즘</b>과 <b>특성 선택</b>에 따라 정확도가 달라지고, 연속값을 정수 등급으로 맞히는 예측은 분류보다 정확도가 낮습니다. 인공신경망이 항상 더 좋은 것은 아니어서 이 장에서는 랜덤 포레스트보다 낮았습니다.</p>
</div>
</section>
'''

# ───────────────────────── 문법 카드 (용례, 뜻) ─────────────────────────
SYN = {
 # 공통 · 파이썬
 '==': ["df[df['dataset']=='I']", "같은가 (조건으로 행 고르기)"],
 '//': ["grade // 10", "나눈 몫 (소수점 버림)"],
 '-1': ["i[-1]", "맨 마지막 값"],
 'zip': ["zip(actual, predicted)", "같은 위치끼리 짝짓기"],
 'enumerate': ["for i, _ in enumerate(error)", "(번호, 값) 쌍으로 꺼내기"],
 'range': ["range(11)", "0부터 n−1까지 정수"],
 'min': ["min(grade // 10 * 10, 90)", "가장 작은 값"],
 'open': ["open('파일', 'w')", "파일 열기 (모드: r 읽기 · w 쓰기 · a 이어 쓰기)"],
 'w': ["open('proverb.txt', 'w')", "쓰기 모드 (있던 내용을 지우고 새로 씀)"],
 'a': ["open('hello.txt', 'a')", "이어 쓰기 모드 (기존 내용 뒤에 덧붙임)"],
 'r': ["open(file, 'r')", "읽기 모드"],
 'write': ["file.write(contents)", "파일에 문자열 쓰기"],
 'close': ["file.close()", "파일 닫기"],
 'input': ["content=input()", "키보드로 한 줄 입력받기"],
 'break': ["if not content: break", "반복문 빠져나가기"],
 '\\t': ["fruits[i]+'\\t'", "탭 문자"],
 '\\n': ["fruits[i]+'\\n'", "줄바꿈 문자"],
 'split': ["row.split()", "공백 기준으로 잘라 리스트로"],
 'strip': ["i.strip('.')", "양 끝에서 지정한 글자들 지우기 (단어가 아니라 글자 단위)"],
 'append': ["f1.append(contents)", "리스트 끝에 값 추가"],
 'Counter': ["Counter(f1)", "값마다 개수를 세는 딕셔너리"],
 'collections': ["from collections import Counter", "Counter가 들어 있는 파이썬 기본 모듈"],
 'keys': ["histogram.keys()", "딕셔너리의 키들"],
 'values': ["histogram.values()", "딕셔너리의 값들"],
 'items': ["word_counts.items()", "(키, 값) 쌍들"],
 'sorted': ["sorted(목록, key=, reverse=True)", "정렬한 새 리스트 만들기"],
 'key=': ["key=lambda count:count[1]", "정렬 기준을 정하는 함수"],
 'lambda': ["lambda count:count[1]", "이름 없는 한 줄 함수 (입력: 결과)"],
 'reverse=': ["reverse=True", "True = 내림차순(큰 것부터)"],
 'glob': ["glob.glob('*.txt')", "패턴에 맞는 파일 이름 목록 (*.txt = 모든 txt)"],
 # numpy · pandas
 'numpy': ["import numpy as np", "배열과 수치 계산 라이브러리"],
 'np': ["import numpy as np", "넘파이 별칭"],
 'array': ["np.array(apt)", "리스트 → numpy 배열"],
 'arange': ["np.arange(1, 10, 0.1)", "시작~끝 전까지 간격만큼 배열 (소수 간격 가능)"],
 'sin': ["np.sin(xpoints)", "사인 함수 값"],
 'nan': ["np.nan", "빈 값(결측치) 표시"],
 'pandas': ["import pandas as pd", "표(DataFrame) 라이브러리"],
 'pd': ["import pandas as pd", "판다스 별칭"],
 'head': ["anscombe.head()", "앞 5줄 보기"],
 'mean': ["df['x'].mean()", "평균"],
 'DataFrame': ["pd.DataFrame(wc)", "표 만들기"],
 'columns': ["wcdf.columns=['word', 'freq']", "열 이름 목록 (속성. 대입하면 이름이 바뀜)"],
 'set_index': ["wcdf.set_index('word')", "그 열을 행 이름(인덱스)으로"],
 'to_dict': ["wcdf1['freq'].to_dict()", "열 → {인덱스: 값} 딕셔너리"],
 'astype': ["df.astype({'label':'int'}) / astype(float)", "자료형 바꾸기"],
 'read_csv': ["pd.read_csv(주소, sep=';')", "CSV 파일(또는 웹 주소) 읽어 표로"],
 'sep=': ["sep=';'", "열 구분 문자 (기본은 쉼표)"],
 'names=': ["names=col_Names", "열 이름 지정 (파일에 머리줄이 없을 때)"],
 'concat': ["pd.concat([df_white, df_red])", "표 여러 개를 위아래로 이어 붙이기"],
 'Series': ["pd.Series(wine.target, dtype='category')", "열 하나짜리 1차원 데이터"],
 'dtype=': ["dtype='category'", "자료형 지정 (category = 범주형)"],
 'cat': ["wine_class.cat.rename_categories(...)", "범주형 전용 기능 모음"],
 'rename_categories': ["cat.rename_categories(wine.target_names)", "범주 이름 바꾸기 (0,1,2 → class_0…)"],
 'drop': ["df.drop(labels=[...], axis=1)", "행/열 지우기"],
 'labels=': ["drop(labels=['열1','열2'], axis=1)", "지울 이름들"],
 'axis=': ["axis=1", "방향 (0 행 · 1 열)"],
 'replace': ["df.replace('?', np.nan, inplace=True)", "값 바꾸기"],
 'inplace=': ["inplace=True", "원본 표를 바로 바꿈"],
 'dropna': ["df_heart.dropna()", "빈 값(NaN)이 있는 행 지우기"],
 'corr': ["df.corr()", "열끼리 상관계수 표"],
 'str': ["columns.str.replace(' ', '_')", "문자열 전용 기능 (열 이름·값 전체에 적용)"],
 'str.replace': ["columns.str.replace(' ', '_')", "문자열 바꾸기 (공백 → 밑줄)"],
 # seaborn
 'seaborn': ["import seaborn as sns", "통계 시각화 라이브러리"],
 'sns': ["import seaborn as sns", "시본 별칭"],
 'load_dataset': ["sns.load_dataset('anscombe')", "시본 내장 예제 데이터 불러오기"],
 'set_theme': ["sns.set_theme(style='ticks')", "그래프 전체 스타일 설정"],
 'lmplot': ["sns.lmplot(data=, x=, y=, col=, hue=)", "산점도 + 회귀선"],
 'col=': ["col='dataset'", "이 열 값마다 그래프를 따로 (칸 나누기)"],
 'hue=': ["hue='dataset'", "이 열 값마다 색을 다르게"],
 'col_wrap=': ["col_wrap=2", "한 줄에 그래프 몇 개"],
 'ci=': ["ci=None", "신뢰구간 띠 (None = 안 그림)"],
 'pairplot': ["sns.pairplot(vars=[...], hue='label', data=df)", "특성 두 개씩 짝지은 산점도 묶음 + 대각선은 분포"],
 'vars=': ["vars=['alcohol', ...]", "그릴 특성(열) 목록"],
 'heatmap': ["sns.heatmap(df.corr(), annot=True)", "값을 색으로 나타낸 표 (히트맵)"],
 'annot=': ["annot=True", "칸마다 숫자 표시"],
 'annot_kws=': ["annot_kws={'size':6}", "칸 숫자 글자 설정 (크기 6)"],
 # matplotlib
 'matplotlib': ["from matplotlib import pyplot as plt", "대표 시각화 라이브러리 (패키지)"],
 'pyplot': ["from matplotlib import pyplot as plt", "차트 그리는 모듈 (별칭 plt)"],
 'matplotlib.pyplot': ["import matplotlib.pyplot as plt", "점으로 pyplot까지 들어가 가져오기"],
 'plt': ["import matplotlib.pyplot as plt", "pyplot 별칭"],
 'plot': ["plt.plot(x, y, color=, marker=, linestyle=)", "선형 차트 (선 그래프)"],
 'color=': ["color='green'", "색"],
 'marker=': ["marker='o'", "점 모양 (o 원 · ^ 삼각형 · s 사각형 · * 별)"],
 'linestyle=': ["linestyle='solid'", "선 종류 (solid - · dashed -- · dashdot -. · dotted :)"],
 'title': ["plt.title('GDP')", "차트 제목"],
 'xlabel': ["plt.xlabel('apt')", "x축 이름"],
 'ylabel': ["plt.ylabel('$')", "y축 이름"],
 'show': ["plt.show()", "그림 화면에 보이기"],
 'savefig': ["plt.savefig('viz_gdp.png')", "그림 파일로 저장 (show 전에 해야 함)"],
 'g-': ["plt.plot(x, y, 'g-')", "초록(g) 실선(-)"],
 'r-.': ["plt.plot(x, y, 'r-.')", "빨강(r) 점-선(-.)"],
 'b': ["plt.plot(x, y, 'b')", "파랑(b), 선 종류 생략 = 실선"],
 'label=': ["label='first'", "범례에 표시할 이름"],
 'legend': ["plt.legend(loc=9)", "범례 표시"],
 'loc=': ["loc=9", "범례 위치 번호 (0 자동 · 1 오른쪽 위 · 2 왼쪽 위 · 9 위 가운데 · 10 가운데)"],
 'scatter': ["plt.scatter(x, y)", "산포도 (점 그래프)"],
 'grid': ["plt.grid()", "격자(그리드) 표시"],
 'xlim': ["plt.xlim(10, 70)", "x축 표시 범위"],
 'ylim': ["plt.ylim(0, 300)", "y축 표시 범위"],
 'annotate': ["plt.annotate('글', xy=(2, 1), xytext=(4, 1.5), arrowprops={})", "점에 글자·화살표 달기 (데이터 강조)"],
 'xy=': ["xy=(2, 1)", "가리킬 점 좌표"],
 'xytext=': ["xytext=(4, 1.5)", "글자를 놓을 위치"],
 'arrowprops=': ["arrowprops={'color':'green'}", "화살표 설정 (딕셔너리)"],
 'textcoords=': ["textcoords='offset points'", "xytext를 점에서 몇 포인트 떨어진 값으로 해석"],
 'figure': ["plt.figure(figsize=(20,5))", "새 그림판 만들기"],
 'figsize=': ["figsize=(20,5)", "그림 크기 (가로, 세로) 인치"],
 'subplot': ["plt.subplot(2, 2, 1)", "하위 차트 (행 수, 열 수, 몇 번째)"],
 'bar': ["plt.bar(movies, score)", "세로 막대형 차트"],
 'barh': ["plt.barh(movies, score)", "가로 막대형 차트"],
 'xticks': ["plt.xticks(위치들, 이름들)", "x축 눈금 위치·이름"],
 'yticks': ["plt.yticks(위치들, 이름들)", "y축 눈금 위치·이름"],
 'width=': ["width=0.3", "막대 폭 (기본 0.8)"],
 'edgecolor=': ["edgecolor=(0, 0, 0)", "막대 테두리 색 (RGB 0,0,0 = 검정)"],
 'axis': ["plt.axis([-5, 105, 0, 5]) / plt.axis('off')", "[x최소, x최대, y최소, y최대] 범위 지정 · 'off'면 축 숨김"],
 'hist': ["plt.hist(df_heart.label, bins=4)", "히스토그램 (구간별 개수 막대)"],
 'bins=': ["bins=4", "히스토그램 구간 수"],
 'pie': ["plt.pie(rat, labels=, autopct=)", "원형 차트"],
 'labels=pie': ["labels=insect", "조각마다 붙일 이름"],
 'autopct=': ["autopct='%.2f%%'", "조각에 비율(%) 표시 형식"],
 'colors=': ["colors=colors", "조각 색 목록"],
 'explode=': ["explode=[0.07, ...]", "조각을 중심에서 떼어 내는 정도"],
 'shadow=': ["shadow=True", "그림자"],
 'imshow': ["plt.imshow(wordcloud)", "이미지(워드 클라우드)를 화면에 그리기"],
 'fm': ["import matplotlib.font_manager as fm", "글꼴 관리 모듈 별칭"],
 'font_manager': ["import matplotlib.font_manager as fm", "글꼴 관리 모듈"],
 'FontProperties': ["fm.FontProperties(fname=경로, size=9)", "글꼴 파일로 글꼴 설정 만들기"],
 # wordcloud · PIL
 'wordcloud': ["from wordcloud import WordCloud", "워드 클라우드 라이브러리 (소문자)"],
 'WordCloud': ["WordCloud(font_path=, width=, height=)", "워드 클라우드 만드는 클래스 (대문자)"],
 'font_path=': ["font_path='NanumGothic.ttf'", "글꼴 파일 (한글은 꼭 지정)"],
 'generate_from_frequencies': ["WordCloud(...).generate_from_frequencies(word_freq)", "{단어: 빈도} 딕셔너리로 그리기"],
 'background_color=': ["background_color='white'", "배경색"],
 'colormap=': ["colormap='autumn'", "글자 색 묶음(팔레트)"],
 'mask=': ["mask=mask_arr", "이 모양(이미지 배열) 안에만 단어를 채움"],
 'PIL': ["from PIL import Image", "이미지 처리 라이브러리 (Pillow)"],
 'Image': ["Image.open('heart.png')", "이미지 클래스"],
 'Image.open': ["Image.open('heart.png')", "이미지 파일 열기"],
 # folium · requests
 'folium': ["import folium", "지도 시각화 라이브러리"],
 'Map': ["folium.Map(location=[위도, 경도], zoom_start=16)", "지도 만들기 (처음 화면)"],
 'location=': ["location=[37.5662952, 126.9779451]", "[위도, 경도]"],
 'zoom_start=': ["zoom_start=16", "처음 확대 정도 (클수록 크게)"],
 'Marker': ["folium.Marker(location=[...], popup=popup)", "지도에 마커(핀)"],
 'add_to': ["Marker(...).add_to(foliumMap)", "만든 마커를 지도에 붙이기"],
 'Popup': ["folium.Popup('서울시청위치.', max_width=300)", "마커를 누르면 뜨는 말풍선"],
 'max_width=': ["max_width=300", "말풍선 최대 너비"],
 'popup=': ["popup=popup", "마커에 말풍선 연결"],
 'save': ["foliumMap.save('./foliumMap.html')", "지도를 HTML 파일로 저장"],
 'requests': ["import requests", "웹 서버에 요청을 보내는 라이브러리"],
 'post': ["requests.post(주소, data={...})", "POST 방식으로 데이터 보내고 응답 받기"],
 'data=post': ["data={'ins_lat': 37.563398, ...}", "요청과 함께 보낼 값 (딕셔너리)"],
 '1w': ["df_white['class'] = 1", "화이트와인 레이블 값"],
 '0r': ["df_red['class'] = 0", "레드와인 레이블 값"],
 'json': ["req.json()", "응답(JSON 글자)을 파이썬 딕셔너리로"],
 'json_normalize': ["json_normalize(starbucks, 'list')", "중첩된 JSON → 표 (지금은 pd.json_normalize)"],
 'list': ["json_normalize(starbucks, 'list')", "JSON 안에서 매장 목록이 들어 있는 키 이름"],
 # sklearn
 'sklearn': ["from sklearn.datasets import load_wine", "사이킷런 (머신러닝 패키지)"],
 'datasets': ["from sklearn.datasets import load_wine", "내장 예제 데이터 모듈 (복수형)"],
 'load_wine': ["wine = load_wine()", "와인 데이터 불러오기 (178개 · 특성 13 · 클래스 3)"],
 'DESCR': ["print(wine.DESCR)", "데이터 설명 글 (속성, 대문자)"],
 'data': ["wine.data", "특성 넘파이 배열"],
 'data=': ["pd.DataFrame(data=..., columns=...) / ols(..., data=train)", "표로 쓸 데이터 지정"],
 'target': ["wine.target", "레이블(정답) 넘파이 배열"],
 'feature_names': ["wine.feature_names", "특성 이름 13개"],
 'target_names': ["wine.target_names", "클래스 이름 (class_0, class_1, class_2)"],
 'model_selection': ["from sklearn.model_selection import train_test_split", "데이터 나누기·검증 모듈"],
 'train_test_split': ["train, test = train_test_split(df, test_size=0.3, random_state=0, stratify=df['label'])", "학습 / 테스트로 나누기"],
 'test_size=': ["test_size=0.3", "테스트 비율 30% (학습 : 테스트 = 7 : 3)"],
 'random_state=': ["random_state=0", "난수 고정 (실행할 때마다 같게 나눔)"],
 'stratify=': ["stratify=df_wine['label']", "레이블 비율을 학습·테스트에 똑같이 맞춰 나눔"],
 ':13': ["train[train.columns[:13]]", "0~12번 열 = 특성 13개 (13 미포함)"],
 '13:': ["train[train.columns[13:]]", "13번 열부터 끝 = 레이블"],
 ':10': ["train.columns[:10]", "특성 10개 (3개 지운 뒤)"],
 '10:': ["train.columns[10:]", "10번 열부터 = 레이블"],
 ':12': ["train.columns[:12]", "특성 12개"],
 '12:': ["train.columns[12:]", "12번 열(class) = 레이블"],
 ':11': ["train.columns[:11]", "특성 11개"],
 '11:': ["train.columns[11:]", "11번 열(quality) = 레이블"],
 'neighbors': ["from sklearn.neighbors import KNeighborsClassifier", "K-NN 모듈 (복수형)"],
 'KNeighborsClassifier': ["model = KNeighborsClassifier()", "K-NN 분류 (기본 k=5)"],
 'metrics': ["from sklearn import metrics", "평가 모듈 (복수형)"],
 'fit': ["model.fit(train_X, train_Y)", "학습"],
 'predict': ["model.predict(test_X)", "예측"],
 'accuracy_score': ["metrics.accuracy_score(pred, test_Y)", "정확도 (맞힌 비율)"],
 'ensemble': ["from sklearn.ensemble import RandomForestClassifier", "여러 모델을 묶는 모듈"],
 'RandomForestClassifier': ["RandomForestClassifier(n_estimators=100)", "랜덤 포레스트 (트리 여러 개의 다수결)"],
 'n_estimators=': ["n_estimators=3", "트리 개수 (하이퍼파라미터)"],
 'svm': ["from sklearn import svm", "서포트 벡터 머신 모듈"],
 'SVC': ["svm.SVC(kernel='linear', C=0.1, gamma=0.1)", "SVM 분류 모델"],
 'kernel=': ["kernel='linear'", "경계면 모양 (linear = 직선·평면)"],
 'C=': ["C=0.1", "오류 허용 정도 (작을수록 규제 강함)"],
 'gamma=': ["gamma=0.1", "한 데이터의 영향 범위 (rbf 등 비선형 커널에서 의미)"],
 'classification_report': ["print(classification_report(pred, test_Y))", "클래스별 정밀도·재현율·F1 표"],
 'f1_score': ["from sklearn.metrics import f1_score", "F1 점수 (정밀도·재현율 조화평균)"],
 'preprocessing': ["from sklearn.preprocessing import LabelEncoder", "전처리 모듈"],
 'LabelEncoder': ["encoder = LabelEncoder()", "레이블을 0부터 번호로 (3~9 → 0~6)"],
 'transform': ["encoder.transform(train_Y)", "fit한 기준대로 변환"],
 # plotly · statsmodels
 'plotly.express': ["import plotly.express as px", "인터랙티브 차트 라이브러리"],
 'px': ["import plotly.express as px", "플롯리 익스프레스 별칭"],
 'histogram': ["px.histogram(df.quality)", "플롯리 히스토그램 (값별 개수)"],
 'statsmodels': ["from statsmodels.formula.api import ols", "통계 모델 라이브러리"],
 'formula': ["from statsmodels.formula.api import ols", "공식(문자열)으로 모델 쓰는 api"],
 'ols': ["ols('y ~ x1 + x2', data=train).fit()", "최소자승법 회귀 (공식 문자열 방식)"],
 '~': ["'quality ~ fixed_acidity + ...'", "왼쪽 = 종속변수(y), 오른쪽 = 독립변수들(+로 나열)"],
 'int': ["reg_predict.astype('int')", "정수 (소수점 버림 6.7 → 6)"],
 # keras
 'keras': ["from keras.models import Sequential", "딥러닝(인공신경망) 라이브러리"],
 'models': ["from keras.models import Sequential", "모형 틀 모듈"],
 'layers': ["from keras.layers import Dense", "층 모듈"],
 'Sequential': ["model = Sequential()", "층을 순서대로 쌓는 신경망 틀"],
 'Dense': ["Dense(64, input_dim=11, activation='relu')", "모든 뉴런이 연결된 층 (뉴런 수가 첫 인자)"],
 'add': ["model.add(Dense(...))", "층 연결 (층 종류와 상관없이 add)"],
 'input_dim=': ["input_dim=11", "입력 특성 수 (첫 층에만)"],
 'activation=': ["activation='relu'", "활성화 함수"],
 'relu': ["activation='relu'", "ReLU: 0보다 작으면 0, 크면 그대로"],
 'softmax': ["activation='softmax'", "출력을 클래스별 확률(합 1)로 → 가장 큰 것 선택"],
 '7': ["Dense(7, activation='softmax')", "출력 뉴런 = 클래스 수 (등급 3~9 → 7개)"],
 '64': ["Dense(64, input_dim=11)", "첫 층 뉴런 수"],
 '11': ["input_dim=11", "와인 특성 11개"],
 'summary': ["model.summary()", "층 구조·파라미터 수 출력"],
 'compile': ["model.compile(loss=, optimizer=, metrics=)", "설계한 모형을 실체화 (학습 준비)"],
 'loss=': ["loss='categorical_crossentropy'", "얼마나 틀렸는지 재는 지표"],
 'categorical_crossentropy': ["loss='categorical_crossentropy'", "다중분류 + 원핫 레이블용 손실"],
 'optimizer=': ["optimizer='adam'", "모형 최적화(가중치 갱신) 방식"],
 'adam': ["optimizer='adam'", "가장 널리 쓰는 최적화 방식"],
 'metrics=': ["metrics=['accuracy']", "성능 측정 지표"],
 'np_utils': ["from keras.utils import np_utils", "케라스 넘파이 도구 (지금은 keras.utils.to_categorical)"],
 'to_categorical': ["np_utils.to_categorical(onehot_train_Y)", "번호 → 원핫(1과 0) 배열"],
 'epochs=': ["epochs=500", "전체 데이터를 몇 번 반복 학습"],
 'batch_size=': ["batch_size=10", "한 번에 묶어 학습할 데이터 수"],
 'evaluate': ["model.evaluate(test_X, test_f_Y)", "테스트 데이터로 [손실, 정확도] 평가"],
}

# ───────────────────────── 0. import 문 총정리 (문제용) ─────────────────────────
IMPORTS = [
 ("시각화 기본", "import ⟦seaborn⟧ as ⟦sns⟧\nfrom ⟦matplotlib⟧ import ⟦pyplot⟧ as plt\nimport ⟦matplotlib.pyplot⟧ as ⟦plt⟧\nimport ⟦numpy⟧ as ⟦np⟧\nimport ⟦pandas⟧ as ⟦pd⟧"),
 ("워드 클라우드 · 지도", "from ⟦collections⟧ import ⟦Counter⟧\nimport ⟦glob⟧\nimport matplotlib.⟦font_manager⟧ as ⟦fm⟧\nfrom ⟦wordcloud⟧ import ⟦WordCloud⟧\nfrom ⟦PIL⟧ import ⟦Image⟧\nimport ⟦folium⟧\nimport ⟦requests⟧\nfrom pandas.io.json import ⟦json_normalize⟧"),
 ("사이킷런 (분류)", "from sklearn.⟦datasets⟧ import ⟦load_wine⟧\nfrom sklearn.⟦model_selection⟧ import ⟦train_test_split⟧\nfrom sklearn.⟦neighbors⟧ import ⟦KNeighborsClassifier⟧\nfrom sklearn import ⟦metrics⟧\nfrom sklearn.⟦ensemble⟧ import ⟦RandomForestClassifier⟧\nfrom sklearn import ⟦svm⟧\nfrom sklearn.metrics import ⟦classification_report⟧\nfrom sklearn.metrics import ⟦f1_score⟧"),
 ("예측 · 인공신경망", "import ⟦plotly.express⟧ as ⟦px⟧\nfrom ⟦statsmodels⟧.⟦formula⟧.api import ⟦ols⟧, glm\nfrom ⟦keras⟧.⟦models⟧ import ⟦Sequential⟧\nfrom keras.⟦layers⟧ import ⟦Dense⟧\nfrom sklearn.⟦preprocessing⟧ import ⟦LabelEncoder⟧\nfrom keras.utils import ⟦np_utils⟧"),
]

# ───────────────────────── 챕터 ─────────────────────────
# steps: [(소제목, [(코드, 읽기, 설명), ...]), ...]
CHAPTERS = []

CHAPTERS.append(dict(
 id='c1', short='Ch12-1', qtitle='데이터 시각화 소개',
 title='Ch12-1 · 데이터 시각화 소개 · 앤스컴 콰르텟',
 tag='seaborn', nb='Section 01_데이터 시각화 소개 .ipynb',
 scope='평균 같은 <b>숫자(통계)는 똑같은데</b> 그림으로 그리면 전혀 다른 네 데이터(앤스컴 콰르텟)로 <b>시각화가 왜 필요한지</b> 확인합니다.',
 libs=[('<code>import seaborn as sns</code>', '예제 데이터 불러오기 · 회귀선 산점도', '<code>sns.load_dataset</code> <code>sns.set_theme</code> <code>sns.lmplot</code>')],
 steps=[
  ('데이터 불러오기', [
   (r"import ⟦seaborn⟧ as ⟦sns⟧" + "\nanscombe=sns.⟦load_dataset⟧('anscombe')\nanscombe.⟦head⟧()",
    "seaborn을 sns로 불러오고, 내장 예제 데이터 anscombe를 읽어 앞 5줄을 보여 줘라.",
    "열은 <code>dataset</code>(I · II · III · IV) · <code>x</code> · <code>y</code> 세 개. 시본에 들어 있는 예제라 파일 없이 <b>이름으로</b> 불러옵니다."),
  ]),
  ('통계값 비교', [
   ("print(anscombe[anscombe['dataset']⟦==⟧'I']['x'].⟦mean⟧())\nprint(anscombe[anscombe['dataset']=='II']['x'].mean())\nprint(anscombe[anscombe['dataset']=='III']['x'].mean())\nprint(anscombe[anscombe['dataset']=='IV']['x'].mean())",
    "dataset이 I인 행만 골라 x 열의 평균을 출력해라 (II, III, IV도 똑같이).",
    "<code>표[조건]</code>으로 행 고르기 → <code>['x']</code> 열 → <code>.mean()</code>. 네 묶음 모두 <b>9.0</b>. 숫자만 보면 네 데이터가 같아 보입니다."),
  ]),
  ('그래프로 그려 보기', [
   ("import seaborn as sns\nsns.⟦set_theme⟧(style='ticks')\ndf_anscombe=sns.load_dataset('anscombe')\n\nsns.⟦lmplot⟧(\n    data=df_anscombe, x='x', y='y', ⟦col=⟧'dataset', ⟦hue=⟧'dataset',\n    ⟦col_wrap=⟧2, palette='muted', ⟦ci=⟧None,\n    height=4, scatter_kws={'s': 50, 'alpha': 1})",
    "스타일을 ticks로 정하고, x와 y의 산점도 + 회귀선을 dataset마다 따로(한 줄에 2개씩), 색도 dataset마다 다르게 그려라.",
    "<code>col=</code> 칸 나누기 · <code>hue=</code> 색 나누기 · <code>col_wrap=2</code> 2개씩 줄바꿈 → 2×2 그림 4개. <code>ci=None</code> 신뢰구간 띠 없음, <code>scatter_kws</code> 점 크기 50·불투명. 그려 보면 I은 직선, II는 곡선, III은 이상치 하나, IV는 x가 거의 한 값 → <b>모양이 전부 다름</b>."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>항목</th><th>내용 (교안)</th></tr>
<tr><td><b>데이터 시각화</b></td><td>데이터 분석 결과를 <b>시각적으로 표현하여 이해하기 쉽게</b> 만드는 것</td></tr>
<tr><td>분석 <b>전</b>에 쓰는 이유</td><td>전반적인 <b>데이터 분포 파악</b> → 전처리를 어떻게 할지 아이디어 획득 · 정확한 데이터 해석</td></tr>
<tr><td>앤스컴 콰르텟</td><td>평균·분산·상관계수 등 통계가 거의 같은 4개 데이터. 그림으로 그려야 차이가 보임 → 통계값만 믿으면 안 됨</td></tr>
</table></div>
<p>Ch12 구성: 01 데이터 시각화 소개 · 02 차트 시각화(맷플롯립) · 03 워드 클라우드 · 04 지도 데이터 시각화(폴리엄).</p>
''',
 sum=[
  ('<code>sns.load_dataset()</code>', "<code>sns.load_dataset('anscombe')</code>", '시본 내장 예제 데이터'),
  ('<code>표[조건][열].mean()</code>', "<code>df[df['dataset']=='I']['x'].mean()</code>", '조건 행 → 열 → 평균'),
  ('<code>sns.lmplot()</code>', "<code>lmplot(data=, x=, y=, col=, hue=, col_wrap=2, ci=None)</code>", '산점도 + 회귀선, col 칸 · hue 색'),
 ]))

CHAPTERS.append(dict(
 id='c2', short='Ch12-2①', qtitle='맷플롯립 · 선형 차트',
 title='Ch12-2 ① · 맷플롯립 · 선형 차트와 옵션',
 tag='matplotlib · numpy', nb='Section 02_차트 시각화 - 맷플롯립.ipynb (1. 선형 차트)',
 scope='맷플롯립의 기본 선형 차트부터 옵션(색·마커·선 종류), 계열 여러 개, 그리드, 구간 확대·축소, 데이터 강조(화살표), 하위 차트·크기 설정까지.',
 libs=[('<code>from matplotlib import pyplot as plt</code><br><code>import matplotlib.pyplot as plt</code>', '차트 그리기 (두 줄은 같은 뜻)', '<code>plot</code> <code>title</code> <code>xlabel</code> <code>legend</code> <code>grid</code> <code>xlim</code> <code>annotate</code> <code>subplot</code> <code>figure</code>'),
       ('<code>import numpy as np</code>', '배열 · 소수 간격 수열 · sin', '<code>np.array</code> <code>np.arange</code> <code>np.sin</code>')],
 steps=[
  ('기본 선형 차트', [
   ("from ⟦matplotlib⟧ import ⟦pyplot⟧ as plt\nyears=[1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020]\ngdp=[300, 543, 1075, 2862, 5979, 10289, 14958, 18320]",
    "matplotlib에서 pyplot을 plt로 가져오고, 연도와 GDP 리스트를 만들어라.",
    "x축 = 연도, y축 = GDP. 선형 차트는 <b>시간 흐름에 따른 변화</b>(분기별 매출, 연도별 GDP)에 적당."),
   ("plt.⟦plot⟧(years, gdp, ⟦color=⟧'green', ⟦marker=⟧'o', ⟦linestyle=⟧'solid')\nplt.⟦title⟧('GDP')\nplt.⟦ylabel⟧('$')\nplt.⟦show⟧()\nplt.⟦savefig⟧('viz_gdp.png')",
    "연도-GDP 선을 초록색, 원 마커, 실선으로 그리고 제목 GDP, y축 이름 $를 붙여 보여 준 뒤 파일로 저장해라.",
    "<code>plot(x, y, 옵션)</code>. 출력에 두 번째 그림이 <code>0 Axes</code>(빈 그림)로 나옴 → <b>show() 뒤에 savefig하면 빈 그림이 저장</b>됩니다. 저장하려면 show 전에."),
  ]),
  ('계열별 선형 차트', [
   ("dataset=[[25, 100], [52, 256], [38, 152], [32, 140], [25, 150], [45, 183], [40, 175], [55, 203],\n[28, 152], [42, 198]]\nactual=[j[1] for j in dataset]\npredicted=[115, 242, 176, 148, 115, 209, 185, 256, 129, 195]\nerror=[(x - y) for x, y in ⟦zip⟧(actual, predicted)]\nxs=[i for i, _ in ⟦enumerate⟧(error)]",
    "[평수, 전력량] 10쌍에서 전력량만 actual로 모으고, 예측값 리스트와 짝지어 (실제 − 예측) 오차를 구한 뒤, 오차 개수만큼 0부터 번호를 만들어라.",
    "중간고사 회귀 예제와 같은 데이터. <code>xs</code> = <code>[0, 1, …, 9]</code>가 x축(데이터 번호)."),
   ("plt.plot(xs, actual, '⟦g-⟧', ⟦label=⟧'x') # 녹색 실선\nplt.plot(xs, predicted, '⟦r-.⟧', label='y') # 빨간색 점선\nplt.plot(xs, error, '⟦b⟧', label='error') # 파란색 점선\nplt.⟦legend⟧(⟦loc=⟧9) # 범례 표시: loc 숫자로 위치 설정\nplt.⟦xlabel⟧('mode')\nplt.title('actual vs predicted')\nplt.show()",
    "실제는 초록 실선, 예측은 빨간 점-선, 오차는 파란 선으로 그리고, 범례를 위 가운데에 표시해라.",
    "<b>plot을 여러 번</b> 부르면 한 그림에 선이 여러 개(계열). 세 번째 인자 <code>'g-'</code>는 <b>색 글자 + 선 모양</b>을 줄인 형식. <code>label=</code>로 이름을 붙여야 <code>legend()</code>에 나옴. <code>loc=9</code> = upper center."),
  ]),
  ('그리드 표시', [
   ("import matplotlib.pyplot as plt\nimport numpy as np\ndataset=[[25, 100], [52, 256], [38, 152], [32, 140], [25, 150], [45, 183], [40, 175], [55, 203],\n[28, 152], [42, 198]]\napt=[i[0] for i in dataset]\nkw=[i[⟦-1⟧] for i in dataset]\nxpoints=np.⟦array⟧(apt)\nypoints=np.array(kw)",
    "평수만 apt, 맨 마지막 값(전력량)만 kw로 모아 각각 numpy 배열로 바꿔라.",
    "<code>i[-1]</code> = 마지막 값 (여기서는 <code>i[1]</code>과 같음)."),
   ("plt.xlabel('apt')\nplt.ylabel('kw')\nplt.title('apt vs kw')\nplt.⟦scatter⟧(xpoints, ypoints)\nplt.⟦grid⟧()\nplt.show()",
    "평수-전력량 산포도를 그리고 격자를 표시해라.",
    "그리드 = x축과 y축 눈금을 선으로 연결한 <b>격자</b>."),
  ]),
  ('구간 확대 및 축소', [
   ("plt.scatter(xpoints, ypoints)\nplt.⟦xlim⟧(10, 70) # x축은 10부터 70까지 표시\nplt.⟦ylim⟧(0, 300) # y축은 0부터 300까지 표시\nplt.grid()\nplt.show()",
    "(앞과 같은 데이터로) x축은 10~70, y축은 0~300만 보이게 해라.",
    "<code>xlim(최소, 최대)</code> · <code>ylim(최소, 최대)</code> = 축 눈금의 최솟값·최댓값. 범위를 좁히면 확대, 넓히면 축소."),
  ]),
  ('데이터 강조', [
   ("xpoints=np.⟦arange⟧(1, 10, 0.1)\nypoints1=xpoints*0.2\nypoints2=np.⟦sin⟧(xpoints)\nplt.plot(xpoints, ypoints1, label='first')\nplt.plot(xpoints, ypoints2, label='second')\nplt.⟦annotate⟧('annotate', ⟦xy=⟧(2, 1), ⟦xytext=⟧(4, 1.5), ⟦arrowprops=⟧{'color':'green'})\nplt.show()",
    "1부터 10 전까지 0.1 간격 배열을 만들어 직선(×0.2)과 사인 곡선을 그리고, (2, 1)을 가리키는 초록 화살표와 'annotate' 글자를 (4, 1.5)에 달아라.",
    "<code>annotate(글자, xy=가리킬 점, xytext=글자 위치, arrowprops=화살표 설정)</code> = 특정 데이터에 <b>화살표와 문자를 함께</b> 표시해 강조."),
  ]),
  ('하위 차트 · 차트 크기', [
   ("x=np.arange(1, 10)\ny1=x*5\ny2=x*1\ny3=x*0.3\ny4=x*0.2\nplt.⟦figure⟧(⟦figsize=⟧(20,5))\n# 왼쪽 위에 표시\nplt.⟦subplot⟧(2, 2, 1)\nplt.plot(x, y1)\n# 오른쪽 위에 표시\nplt.subplot(2, 2, 2)\nplt.plot(x, y2)\n# 왼쪽 아래 표시\nplt.subplot(2, 2, 3)\nplt.plot(x, y3)\n# 오른쪽 아래 표시\nplt.subplot(2, 2, 4)\nplt.plot(x, y4)\nplt.show()",
    "가로 20, 세로 5 크기 그림판을 만들고, 2행 2열로 나눠 1~4번 칸에 기울기가 다른 직선을 하나씩 그려라.",
    "<code>subplot(행 수, 열 수, 번호)</code>: 번호는 <b>왼쪽 위부터 오른쪽으로</b> 1, 2, 3, 4. 노트북에는 figure 없는 버전(기본 크기 640×480)과 있는 버전(2000×500)이 둘 다 있음."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>옵션</th><th>값 (자주 쓰는 것)</th></tr>
<tr><td>색 <code>color=</code></td><td><code>'green'</code>처럼 이름, 또는 한 글자 <code>b</code> 파랑 · <code>g</code> 초록 · <code>r</code> 빨강 · <code>c</code> 청록 · <code>m</code> 자홍 · <code>y</code> 노랑 · <code>k</code> 검정 · <code>w</code> 흰색</td></tr>
<tr><td>선 종류 <code>linestyle=</code></td><td><code>'-'</code> solid 실선 · <code>'--'</code> dashed 파선 · <code>'-.'</code> dashdot 점-선 · <code>':'</code> dotted 점선</td></tr>
<tr><td>마커 <code>marker=</code></td><td><code>'o'</code> 원 · <code>'.'</code> 점 · <code>'^'</code> 삼각형 · <code>'s'</code> 사각형 · <code>'*'</code> 별 · <code>'+'</code> · <code>'x'</code></td></tr>
<tr><td>줄인 형식</td><td><code>plot(x, y, 'g-')</code> = 색 + 선 모양 (+ 마커) 글자를 한 문자열로: <code>'ro--'</code> = 빨강 · 원 · 파선</td></tr>
<tr><td>범례 위치 <code>loc=</code></td><td>0 best · 1 upper right · 2 upper left · 3 lower left · 4 lower right · 5 right · 6 center left · 7 center right · 8 lower center · <b>9 upper center</b> · 10 center</td></tr>
</table></div>
<div class="tbl"><table>
<tr><th>기능</th><th>함수</th><th>교안 설명</th></tr>
<tr><td>계열별 선형 차트</td><td>plot 여러 번 + <code>legend</code></td><td>계열이 여러 개인 선형 차트</td></tr>
<tr><td>그리드</td><td><code>grid()</code></td><td>x축과 y축의 눈금을 선으로 연결하여 격자로 표시</td></tr>
<tr><td>구간 확대·축소</td><td><code>xlim</code> · <code>ylim</code></td><td>x축과 y축 눈금의 최댓값, 최솟값</td></tr>
<tr><td>데이터 강조</td><td><code>annotate</code></td><td>특정 데이터에 화살표와 문자를 함께 표시해 강조</td></tr>
<tr><td>하위 차트</td><td><code>subplot(행, 열, 번호)</code></td><td>여러 개의 작은 차트를 한꺼번에 표시</td></tr>
<tr><td>차트 크기</td><td><code>figure(figsize=(가로, 세로))</code></td><td>차트 크기 설정 (인치 단위, 100배 = 픽셀)</td></tr>
</table></div>
''',
 sum=[
  ('<code>plt.plot()</code>', "<code>plt.plot(x, y, color='green', marker='o', linestyle='solid')</code>", '선형 차트'),
  ("<code>'g-'</code> 형식", "<code>plt.plot(xs, actual, 'g-', label='x')</code>", '색 글자 + 선 모양'),
  ('<code>title / xlabel / ylabel</code>', "<code>plt.title('GDP')</code>", '제목 · 축 이름'),
  ('<code>legend(loc=)</code>', '<code>plt.legend(loc=9)</code>', 'label= 붙인 선의 범례'),
  ('<code>scatter</code> · <code>grid</code>', '<code>plt.scatter(x, y)</code> <code>plt.grid()</code>', '산포도 · 격자'),
  ('<code>xlim</code> · <code>ylim</code>', '<code>plt.xlim(10, 70)</code>', '축 범위'),
  ('<code>annotate</code>', "<code>annotate('글', xy=(2,1), xytext=(4,1.5), arrowprops={'color':'green'})</code>", '화살표 + 글자'),
  ('<code>subplot</code> · <code>figure</code>', '<code>plt.figure(figsize=(20,5))</code> <code>plt.subplot(2, 2, 1)</code>', '칸 나누기 · 크기'),
  ('<code>np.arange</code> · <code>np.sin</code>', '<code>np.arange(1, 10, 0.1)</code>', '소수 간격 배열 · 사인'),
  ('<code>show</code> · <code>savefig</code>', "<code>plt.savefig('a.png')</code> → <code>plt.show()</code>", '저장은 show 전에'),
 ]))

CHAPTERS.append(dict(
 id='c3', short='Ch12-2②', qtitle='막대 · 히스토그램 · 산포도 · 원형',
 title='Ch12-2 ② · 막대형 차트 · 히스토그램 · 산포도 · 원형 차트',
 tag='matplotlib · Counter', nb='Section 02_차트 시각화 - 맷플롯립.ipynb (2. 막대형 차트 ~)',
 scope='차트 종류별 <b>쓰는 상황</b>과 함수. 히스토그램은 <code>Counter</code>로 10점 구간별 학생 수를 직접 세어 막대로 그립니다.',
 libs=[('<code>from matplotlib import pyplot as plt</code>', '차트', '<code>bar</code> <code>barh</code> <code>xticks</code> <code>axis</code> <code>scatter</code> <code>annotate</code> <code>pie</code>'),
       ('<code>from collections import Counter</code>', '구간별 개수 세기', '<code>Counter(...)</code> <code>.keys()</code> <code>.values()</code>')],
 steps=[
  ('막대형 차트', [
   ("from matplotlib import pyplot as plt\nmovies=['cinema', 'avengers', 'squid game', '007', 'iron man']\nscore=[5, 10, 3, 8, 9]\nplt.⟦bar⟧(movies, score)\nplt.ylabel('score')\nplt.title('Movies')\nplt.⟦xticks⟧([i+0.1 for i, _ in enumerate(movies)], movies) # 0.1에서 막대형 차트 그리기 시작\nplt.show()",
    "영화 이름별 점수를 세로 막대로 그리고, x축 눈금을 0.1, 1.1, 2.1 … 위치에 영화 이름으로 달아라.",
    "막대형 차트 = <b>항목 간의 크기를 비교</b>할 때 유용. <code>xticks(위치 리스트, 이름 리스트)</code>."),
  ]),
  ('가로 막대 · 색과 폭', [
   ("plt.⟦barh⟧(movies,score)\nplt.ylabel('Movies')\nplt.title('score')\nplt.⟦yticks⟧([i + 0.1 for i, _ in enumerate(movies)], movies) # 0.1부터 y축 그리기 시작\nplt.show()",
    "같은 데이터를 가로 막대로 그리고 y축 눈금에 영화 이름을 달아라.",
    "<code>barh</code>의 h = horizontal(가로). 가로 막대라서 이름이 <b>y축</b>으로 가므로 <code>yticks</code>."),
   ("plt.bar(movies, score, color='red', ⟦width=⟧0.3)\nplt.ylabel('score')\nplt.title('Movies')\nplt.xticks([i + 0.1 for i, _ in enumerate(movies)], movies)\nplt.show()",
    "막대를 빨간색, 폭 0.3으로 그려라.",
    "막대 기본 폭은 0.8."),
  ]),
  ('히스토그램 (Counter로 직접)', [
   ("from ⟦collections⟧ import ⟦Counter⟧\ngrades=[83, 95, 91, 87, 70, 0, 85, 82, 100, 67, 73, 77, 0]\nhistogram=Counter(⟦min⟧(grade ⟦//⟧ 10 * 10, 90) for grade in grades)",
    "점수마다 10점 단위 구간(최대 90)을 구해 구간별로 몇 명인지 세어라.",
    "83 → 80, 100 → min(100, 90) = 90. 결과 <code>{80: 4, 90: 3, 70: 3, 0: 2, 60: 1}</code> (13명)."),
   ("plt.bar([x+5 for x in histogram.⟦keys⟧()], # 오른쪽으로 5만큼 이동해서 그리기 시작\nhistogram.⟦values⟧(),\n10,\n⟦edgecolor=⟧(0, 0, 0))\nplt.⟦axis⟧([-5, 105, 0, 5]) # x축 범위와 y축 범위 지정\nplt.xticks([10 * i for i in range(11)]) # x축 라벨 표시\nplt.xlabel('Decile')\nplt.ylabel('# of Students')\nplt.title('Distribution of Exam 1 Grades')\nplt.savefig('viz_grades.png') # 그림 파일 저장",
    "구간 시작값+5 위치에 학생 수만큼, 폭 10, 검은 테두리 막대를 그리고, x축 −5~105 · y축 0~5로 범위를 정한 뒤 0, 10, …, 100 눈금을 달고 파일로 저장해라.",
    "bar 인자 순서 = (x 위치, 높이, <b>폭</b>). +5는 막대 가운데를 구간 가운데(80~90 → 85)로 옮기는 것. <code>axis([x최소, x최대, y최소, y최대])</code>. 히스토그램 = <b>도수분포표</b>를 막대로."),
  ]),
  ('산포도', [
   ("from matplotlib import pyplot as plt\nheight=[175, 170, 162, 171, 186, 175, 166, 169, 189, 178] # x 독립변수\nweight=[70, 65, 61, 63, 78, 64, 60, 64, 88, 76] # y 종속변수\nlabels=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'I', 'j']\nplt.scatter(height, weight)\nfor i, j, k in zip(labels, height, weight):\n  plt.annotate(i,\n               xy=(j, k), # 레이블 표시\n               xytext=(5, -5), # 텍스트 위치\n  ⟦textcoords=⟧'offset points')\nplt.title('height vs. weight')\nplt.xlabel('height')\nplt.ylabel('weight')\nplt.show()",
    "키-몸무게 산포도를 그리고, 점마다 그 사람 이름(a~j)을 점에서 오른쪽 5, 아래 5포인트 떨어진 곳에 적어라.",
    "산포도 = 엑셀의 <b>분산형 차트</b>, 두 변수(x 독립 · y 종속)의 관계. <code>textcoords='offset points'</code>라서 <code>xytext=(5, -5)</code>는 좌표가 아니라 <b>점에서 떨어진 거리</b>."),
  ]),
  ('원형 차트', [
   ("import matplotlib.pyplot as plt\nrat=[55, 15, 14, 16]\ninsect=['butterflies', 'dragonflies', 'spiders', 'bees']\nplt.⟦pie⟧(rat, ⟦labels=|labels=pie⟧insect, ⟦autopct=⟧'%.2f%%')\nplt.show()",
    "비율 55·15·14·16을 원형 차트로 그리고 조각마다 곤충 이름과 소수 둘째 자리 % 값을 표시해라.",
    "원형 차트 = <b>전체에서 일부가 차지하는 비율</b>. <code>'%.2f%%'</code> → 55.00%."),
   ("colors=['lightpink', 'silver', 'lightblue', 'lightgray']\nexplode=[0.07, 0.07, 0.07, 0.07]\nplt.pie(rat, labels=insect, autopct='%.2f%%', ⟦colors=⟧colors, ⟦explode=⟧explode, ⟦shadow=⟧True)\nplt.show()",
    "조각 색을 지정하고, 모든 조각을 0.07만큼 떼어 내고, 그림자를 넣어라.",
    "<code>explode</code>는 조각 수만큼의 리스트 (하나만 떼려면 <code>[0.1, 0, 0, 0]</code>)."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>차트</th><th>함수</th><th>언제 쓰나 (교안)</th></tr>
<tr><td>선형 차트</td><td><code>plt.plot</code></td><td>시간 흐름에 따른 데이터 변화 (분기별 매출, 연도별 GDP)</td></tr>
<tr><td>막대형 차트</td><td><code>plt.bar</code> · <code>plt.barh</code></td><td>항목 간의 크기를 비교</td></tr>
<tr><td>히스토그램</td><td><code>plt.bar</code>(직접 센 값) · <code>plt.hist</code></td><td>도수분포표 (구간별 개수)</td></tr>
<tr><td>산포도</td><td><code>plt.scatter</code></td><td>엑셀의 분산형 차트 · 두 변수의 관계</td></tr>
<tr><td>원형 차트</td><td><code>plt.pie</code></td><td>전체에서 일부가 차지하는 비율 · 각 항목이 얼마의 비율인지</td></tr>
</table></div>
<p><b>히스토그램 구간 계산</b>: <code>grade // 10 * 10</code></p>
<div class="tbl"><table>
<tr><th>구간</th><th>0</th><th>60</th><th>70</th><th>80</th><th>90</th></tr>
<tr><td>점수</td><td>0, 0</td><td>67</td><td>70, 73, 77</td><td>83, 87, 85, 82</td><td>95, 91, 100</td></tr>
<tr><td>학생 수</td><td>2</td><td>1</td><td>3</td><td>4</td><td>3</td></tr>
</table></div>
<p>막대는 x = 5, 65, 75, 85, 95 위치(+5)에 폭 10으로 그려져 구간을 꽉 채웁니다. y축 최대가 5라 가장 높은 막대(4)가 잘리지 않음.</p>
''',
 sum=[
  ('<code>bar</code> / <code>barh</code>', '<code>plt.bar(x, 높이, 폭, color=, width=, edgecolor=)</code>', '세로 / 가로 막대'),
  ('<code>xticks</code> / <code>yticks</code>', '<code>plt.xticks([i+0.1 for i, _ in enumerate(m)], m)</code>', '눈금 위치, 이름'),
  ('<code>Counter</code>', '<code>Counter(min(g // 10 * 10, 90) for g in grades)</code>', '구간별 개수'),
  ('<code>.keys()</code> / <code>.values()</code>', '<code>histogram.keys()</code>', '구간 / 개수'),
  ('<code>axis([])</code>', '<code>plt.axis([-5, 105, 0, 5])</code>', 'x·y 범위 한 번에'),
  ('<code>annotate</code> + offset', "<code>annotate(i, xy=(j, k), xytext=(5, -5), textcoords='offset points')</code>", '점 옆에 이름'),
  ('<code>pie</code>', "<code>plt.pie(rat, labels=, autopct='%.2f%%', colors=, explode=, shadow=True)</code>", '원형 차트'),
 ]))

CHAPTERS.append(dict(
 id='c4', short='Ch12-3', qtitle='워드 클라우드',
 title='Ch12-3 · 워드 클라우드 시각화',
 tag='파일 · Counter · wordcloud', nb='Section 03_워드 클라우드 시각화 .ipynb',
 scope='텍스트 파일 3개를 만들어 읽고 → 단어로 자르고 불필요한 글자를 지운 뒤 → <code>Counter</code>로 빈도를 세서 → <b>워드 클라우드</b>로 그립니다 (기본 · 색 · 하트 모양 마스크).',
 libs=[('<code>import glob</code>', '*.txt 파일 이름 모두 찾기', '<code>glob.glob</code>'),
       ('<code>from collections import Counter</code>', '단어 빈도', '<code>Counter</code> <code>sorted(..., key=lambda)</code>'),
       ('<code>import pandas as pd</code>', '빈도를 표로', '<code>DataFrame</code> <code>columns</code> <code>set_index</code> <code>to_dict</code>'),
       ('<code>import matplotlib.font_manager as fm</code>', '한글 글꼴', '<code>fm.FontProperties</code>'),
       ('<code>from wordcloud import WordCloud</code>', '워드 클라우드', '<code>WordCloud(...)</code> <code>generate_from_frequencies</code>'),
       ('<code>from PIL import Image</code>', '모양(마스크) 이미지 열기', '<code>Image.open</code>')],
 steps=[
  ('텍스트 파일 만들기', [
   ('# proverb.txt\ncontents=""" 작은 일에 성실한 사람은 큰일에도 성실하고,\n작은 일에 정직하지 못한 사람은 큰일에도 정직하지 못하다.\n누가복음 16:10\n변함없이 서로 사랑하는 이가 친구이며\n위급할 때 서로 돕는 이가 형제다.\n잠언 17:17"""\nfile=⟦open⟧("./proverb.txt", \'⟦w⟧\') #mode w\nfile.⟦write⟧(contents)\nfile.⟦close⟧()',
    "여러 줄 문장을 contents에 담고, proverb.txt를 쓰기 모드로 열어 쓰고 닫아라.",
    '<code>"""…"""</code> = 여러 줄 문자열. <code>\'w\'</code>는 파일을 새로 씀.'),
   ("# hello.txt\nfile=open(\"./hello.txt\",'⟦a⟧')\nwhile 1:\n  content=⟦input⟧()\n  if not content: ⟦break⟧\n  file.write(content+ '\\n')\n  print(content)\nfile.close()",
    "hello.txt를 이어 쓰기 모드로 열고, 빈 줄이 입력될 때까지 입력받은 줄을 파일에 한 줄씩 덧붙여라.",
    "<code>while 1:</code> = 무한 반복, 아무것도 안 치고 Enter → <code>not content</code>가 참 → break. <code>'a'</code>라서 실행할 때마다 뒤에 추가."),
   ("# fruits.txt\nfruits=[\"apple\",\"apple\",\"apple\",\"banana\",\"banana\",\"orange\",\"mango\",\"orange\",\"orange\",\"orange\"]\nindex=len(fruits)\nfile=open(\"./fruits.txt\",'a')\nfor i in range(len(fruits)):\n  if i < (index-1):\n    file.write(fruits[i]+'⟦\\t⟧')\n  else:\n    file.write(fruits[i]+'⟦\\n⟧')\nfile.close()",
    "과일 10개를 마지막 것 전까지는 탭으로, 마지막은 줄바꿈으로 이어 fruits.txt에 덧붙여라.",
    "한 줄에 과일 10개가 탭으로 구분됨. 강의 폴더의 fruits.txt에 같은 줄이 <b>두 번</b> 있는 건 <code>'a'</code> 모드로 두 번 실행했기 때문."),
  ]),
  ('파일 읽어 단어로 자르기', [
   ("import os\nimport ⟦glob⟧\nf1=[]\nfor file in glob.glob('*.txt'):\n  with open(file, '⟦r⟧', newline='') as filereader:\n    for row in filereader:\n      contents=row.⟦split⟧()\n      for i in contents:\n        contents=i.⟦strip⟧('.').strip(',').strip('')\n        f1.⟦append⟧(contents)\nf1",
    "폴더의 모든 txt 파일을 하나씩 읽기 모드로 열어, 줄마다 공백으로 잘라 단어마다 양 끝의 마침표·쉼표를 떼고 f1 리스트에 모아라.",
    "<code>glob.glob('*.txt')</code> = 파일 이름 목록. 파일 → 줄 → 단어 3중 반복. 결과 <code>['apple', 'apple', …, '안녕하세요', 'hello', …]</code>."),
  ]),
  ('불용어 · 조사 지우기', [
   ("f1=[]\nfor file in glob.glob('*.txt'):\n  with open(file, 'r', newline='') as filereader:\n    for row in filereader:\n      contents=row.split()\n      for i in contents:\n        contents=i.strip('.').strip(',').strip('').strip('를').strip('을').strip(\"''\")\n        contents=contents.strip('합니다').strip('하세요')\n        contents=contents.strip('에')\n        f1.append(contents)\nf1",
    "앞과 같이 읽되 양 끝의 를·을·따옴표, ‘합니다’·‘하세요’, ‘에’까지 떼라.",
    "‘안녕하세요’ → ‘안녕’, ‘추가합니다’ → ‘추가’, ‘일에’ → ‘일’. 주의: <code>strip('합니다')</code>는 단어가 아니라 <b>합·니·다 글자 각각</b>을 양 끝에서 지움 → ‘형제다.’ → ‘형제’, ‘못하다’ → ‘못하’처럼 됨."),
  ]),
  ('단어 빈도수 구하기', [
   ("from collections import Counter\nword_counts=⟦Counter⟧(f1)\ndict(word_counts)\nwc=⟦sorted⟧(word_counts.⟦items⟧(),⟦key=⟧⟦lambda⟧ count:count[1], ⟦reverse=⟧True)\nwc",
    "f1의 단어별 개수를 세고, (단어, 개수) 쌍을 개수가 큰 순서로 정렬해 wc에 담아라.",
    "결과 <code>[('orange', 8), ('apple', 6), ('banana', 4), ('mango', 2), …]</code>. fruits.txt가 두 줄이라 orange 4×2 = 8."),
   ("import pandas as pd\nwcdf=pd.⟦DataFrame⟧(wc)\nwcdf.⟦columns⟧=['word', 'freq']\nwcdf1=wcdf.⟦set_index⟧('word')\nwcdf1.head()",
    "wc를 표로 바꾸고 열 이름을 word, freq로 붙인 뒤 word 열을 인덱스로 만들어라.",
    "인덱스가 단어, 값이 빈도인 표 → 다음 단계에서 <code>to_dict()</code>로 {단어: 빈도}."),
  ]),
  ('설치 · 한글 글꼴', [
   ("!pip install wordcloud\n!pip install konlpy\nimport pandas as pd\nimport numpy as np\nimport re\n# 한글 표현을 위해 폰트 설치\n%config InlineBackend.figure_format ='retina'\n!apt -qq -y install fonts-nanum > /dev/null\nimport matplotlib.⟦font_manager⟧ as ⟦fm⟧\n# 나눔바른고딕 사용\nfontpath='C:/Windows/Fonts/NanumGothic.ttf'\nfont=fm.⟦FontProperties⟧(fname=fontpath, size=9)",
    "wordcloud와 konlpy를 설치하고, 나눔 글꼴을 설치한 뒤 글꼴 파일 경로로 글꼴 설정을 만들어라.",
    "konlpy = 한국어 형태소 분석. <code>!apt</code>는 코랩(리눅스) 명령이라 윈도우에서는 ‘지정된 경로를 찾을 수 없습니다’가 뜸 → 함께 준 <b>NanumGothic.ttf를 설치</b>하라는 것이 교안 안내."),
  ]),
  ('워드 클라우드 그리기', [
   ("import matplotlib.pyplot as plt\nfrom ⟦wordcloud⟧ import ⟦WordCloud⟧\n\nword_freq=wcdf1['freq'].⟦to_dict⟧()\nwordcloud=WordCloud(⟦font_path=⟧'NanumGothic.ttf', width=1000, height=1000).⟦generate_from_frequencies⟧(word_freq)\nplt.⟦imshow⟧(wordcloud)\nplt.show()",
    "빈도 열을 {단어: 빈도} 딕셔너리로 바꾸고, 나눔고딕·1000×1000 워드 클라우드를 그 빈도로 만들어 화면에 그려라.",
    "<b>소문자 wordcloud = 모듈, 대문자 WordCloud = 클래스</b>. 한글은 <code>font_path</code>가 없으면 네모(□)로 깨짐. 이미지는 <code>imshow</code>로 그림."),
   ("wordcloud=WordCloud(font_path='NanumGothic.ttf', ⟦background_color=⟧'white', ⟦colormap=⟧'autumn').generate_from_frequencies(word_freq)\nplt.imshow(wordcloud)\nplt.title('Word Frequency', size=13) # 제목 지정\nplt.show()",
    "배경은 흰색, 글자 색 묶음은 autumn으로 다시 만들고 제목을 붙여라.",
    "빈도가 클수록 글자가 크게 = <b>빈도수나 중요도에 따라 부각</b>."),
  ]),
  ('모양(마스크) 넣기', [
   ("from ⟦PIL⟧ import ⟦Image⟧\nimport numpy as np\nim=Image.open('heart.png') # 이미지 파일 읽어오기\nmask_arr=np.array(im) # 픽셀 값 배열 형태 변환\nwordcloud=WordCloud(font_path='NanumGothic.ttf', background_color='white', colormap='autumn',width=700,height=700,random_state=43,⟦mask=⟧mask_arr,prefer_horizontal=True).generate_from_frequencies(word_freq)\nplt.figure(figsize=(6, 6))\nplt.imshow(wordcloud)\nplt.title('Word Frequency', size=13)\nplt.⟦axis⟧('off')\nplt.show()",
    "하트 그림을 열어 픽셀 배열로 바꾸고, 그 모양 안에만 단어를 채운 워드 클라우드를 6×6 크기로 축 없이 그려라.",
    "마스크 = <b>흰 부분은 비우고 나머지 모양 안에만</b> 글자를 채움. <code>random_state=43</code> 배치 고정, <code>prefer_horizontal=True</code> 가로 글자 위주, <code>axis('off')</code> 눈금 숨김."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>단계</th><th>교안 내용</th><th>코드</th></tr>
<tr><td><b>워드 클라우드</b></td><td>단어를 시각화하기 위해 사용 · <b>빈도수나 중요도</b>에 따라 부각시켜 나타냄</td><td><code>WordCloud(...)</code></td></tr>
<tr><td>빈도수 구하기 전 준비</td><td>① 마침표, 쉼표, 공백 제거 ② 사용하지 않는 <b>불용어</b> 제거 ③ 조사, ‘합니다’, ‘하세요’ 등을 제거</td><td><code>split()</code> · <code>strip()</code></td></tr>
<tr><td>단어별 개수 세기</td><td>Counter 모듈 사용</td><td><code>Counter(f1)</code></td></tr>
<tr><td>라이브러리</td><td>wordcloud와 konlpy 설치 → 폰트와 글꼴 설정 → matplotlib, WordCloud 임포트</td><td><code>!pip install wordcloud</code></td></tr>
<tr><td>여러 모양</td><td>마스크 설정: image 라이브러리, numpy 임포트</td><td><code>Image.open</code> → <code>np.array</code> → <code>mask=</code></td></tr>
</table></div>
<div class="tbl"><table>
<tr><th>파일 모드</th><th>뜻</th><th>이 예제</th></tr>
<tr><td><code>'r'</code></td><td>읽기 (기본값)</td><td>모든 txt 읽기</td></tr>
<tr><td><code>'w'</code></td><td>쓰기 · 있으면 <b>지우고 새로</b></td><td>proverb.txt</td></tr>
<tr><td><code>'a'</code></td><td>이어 쓰기 · 기존 내용 <b>뒤에 추가</b></td><td>hello.txt · fruits.txt</td></tr>
</table></div>
''',
 sum=[
  ("<code>open(파일, 모드)</code>", "<code>file=open('./proverb.txt', 'w')</code> → <code>write</code> → <code>close</code>", 'r 읽기 · w 쓰기 · a 이어 쓰기'),
  ('<code>glob.glob()</code>', "<code>for file in glob.glob('*.txt'):</code>", '파일 이름 목록'),
  ('<code>split()</code> · <code>strip()</code>', "<code>row.split()</code> <code>i.strip('.').strip(',')</code>", '자르기 · 양 끝 글자 지우기'),
  ('<code>Counter</code>', '<code>word_counts=Counter(f1)</code>', '{단어: 개수}'),
  ('<code>sorted + lambda</code>', '<code>sorted(wc.items(), key=lambda c:c[1], reverse=True)</code>', '개수 내림차순'),
  ('<code>DataFrame</code> → <code>set_index</code> → <code>to_dict</code>', "<code>wcdf1['freq'].to_dict()</code>", '표 → 딕셔너리'),
  ('<code>WordCloud(...)</code>', "<code>WordCloud(font_path=, background_color=, colormap=, mask=).generate_from_frequencies(d)</code>", '워드 클라우드'),
  ('<code>imshow</code> · <code>axis(\'off\')</code>', '<code>plt.imshow(wordcloud)</code>', '이미지 그리기 · 축 숨김'),
  ('<code>Image.open</code> → <code>np.array</code>', "<code>mask_arr=np.array(Image.open('heart.png'))</code>", '마스크 배열'),
 ]))

CHAPTERS.append(dict(
 id='c5', short='Ch12-4', qtitle='지도 시각화 · 폴리엄',
 title='Ch12-4 · 지도 데이터 시각화 · 폴리엄',
 tag='folium · requests', nb='Section 04_지도 데이터 시각화 - 폴리엄.ipynb',
 scope='폴리엄으로 지도를 띄우고(초기 화면) 마커·팝업을 표시한 뒤, 스타벅스 매장 위치를 웹에서 받아(JSON) 표로 바꾸고 지도에 매장을 찍습니다.',
 libs=[('<code>import folium</code>', '지도 시각화', '<code>folium.Map</code> <code>folium.Marker</code> <code>folium.Popup</code> <code>add_to</code> <code>save</code>'),
       ('<code>import requests</code>', '웹에 요청', '<code>requests.post</code> <code>.json()</code>'),
       ('<code>from pandas.io.json import json_normalize</code>', 'JSON → 표', '<code>json_normalize(데이터, \'list\')</code>')],
 steps=[
  ('지도 띄우고 마커 표시', [
   ("!pip install folium\nimport ⟦folium⟧\n# 서울시청 지도 좌표인 위도 37.5662952, 경도 126.9779451인 지점을 location에 추가\nfoliumMap=folium.⟦Map⟧(⟦location=⟧[37.5662952, 126.9779451], ⟦zoom_start=⟧16)",
    "folium을 설치·불러오고, 서울시청 좌표를 가운데로 확대 16의 지도를 만들어라.",
    "<b>초기 화면 정하기</b>. <code>location=[위도, 경도]</code> 순서. zoom_start가 클수록 가까이."),
   ("# 지도에서 마커를 표시할 위치를 location 옵션에 위도와 경도로 추가\nfolium.⟦Marker⟧(location=[37.5662952, 126.9779451]).⟦add_to⟧(foliumMap)\npopup=folium.⟦Popup⟧('서울시청위치.', ⟦max_width=⟧300)\nfolium.Marker(location=[37.5662952, 126.9779451], ⟦popup=⟧popup).add_to(foliumMap)\nfoliumMap.⟦save⟧('./foliumMap.html')\nfoliumMap",
    "서울시청 위치에 마커를 지도에 붙이고, ‘서울시청위치.’ 말풍선이 달린 마커를 하나 더 붙인 뒤 지도를 HTML로 저장하고 보여 줘라.",
    "<b>마커 표시</b>: <code>Marker(...).add_to(지도)</code> 순서 (지도에 마커를 ‘붙임’). 팝업은 마커를 눌렀을 때 뜸. 노트북 마지막 줄에 지도 변수만 쓰면 화면에 지도가 나옴."),
  ]),
  ('매장 위치 데이터 받기', [
   ("import ⟦requests⟧\nimport folium\nfrom pandas.io.json import ⟦json_normalize⟧\ntargetSite='https://www.starbucks.co.kr/store/getStore.do?r=8K3XF06R9Q'\nreq=requests.⟦post⟧(targetSite, ⟦data=|data=post⟧{\n'ins_lat': 37.563398,\n'ins_lng': 126.9863309,\n'p_sido_cd': '01',\n'p_gugun_cd': '',\n'in_biz_cd': '',\n'iend': 600,\n'set_date': ''\n})\nstarbucks=req.⟦json⟧()\nprint(type(starbucks))",
    "스타벅스 매장 찾기 주소에 서울(시도 코드 01) 조건을 담아 POST로 요청하고, 응답 JSON을 딕셔너리로 바꿔 자료형을 출력해라.",
    "출력 <code>&lt;class 'dict'&gt;</code> → <b>매장 위치 정보를 딕셔너리로 변환</b>. <code>iend: 600</code> = 최대 600개."),
  ]),
  ('표로 바꾸고 필요한 열만', [
   ("starbucks_df=json_normalize(starbucks, '⟦list⟧')\nstarbucks_df\nstarbucks_df_map=starbucks_df[['s_name','sido_code','sido_name','gugun_code','gugun_name',\n'doro_address','lat','lot']]\nstarbucks_df_map\nstarbucks_df_map['lat']=starbucks_df_map['lat'].⟦astype⟧(float)\nstarbucks_df_map['lot']=starbucks_df_map['lot'].astype(float)",
    "딕셔너리 안 list 키의 매장 목록을 표로 펴고, 매장명·시도·구군·도로명 주소·위도·경도 열만 고른 뒤 위도·경도를 실수로 바꿔라.",
    "<code>lat</code> 위도 · <code>lot</code> 경도. 글자로 온 좌표를 숫자로. 노트북에 뜨는 경고 두 개: <code>json_normalize</code>는 이제 <code>pd.json_normalize</code>를 쓰라는 FutureWarning, 잘라 낸 표에 대입해서 생기는 SettingWithCopyWarning (결과는 정상)."),
  ]),
  ('매장 마커 찍기', [
   ("starbucksMap=folium.Map(location=[37.5700249, 126.9836398], zoom_start=17)\npopup=folium.Popup('종각점', max_width=300)\nfolium.Marker(location=[37.569918, 126.984528], popup=popup).add_to(starbucksMap)\npopup=folium.Popup('종로관철점', max_width=300)\nfolium.Marker(location=[37.569058, 126.986013], popup=popup).add_to(starbucksMap)\npopup=folium.Popup('종로구청점', max_width=300)\nfolium.Marker(location=[37.572662, 126.981138], popup=popup).add_to(starbucksMap)\nstarbucksMap.save('./starMap1.html')\nstarbucksMap",
    "종각 근처를 가운데로 확대 17 지도를 만들고, 종각점·종로관철점·종로구청점 위치에 이름 말풍선이 달린 마커를 붙여 저장해라.",
    "표의 lat, lot 값을 마커 location에 넣은 것. 같은 <code>popup</code> 변수를 다시 만들어 매장마다 씀."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td><b>폴리엄 (Folium)</b></td><td><b>좌푯값을 그려 주는 지리 정보 시각화 라이브러리</b> · 빠르고 직관적이게 지도 데이터 사용</td></tr>
<tr><td>순서</td><td>① 초기 화면 정하기 <code>folium.Map</code> → ② 마커 표시 <code>Marker(...).add_to(지도)</code> → ③ 매장 위치 정보를 딕셔너리로 변환 <code>requests.post</code> · <code>.json()</code> → 표로 <code>json_normalize</code> → 마커</td></tr>
<tr><td>좌표</td><td><code>[위도(lat), 경도(lot/lng)]</code> · 서울은 위도 37, 경도 126~127</td></tr>
<tr><td>저장</td><td><code>지도.save('파일.html')</code> → 브라우저에서 열 수 있는 HTML 지도</td></tr>
</table></div>
''',
 sum=[
  ('<code>folium.Map</code>', '<code>folium.Map(location=[37.56, 126.97], zoom_start=16)</code>', '지도 (초기 화면)'),
  ('<code>Marker(...).add_to()</code>', '<code>folium.Marker(location=[...], popup=popup).add_to(m)</code>', '마커 붙이기'),
  ('<code>folium.Popup</code>', "<code>folium.Popup('종각점', max_width=300)</code>", '말풍선'),
  ('<code>지도.save()</code>', "<code>m.save('./foliumMap.html')</code>", 'HTML로 저장'),
  ('<code>requests.post</code> → <code>.json()</code>', '<code>req=requests.post(url, data={...}); req.json()</code>', '웹 응답 → 딕셔너리'),
  ('<code>json_normalize</code>', "<code>json_normalize(starbucks, 'list')</code>", 'JSON 목록 → 표'),
  ('<code>astype(float)</code>', "<code>df['lat'].astype(float)</code>", '좌표를 실수로'),
 ]))

CH11_CLASS_SPLIT_NOTE = "<code>train.columns[:13]</code> = 0~12번 열(특성 13개), <code>[13:]</code> = 13번 열(label). 특성 개수만큼 앞에서 자르는 것이라 <b>숫자가 장마다 다름</b>(13 · 10 · 12 · 11 · 13)."

CHAPTERS.append(dict(
 id='c6', short='Ch11-2①', qtitle='와인 경작자 분류 (K-NN · 랜덤 포레스트)',
 title='Ch11-2 ① · 인공지능과 분류 · 와인 경작자 분류',
 tag='sklearn · 다중분류', nb='11 인공지능 데이터 분석-2.ipynb (코드 11-1 ~ 11-6)',
 scope='사이킷런 와인 데이터(178개, 특성 13, 클래스 3)를 표로 만들어 7:3으로 나누고, <b>K-NN</b>(72.2%)과 특성 3개를 뺀 <b>랜덤 포레스트</b>(96.3%)로 경작자를 분류합니다.',
 libs=[('<code>from sklearn.datasets import load_wine</code>', '와인 데이터', '<code>load_wine()</code> <code>.DESCR</code> <code>.data</code> <code>.target</code> <code>.feature_names</code>'),
       ('<code>import pandas as pd</code> · <code>import numpy as np</code>', '표로 만들기', '<code>pd.DataFrame</code> <code>astype</code> <code>pd.Series</code> <code>drop</code>'),
       ('<code>from sklearn.model_selection import train_test_split</code>', '학습 / 테스트 분할', '<code>test_size</code> <code>random_state</code> <code>stratify</code>'),
       ('<code>from sklearn.neighbors import KNeighborsClassifier</code>', 'K-NN', '<code>fit</code> <code>predict</code>'),
       ('<code>from sklearn import metrics</code>', '정확도', '<code>metrics.accuracy_score</code>'),
       ('<code>import seaborn as sns</code>', '특성 관계 보기', '<code>sns.pairplot</code>'),
       ('<code>from sklearn.ensemble import RandomForestClassifier</code>', '랜덤 포레스트', '<code>n_estimators</code>')],
 steps=[
  ('와인 데이터 확인 (11-1)', [
   ("from sklearn.⟦datasets⟧ import ⟦load_wine⟧\nwine = load_wine()\nprint(wine.⟦DESCR⟧)",
    "사이킷런 datasets에서 load_wine을 가져와 와인 데이터를 불러오고 설명을 출력해라.",
    "DESCR = description(설명). 178개 · 특성 13개(Alcohol, Malic acid … Proline) · 클래스 3개(class_0~2 = 경작자)."),
  ]),
  ('원시 데이터 → 학습 데이터 (11-2)', [
   ("import pandas as pd\nimport numpy as np\n\nwine_feature = wine.⟦data⟧\nwine_label = wine.⟦target⟧\n\ndf_wine = pd.DataFrame(⟦data=⟧wine_feature, columns=[wine.⟦feature_names⟧])\ndf_wine['label'] = wine_label\ndf_wine",
    "특성 배열과 레이블 배열을 꺼내, 특성 배열을 특성 이름을 열 이름으로 하는 표로 만들고 label 열을 추가해라.",
    "<code>wine.data</code> = 특성 넘파이 배열, <code>wine.target</code> = 레이블 넘파이 배열. 표는 178행 × 14열(특성 13 + label). 클래스가 3개 → <b>다중분류(Multi-class)</b>."),
  ]),
  ('학습 / 테스트 분할 (11-3)', [
   ("from sklearn.⟦model_selection⟧ import ⟦train_test_split⟧\n\ndf_wine = df_wine.⟦astype⟧({'label':'int'})\ntrain, test = train_test_split(df_wine, ⟦test_size=⟧0.3, ⟦random_state=⟧0,\n                               ⟦stratify=⟧df_wine['label'])\n\ntrain_X = train[train.columns[⟦:13⟧]]\ntrain_Y = train[train.columns[⟦13:⟧]]\n\ntest_X = test[test.columns[:13]]\ntest_Y = test[test.columns[13:]]",
    "label을 정수로 바꾸고, 표를 테스트 30%·난수 0·레이블 비율 유지로 train과 test로 나눈 뒤, 각각 앞 13열은 X(특성), 나머지는 Y(레이블)로 나눠라.",
    "중간고사 때와 달리 <b>표째로 나눈 뒤</b> X, Y로 다시 자름 → 반환값 2개(train, test). <code>stratify</code> = 학습·테스트에 각 레이블이 <b>적절한 비율로</b> 들어가게. " + CH11_CLASS_SPLIT_NOTE),
  ]),
  ('K-NN 분류 (11-4)', [
   ("from sklearn.⟦neighbors⟧ import ⟦KNeighborsClassifier⟧\nfrom sklearn import ⟦metrics⟧\n\n#학습하기\nmodel = KNeighborsClassifier()\nmodel.⟦fit⟧(train_X, train_Y)\n\n#테스트와 평가하기\npred_knn = model.⟦predict⟧(test_X)\nprint('KNN 알고리즘 분류 정확도:', metrics.⟦accuracy_score⟧(pred_knn, test_Y))",
    "K-NN 모델을 만들어 학습 데이터로 학습하고, 테스트 특성을 분류한 결과와 실제 레이블을 비교해 정확도를 출력해라.",
    "출력 <b>0.7222</b> (72.2%). 레이블 없는 테스트 데이터를 분류 → pred_knn, 실제 test_Y와 비교. 이 교재는 <code>accuracy_score(예측, 정답)</code> 순서로 씀."),
  ]),
  ('특성 관계 시각화 (11-5)', [
   ("import seaborn as sns\n\ndf_analysis = pd.DataFrame(wine.data, columns=wine.feature_names)\nwine_class = pd.⟦Series⟧(wine.target, ⟦dtype=⟧'category')\nwine_class = wine_class.⟦cat⟧.⟦rename_categories⟧(wine.⟦target_names⟧)\ndf_analysis['label'] = wine_class\n\nsns.⟦pairplot⟧(⟦vars=⟧['alcohol', 'alcalinity_of_ash', 'total_phenols', 'flavanoids'],\\\n             hue='label', data=df_analysis)",
    "분석용 표를 만들고, 레이블을 범주형으로 바꿔 0·1·2를 class_0·1·2 이름으로 바꾼 뒤, 특성 4개끼리의 관계를 레이블별 색으로 그려라.",
    "학습 전 <b>데이터 전처리가 필수</b> → 불필요하거나 방해되는 특성을 정리하는 데 <b>상관분석</b> 기법 활용. pairplot = 특성 두 개씩 산점도, 대각선은 특성별 레이블 분포."),
  ]),
  ('랜덤 포레스트 분류 (11-6)', [
   ("from sklearn.⟦ensemble⟧ import ⟦RandomForestClassifier⟧\n\ndf_wine_proc = df_wine.⟦drop⟧(⟦labels=⟧['alcalinity_of_ash', 'total_phenols',\n                                    'proanthocyanins'], ⟦axis=⟧1)\ndf_wine_proc = df_wine_proc.astype({'label':'int'})\n\ntrain, test = train_test_split(df_wine_proc, test_size=0.3, random_state=0,\\\n                               stratify=df_wine_proc['label'])\ntrain_X=train[train.columns[⟦:10⟧]]\ntrain_Y=train[train.columns[⟦10:⟧]]\ntest_X=test[test.columns[:10]]\ntest_Y=test[test.columns[10:]]",
    "중요도가 낮은 특성 3개 열을 지우고, 다시 7:3으로 나눠 앞 10열은 특성, 나머지는 레이블로 나눠라.",
    "<code>axis=1</code> = 열 방향(열 삭제). 특성 13 − 3 = <b>10</b>개라 자르는 위치가 10."),
   ("model = RandomForestClassifier(⟦n_estimators=⟧3)\nmodel.fit(train_X, train_Y)\npred_RF = model.predict(test_X)\nprint('랜덤 포레스트 알고리즘 분류 정확도:', metrics.accuracy_score(pred_RF, test_Y))",
    "트리 3개짜리 랜덤 포레스트로 학습·예측하고 정확도를 출력해라.",
    "출력 <b>0.963</b> (96.3%) → K-NN(72.2%)보다 성능이 높음. 랜덤 포레스트는 트리 여러 개라 실행마다 조금씩 달라질 수 있음."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>코드</th><th>교안 설명</th></tr>
<tr><td>11-2</td><td>wine.data = 특성 넘파이 배열, wine.target = 레이블 넘파이 배열 → 데이터프레임 df_wine으로 변환하고 label 열 추가 (원시 데이터 → 학습 데이터)</td></tr>
<tr><td>11-3</td><td>테스트 데이터는 학습에서 사용하지 않은 것으로 구성. <b>stratify</b> = 학습·테스트에 각 레이블이 적절한 비율로 포함. train, test를 다시 특성과 레이블로 분리</td></tr>
<tr><td>11-4</td><td>모형이 K-NN으로 분류하도록 설정 → 학습 → 테스트 분류 결과 pred_knn과 실제 레이블 test_Y 비교</td></tr>
<tr><td>11-5</td><td>학습 전 전처리 필수. 불필요하거나 방해되는 특성 정리에 상관분석 활용</td></tr>
<tr><td>11-6</td><td>중요도가 낮은 alcalinity_of_ash, total_phenols, proanthocyanins 제거 후 학습 → 96.2%</td></tr>
</table></div>
<p><b>K-NN</b>: 가까운 k개(기본 5개)의 다수결. <b>랜덤 포레스트</b>: 의사결정 트리 여러 개(<code>n_estimators</code>)의 다수결.</p>
''',
 sum=[
  ('<code>load_wine()</code>', '<code>wine=load_wine(); wine.data, wine.target, wine.feature_names</code>', '특성 · 레이블 · 이름'),
  ('<code>pd.DataFrame(data=, columns=)</code>', "<code>df['label']=wine_label</code>", '표 + 레이블 열'),
  ("<code>astype({열:'int'})</code>", "<code>df.astype({'label':'int'})</code>", '자료형'),
  ('<code>train_test_split(표, …)</code>', "<code>train, test = train_test_split(df, test_size=0.3, random_state=0, stratify=df['label'])</code>", '표째로 분할'),
  ('<code>columns[:n]</code> / <code>[n:]</code>', '<code>train[train.columns[:13]]</code>', '특성 / 레이블'),
  ('<code>fit → predict → accuracy_score</code>', '<code>metrics.accuracy_score(pred, test_Y)</code>', '학습 · 예측 · 평가'),
  ('<code>drop(labels=, axis=1)</code>', "<code>df.drop(labels=['a','b'], axis=1)</code>", '열 삭제'),
  ('<code>pairplot</code>', "<code>sns.pairplot(vars=[...], hue='label', data=df)</code>", '특성 관계'),
 ]))

CHAPTERS.append(dict(
 id='c7', short='Ch11-2②', qtitle='화이트 / 레드 이진분류 (SVM · 랜덤 포레스트)',
 title='Ch11-2 ② · 화이트와인과 레드와인 분류 (이진분류)',
 tag='UCI 데이터 · SVM · 평가 지표', nb='11 인공지능 데이터 분석-2.ipynb (코드 11-7 ~ 11-13)',
 scope='UCI 보관소의 와인 품질 데이터(화이트 4,898 + 레드 1,599 = 6,497행)에 class 레이블(화이트 1 · 레드 0)을 붙여 합치고 <b>SVM</b>(98.46%)과 <b>랜덤 포레스트</b>(99.2%)로 이진분류, <code>classification_report</code>로 정밀도·재현율·F1까지 봅니다.',
 libs=[('<code>import pandas as pd</code>', '웹 CSV 읽기 · 합치기', '<code>pd.read_csv(url, sep=\';\')</code> <code>pd.concat</code>'),
       ('<code>from sklearn import svm</code>', 'SVM', '<code>svm.SVC(kernel=, C=, gamma=)</code>'),
       ('<code>from sklearn import metrics</code><br><code>from sklearn.metrics import classification_report</code><br><code>from sklearn.metrics import f1_score</code>', '평가', '<code>accuracy_score</code> <code>classification_report</code>'),
       ('<code>from sklearn.ensemble import RandomForestClassifier</code>', '랜덤 포레스트', '<code>n_estimators=10</code>')],
 steps=[
  ('데이터프레임 생성 (11-7)', [
   ("import numpy as np\nimport pandas as pd\ndf_white = pd.⟦read_csv⟧('https://archive.ics.uci.edu/ml/machine-learning-databases\\\n                        /wine-quality/winequality-white.csv', ⟦sep=⟧';')\ndf_red = pd.read_csv('https://archive.ics.uci.edu/ml/machine-learning-databases\\\n                      /wine-quality/winequality-red.csv', sep=';')\n\ndf_white",
    "UCI 주소의 화이트와인·레드와인 CSV를 세미콜론 구분으로 읽어 각각 표로 만들어라.",
    "파일을 내려받지 않고 <b>링크 주소로 직접</b> 읽음. 이 파일은 쉼표가 아니라 <code>;</code>로 구분 → <code>sep=';'</code>. 특성 11개 + quality 열 = 12열."),
  ]),
  ('레이블 열 추가 · 병합 (11-8, 11-9)', [
   ("df_white['class'] = ⟦1|1w⟧\ndf_red['class'] = ⟦0|0r⟧\n\ndf_wine_category = pd.⟦concat⟧([df_white, df_red])",
    "화이트와인 표에는 class 열에 1을, 레드와인 표에는 0을 넣고, 두 표를 위아래로 이어 붙여라.",
    "열에 숫자 하나를 대입하면 <b>모든 행</b>에 그 값. 병합 결과 <b>6,497행 × 13열</b> (특성 11 + quality + class)."),
  ]),
  ('학습 데이터 분할 (11-10)', [
   ("from sklearn.model_selection import train_test_split\n\ndf_wine_category = df_wine_category.astype({'class':'int'})\ntrain, test = train_test_split(df_wine_category, test_size=0.3, random_state=0,\\\n                               stratify=df_wine_category['class'])\n\ntrain_X = train[train.columns[⟦:12⟧]]\ntrain_Y = train[train.columns[⟦12:⟧]]\ntest_X = test[test.columns[:12]]\ntest_Y = test[test.columns[12:]]\n\ntrain_X",
    "class를 정수(범주)로 바꾸고, class 비율을 유지해 7:3으로 나눈 뒤 앞 12열은 특성, 나머지(class)는 레이블로 나눠라.",
    "여기서는 <b>quality도 특성</b>에 들어감 (0~11번 = 특성 11 + quality). 12번 열 class가 레이블. 테스트 1,950행."),
  ]),
  ('라이브러리 (11-11)', [
   ("from sklearn import ⟦svm⟧\nfrom sklearn import metrics\nfrom sklearn.metrics import ⟦classification_report⟧\nfrom sklearn.metrics import ⟦f1_score⟧",
    "사이킷런에서 svm 패키지, 평가용 metrics, 분류 리포트와 F1 점수 함수를 불러와라.",
    "SVM = <b>이진분류 성능이 좋다고 알려진</b> 알고리즘. svm은 모듈째 가져와서 <code>svm.SVC</code>로 씀."),
  ]),
  ('SVM 이진분류 (11-12)', [
   ("model = svm.⟦SVC⟧(⟦kernel=⟧'linear', ⟦C=⟧0.1, ⟦gamma=⟧0.1)\nmodel.fit(train_X, train_Y)\npred_SVM = model.predict(test_X)\n\nprint('SVM 알고리즘 분류 정확도:', metrics.accuracy_score(pred_SVM, test_Y))\nprint(classification_report(pred_SVM, test_Y))",
    "직선 경계 SVM을 C 0.1, gamma 0.1로 만들어 학습·예측하고, 정확도와 분류 리포트를 출력해라.",
    "출력 <b>0.9846</b> (98.46%). 리포트: 0(레드) precision 0.95 · recall 0.98 · f1 0.97 · support 466 / 1(화이트) 0.99 · 0.99 · 0.99 · 1484."),
  ]),
  ('랜덤 포레스트 이진분류 (11-13)', [
   ("from sklearn.ensemble import RandomForestClassifier\nmodel = RandomForestClassifier(n_estimators=10)\nmodel.fit(train_X, train_Y)\npred_RF = model.predict(test_X)\n\nprint('Random Forest 알고리즘 분류 정확도:', metrics.accuracy_score(pred_RF,test_Y))\nprint(classification_report(pred_RF,test_Y))",
    "트리 10개 랜덤 포레스트로 학습·예측하고 정확도와 분류 리포트를 출력해라.",
    "출력 <b>0.9918</b> (99.2%) → SVM보다 약간 향상."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>평가 지표</th><th>뜻 (교안)</th></tr>
<tr><td><b>정확도 (Accuracy)</b></td><td>전체 중 맞힌 비율</td></tr>
<tr><td><b>정밀도 (Precision)</b></td><td>모형의 분류 결과 중 맞은 것의 비율 (레드라고 한 것 중 진짜 레드)</td></tr>
<tr><td><b>재현율 (Recall)</b></td><td>실제로 레드와인인 데이터 중 모형이 레드와인으로 분류한 것의 비율</td></tr>
<tr><td><b>F1-score</b></td><td>정밀도와 재현율의 <b>조화평균</b> = 2 × P × R ÷ (P + R). 인공지능 모형 평가에 매우 자주 사용</td></tr>
<tr><td>support</td><td>그 클래스의 데이터 개수 (466 + 1484 = 1950 = 테스트 수)</td></tr>
</table></div>
<p><b>F1-score의 장점</b>: 레이블 분포가 일정하지 않을 때(여기도 화이트 4,898 : 레드 1,599) 정확도만으로 평가하면 통계상의 오류를 범할 수 있음 → 각 클래스를 잘 맞추고 덜 틀리는지 봐야 함.</p>
<p>계산 예 (SVM, 클래스 0): P = 0.95, R = 0.98 → F1 = 2 × 0.95 × 0.98 ÷ 1.93 ≈ <b>0.97</b>.</p>
<p class="note">교안에 “레드와인 데이터는 4,898행”이라고 적힌 곳은 오타입니다. 6,497 − 4,898 = 1,599행.</p>
''',
 sum=[
  ("<code>pd.read_csv(url, sep=';')</code>", "<code>pd.read_csv('https://…/winequality-white.csv', sep=';')</code>", '웹 CSV · 세미콜론'),
  ("<code>df['열'] = 값</code>", "<code>df_white['class'] = 1</code>", '레이블 열 추가'),
  ('<code>pd.concat([a, b])</code>', '<code>pd.concat([df_white, df_red])</code>', '위아래로 병합'),
  ('<code>svm.SVC()</code>', "<code>svm.SVC(kernel='linear', C=0.1, gamma=0.1)</code>", 'SVM 분류'),
  ('<code>classification_report</code>', '<code>print(classification_report(pred, test_Y))</code>', '정밀도 · 재현율 · F1'),
 ]))

CHAPTERS.append(dict(
 id='c8', short='Ch11-3①', qtitle='와인 등급 예측 (다중 선형 회귀 · 랜덤 포레스트)',
 title='Ch11-3 ① · 인공지능과 예측 · 와인 등급 예측',
 tag='plotly · heatmap · statsmodels ols', nb='11 인공지능 데이터 분석-3.ipynb (코드 11-14 ~ 11-20)',
 scope='화이트+레드 와인을 합쳐 특성 11개로 <b>품질(quality, 3~9)</b>을 예측합니다. 레이블 분포(히스토그램)·상관관계(히트맵)를 보고, <b>다중 선형 회귀</b>(46%)와 <b>랜덤 포레스트</b>(66%)를 비교합니다.',
 libs=[('<code>import plotly.express as px</code>', '히스토그램 (인터랙티브)', '<code>px.histogram</code>'),
       ('<code>import matplotlib.pyplot as plt</code> · <code>import seaborn as sns</code>', '히트맵', '<code>sns.heatmap(df.corr(), annot=True)</code>'),
       ('<code>from statsmodels.formula.api import ols, glm</code>', '공식으로 다중 회귀', "<code>ols('y ~ x1 + x2', data=).fit()</code>"),
       ('<code>from sklearn import metrics</code> · <code>RandomForestClassifier</code>', '정확도 · 비교 모델', '<code>accuracy_score</code>')],
 steps=[
  ('레이블 분포 확인 (11-14)', [
   ("import numpy as np\nimport pandas as pd\nimport ⟦plotly.express⟧ as ⟦px⟧\ndf_white = pd.read_csv('https://archive.ics.uci.edu/ml/machine-learning-databases\\\n/wine-quality/winequality-white.csv', sep=';')\ndf_red = pd.read_csv('https://archive.ics.uci.edu/ml/machine-learning-databases\\\n/wine-quality/winequality-red.csv', sep=';')\ndf_wine_predic = pd.concat([df_white, df_red])\npx.⟦histogram⟧(df_wine_predic.quality)",
    "화이트·레드 와인을 읽어 하나로 합치고, quality 열의 분포를 플롯리 히스토그램으로 그려라.",
    "예측 모형 학습 <b>전에</b> 예측 대상(와인 등급)의 분포를 확인. 5·6등급이 대부분. <code>df.quality</code> = <code>df['quality']</code>."),
  ]),
  ('특성 히트맵 (11-15)', [
   ("import matplotlib.pyplot as plt\nimport seaborn as sns\n\nax = sns.⟦heatmap⟧(df_wine_predic.⟦corr⟧(), ⟦annot=⟧True, ⟦annot_kws=⟧{'size':6})\nplt.show()",
    "열끼리의 상관계수 표를 구해 숫자를 표시한 히트맵(글자 크기 6)으로 그려라.",
    "<b>히트맵</b> = 다변량 데이터를 <b>색상</b>으로 나타내는 그래프. 먼저 <code>corr()</code>로 특성 간 상관관계를 계산. 품질과는 alcohol이 가장 강한 양의 상관."),
  ]),
  ('테스트 데이터 분할 (11-16)', [
   ("from sklearn.model_selection import train_test_split\n\ndf_wine_predic.columns = df_wine_predic.columns.⟦str⟧.⟦replace⟧(' ', '_')\ntrain, test = train_test_split(df_wine_predic, test_size=0.3, random_state=0,\n                               stratify=df_wine_predic['quality'])\n\ntrain_X = train[train.columns[⟦:11⟧]]\ntrain_Y = train[train.columns[⟦11:⟧]]\ntest_X = test[test.columns[:11]]\ntest_Y = test[test.columns[11:]]",
    "열 이름의 공백을 밑줄로 바꾸고, quality 비율을 유지해 7:3으로 나눈 뒤 앞 11열은 특성, 11번 열(quality)은 레이블로 나눠라.",
    "‘fixed acidity’ → ‘fixed_acidity’: 다음 단계 <b>ols 공식에 공백이 있으면 안 되기</b> 때문. 인덱스 11 = quality."),
  ]),
  ('다중 선형 회귀 학습 · 예측 (11-17, 11-18)', [
   ("from ⟦statsmodels⟧.⟦formula⟧.api import ⟦ols⟧, glm\nreg_form = 'quality ⟦~⟧ fixed_acidity + volatile_acidity + citric_acid\\\n            + residual_sugar + chlorides + free_sulfur_dioxide\\\n            + total_sulfur_dioxide + density + pH + sulphates + alcohol'\nreg_result = ols(reg_form, data=train).⟦fit⟧()",
    "quality를 특성 11개로 설명하는 회귀 공식을 문자열로 쓰고, 학습 데이터로 최소자승법 회귀를 학습해라.",
    "<code>'y ~ x1 + x2 + …'</code> = 왼쪽 <b>종속변수</b>, 오른쪽 <b>독립변수</b>. 특성이 11개라 <b>다중</b> 선형 회귀. 중간고사 <code>sms.OLS(y, X)</code>와 달리 공식 문자열과 표(data=)를 줌."),
   ("reg_predict = reg_result.⟦predict⟧(test)\nprint(reg_predict)\nreg_predict = reg_predict.astype('⟦int⟧')",
    "학습된 회귀 모형으로 테스트 데이터의 등급 점수를 예측해 출력하고, 정수로 바꿔라.",
    "예측값은 6.209, 5.648 … 같은 <b>연속값</b>. <code>astype('int')</code>는 반올림이 아니라 <b>버림</b>(6.72 → 6)."),
  ]),
  ('정확도 비교 (11-19, 11-20)', [
   ("from sklearn import metrics\nprint('다중 선형회귀 알고리즘 예측 정확도:', metrics.accuracy_score(reg_predict,test_Y))",
    "정수로 바꾼 회귀 예측과 실제 등급을 비교해 정확도를 출력해라.",
    "출력 <b>0.457</b> (약 46%). 분류 문제보다 낮음 → 이유는 <b>범주형과 연속형 값의 차이</b>."),
   ("from sklearn.ensemble import RandomForestClassifier\n\nmodel = RandomForestClassifier(n_estimators=100)\nmodel.fit(train_X, train_Y)\npred_RF = model.predict(test_X)\nprint('랜덤 포레스트 알고리즘 예측 정확도:', metrics.accuracy_score(pred_RF, test_Y))",
    "트리 100개 랜덤 포레스트로 같은 등급을 예측해 정확도를 출력해라.",
    "출력 <b>0.664</b> (교안 글은 약 65.2%) → 다중 선형 회귀보다 약 20%p 높음."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>용어</th><th>뜻 (교안)</th></tr>
<tr><td><b>하이퍼파라미터 (Hyper parameter)</b></td><td>알고리즘이 동작하는 방식을 정의하려고 <b>사람이 설정하는 인자 값</b> (예: <code>n_estimators</code>, <code>C</code>, <code>epochs</code>)</td></tr>
<tr><td><b>하이퍼파라미터 튜닝</b></td><td>모형 성능을 최적화하기 위해 하이퍼파라미터를 조정하며 성능 확인을 반복하는 과정. <b>베이지안 최적화 · 그리드 서치 · 랜덤 서치</b>가 널리 사용</td></tr>
<tr><td><b>랜덤 포레스트</b></td><td>트리 계열. 의사결정 트리가 여러 개 있는 숲. 학습 데이터를 최대한 중복되지 않게 나눠 트리마다 생성 → 트리 간 상관관계 최소화 → 분류 성능 극대화</td></tr>
<tr><td><b>과적합 (Overfitting)</b></td><td>트리 수가 많더라도 <b>데이터 양이 충분하지 않거나 특성 수가 부족</b>하면 발생</td></tr>
<tr><td>히트맵</td><td>다변량 데이터를 색상으로 나타내는 그래프 (pairplot 말고도 있는 시각화)</td></tr>
</table></div>
<p><b>회귀 정확도가 낮은 이유</b>: 회귀는 6.72 같은 연속값을 내는데 정답은 정수 등급(범주) → 정수로 버리면 6.9도 6이 되어 7과 틀림. 그래서 등급 맞히기는 분류 모델(랜덤 포레스트)이 더 잘 맞음.</p>
''',
 sum=[
  ('<code>px.histogram()</code>', '<code>px.histogram(df.quality)</code>', '레이블 분포'),
  ('<code>sns.heatmap(df.corr())</code>', "<code>sns.heatmap(df.corr(), annot=True, annot_kws={'size':6})</code>", '상관관계를 색으로'),
  ("<code>columns.str.replace(' ', '_')</code>", '<code>df.columns = df.columns.str.replace(\' \', \'_\')</code>', '열 이름 공백 → 밑줄'),
  ("<code>ols('y ~ x1 + …', data=).fit()</code>", "<code>ols(reg_form, data=train).fit()</code>", '다중 선형 회귀'),
  ("<code>predict</code> → <code>astype('int')</code>", "<code>reg_result.predict(test).astype('int')</code>", '연속값 → 정수(버림)'),
 ]))

CHAPTERS.append(dict(
 id='c9', short='Ch11-3②', qtitle='인공신경망 (keras)',
 title='Ch11-3 ② · 심화분석 · 인공신경망으로 와인 등급 예측',
 tag='keras · 원핫 인코딩', nb='11 인공지능 데이터 분석-3.ipynb (코드 11-21 ~ 11-28)',
 scope='케라스 <code>Sequential</code>에 <code>Dense</code> 층 5개(입력 64 → 은닉 32 · 16 · 8 → 출력 7)를 쌓고, 레이블을 <b>원핫 인코딩</b>해 500번 학습한 뒤 평가합니다 (테스트 약 55%).',
 libs=[('<code>from keras.models import Sequential</code>', '층을 순서대로 쌓는 틀', '<code>Sequential()</code> <code>add</code> <code>summary</code> <code>compile</code> <code>fit</code> <code>evaluate</code>'),
       ('<code>from keras.layers import Dense</code>', '층 (뉴런)', "<code>Dense(뉴런 수, input_dim=, activation=)</code>"),
       ('<code>from sklearn.preprocessing import LabelEncoder</code>', '레이블 → 0부터 번호', '<code>fit</code> <code>transform</code>'),
       ('<code>from keras.utils import np_utils</code>', '번호 → 원핫', '<code>np_utils.to_categorical</code>')],
 steps=[
  ('케라스 라이브러리 (11-21)', [
   ("from ⟦keras⟧.⟦models⟧ import ⟦Sequential⟧\nfrom keras.⟦layers⟧ import ⟦Dense⟧",
    "케라스 models에서 Sequential을, layers에서 Dense를 가져와라.",
    "<b>Sequential</b> = 인공신경망 연결 구조를 만들어 모형을 생성할 수 있게 <b>틀을 정의</b>, <b>Dense</b> = 뉴런으로 <b>층(Layer)</b>을 만듦."),
  ]),
  ('틀 정의와 입력층 (11-22)', [
   ("model = Sequential()\nmodel.⟦add⟧(Dense(⟦64⟧, ⟦input_dim=⟧⟦11⟧, ⟦activation=⟧'⟦relu⟧'))",
    "빈 신경망 틀을 만들고, 특성 11개를 입력받는 뉴런 64개짜리 ReLU 층을 첫 층으로 연결해라.",
    "층의 종류와 상관없이 <b>모두 <code>add()</code></b>로 연결. 첫 번째 층은 입력층이라 입력 데이터의 특성 수(<code>input_dim=11</code>)를 알려 줘야 함."),
  ]),
  ('은닉층 (11-23)', [
   ("model.add(Dense(32, activation='relu'))\nmodel.add(Dense(16, activation='relu'))\nmodel.add(Dense(8, activation='relu'))",
    "뉴런 32개, 16개, 8개인 ReLU 층을 차례로 연결해라.",
    "특성 정보는 입력층에서 전달했으므로 <b>다시 입력하지 않음</b>. 뉴런 수는 <b>입력층보다 작게, 출력할 클래스 수보다는 크게</b>. (노트북 원본 첫 줄 <code>mmodel</code>은 오타 → <code>model</code>)"),
  ]),
  ('출력층 · 구조 확인 (11-24)', [
   ("model.add(Dense(⟦7⟧, activation = '⟦softmax⟧'))\nmodel.⟦summary⟧()",
    "등급 7개를 판별할 softmax 출력층을 연결하고 모형 구조를 출력해라.",
    "등급이 3~9 = <b>7개</b> → 출력 뉴런 7. softmax는 10장 logistic 함수처럼 값에 따라 클래스를 구분. 입력 1 + 은닉 3 + 출력 1 = <b>다섯 층</b>, 총 파라미터 3,575."),
  ]),
  ('컴파일 (11-25)', [
   ("model.⟦compile⟧(⟦loss=⟧'⟦categorical_crossentropy⟧', ⟦optimizer=⟧'⟦adam⟧', ⟦metrics=⟧['accuracy'])",
    "손실은 categorical_crossentropy, 최적화는 adam, 성능 지표는 정확도로 모형을 컴파일해라.",
    "설계한 모형을 실제로 쓰려면 컴파일해 <b>실체화</b>. <code>loss</code> = 반복 학습 중 정답과 비교해 얼마나 틀렸는지, <code>optimizer</code> = 모형 최적화 방식, <code>metrics</code> = 성능 측정 지표."),
  ]),
  ('원핫 인코딩 (11-26)', [
   ("from sklearn.⟦preprocessing⟧ import ⟦LabelEncoder⟧\nfrom keras.utils import ⟦np_utils⟧\n\n#레이블을 학습 데이터 레이블 모형으로 변환하기\nencoder = LabelEncoder()\nencoder.fit(train_Y)\n\nonehot_train_Y = encoder.⟦transform⟧(train_Y)\ntrain_f_Y = np_utils.⟦to_categorical⟧(onehot_train_Y)\nonehot_test_Y = encoder.transform(test_Y)\ntest_f_Y = np_utils.to_categorical(onehot_test_Y)\n\nprint(test_f_Y)",
    "학습 레이블로 인코더 기준을 만들고, 학습·테스트 레이블을 0부터 번호로 바꾼 뒤 1과 0으로 된 원핫 배열로 바꿔라.",
    "등급 3~9 → 번호 0~6 → 7칸짜리 [0, 0, 1, 0, 0, 0, 0]. softmax로 각 등급이 참일 확률을 계산해 가장 높은 등급을 고르므로 레이블도 <b>1과 0만으로</b> 다시 구성. <b>학습 데이터로 fit</b>하고 같은 기준으로 테스트까지 변환 (테스트에만 없는 레이블이 있을 수 있어서). 지금 케라스는 np_utils 대신 <code>keras.utils.to_categorical</code>."),
  ]),
  ('학습 · 평가 (11-27, 11-28)', [
   ("model.fit(train_X, train_f_Y, ⟦epochs=⟧500, ⟦batch_size=⟧10)",
    "특성과 원핫 레이블로 데이터를 10개씩 묶어 전체를 500번 반복 학습해라.",
    "학습 4,547개 ÷ 10 = 한 epoch에 <b>455번</b> 갱신 (출력의 455/455). 마지막 학습 정확도 약 0.61."),
   ("model.⟦evaluate⟧(test_X, test_f_Y)",
    "테스트 특성과 원핫 레이블로 모형을 평가해라.",
    "출력 loss 1.2614 · accuracy <b>0.5492</b> (약 55%). 학습 때(약 61~64%)보다 낮고, 오래 학습했지만 <b>랜덤 포레스트(66%)보다 낮음</b>."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>층</th><th>역할 (교안)</th><th>이 모형</th></tr>
<tr><td><b>입력층</b> (Input layer)</td><td>학습 데이터를 입력받아 신경망에 전달</td><td><code>Dense(64, input_dim=11, activation='relu')</code></td></tr>
<tr><td><b>은닉층</b> (Hidden layer)</td><td>뉴런 간에 데이터가 전파되어 학습이 진행됨</td><td>32 → 16 → 8 (relu)</td></tr>
<tr><td><b>출력층</b> (Output layer)</td><td>레이블 값을 출력</td><td><code>Dense(7, activation='softmax')</code></td></tr>
</table></div>
<p><b>summary() 파라미터 수</b> = (입력 수 × 뉴런 수) + 뉴런 수(편향). 교안은 “Output Shape의 숫자는 각 층의 뉴런 개수, Param은 하이퍼파라미터의 개수”라고 적음.</p>
<div class="tbl"><table>
<tr><th>층</th><th>Output Shape</th><th>계산</th><th>Param #</th></tr>
<tr><td>dense</td><td>(None, 64)</td><td>11 × 64 + 64</td><td>768</td></tr>
<tr><td>dense_1</td><td>(None, 32)</td><td>64 × 32 + 32</td><td>2,080</td></tr>
<tr><td>dense_2</td><td>(None, 16)</td><td>32 × 16 + 16</td><td>528</td></tr>
<tr><td>dense_3</td><td>(None, 8)</td><td>16 × 8 + 8</td><td>136</td></tr>
<tr><td>dense_4</td><td>(None, 7)</td><td>8 × 7 + 7</td><td>63</td></tr>
<tr><td colspan="3"><b>Total</b></td><td><b>3,575</b></td></tr>
</table></div>
<p><b>원핫 인코딩 (One-hot encoding)</b>: 범주형 데이터를 더미 변수(1과 0)로 변환하는 기법. 1차원 레이블 → 클래스마다 1과 0으로 이루어진 7차원 데이터. 주의: 모든 레이블 정보를 포함하는 데이터로 인코딩 모형을 먼저 설정하고 나머지를 변환.</p>
''',
 sum=[
  ('<code>Sequential()</code>', '<code>model = Sequential()</code>', '신경망 틀'),
  ('<code>add(Dense())</code>', "<code>model.add(Dense(64, input_dim=11, activation='relu'))</code>", '층 연결 (첫 층만 input_dim)'),
  ("출력층", "<code>Dense(7, activation='softmax')</code>", '클래스 수 · softmax'),
  ('<code>summary()</code>', '<code>model.summary()</code>', '층 구조 · 파라미터'),
  ('<code>compile()</code>', "<code>compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])</code>", '실체화'),
  ('<code>LabelEncoder</code> → <code>to_categorical</code>', '<code>np_utils.to_categorical(encoder.transform(train_Y))</code>', '원핫 인코딩'),
  ('<code>fit(epochs=, batch_size=)</code>', '<code>model.fit(train_X, train_f_Y, epochs=500, batch_size=10)</code>', '학습'),
  ('<code>evaluate()</code>', '<code>model.evaluate(test_X, test_f_Y)</code>', '[loss, accuracy]'),
 ]))

CHAPTERS.append(dict(
 id='c10', short='Ch11 LAB', qtitle='심장질환 데이터 (LAB 2 · 3)',
 title='Ch11 LAB 2 · 3 · 심장질환 데이터 구성과 분류',
 tag='LAB · 결측치 처리', nb='11 인공지능 데이터 분석-LAB 2&3.ipynb',
 scope='UCI 심장질환 데이터(머리줄 없음)를 열 이름을 붙여 읽고, <code>?</code>를 NaN으로 바꿔 지운 뒤 7:3 분할(LAB-2) → 레이블 분포·히트맵 확인 후 랜덤 포레스트로 분류(LAB-3, 56.7%)합니다.',
 libs=[('<code>import pandas as pd</code> · <code>import numpy as np</code>', '읽기 · 결측치', "<code>read_csv(names=)</code> <code>replace('?', np.nan)</code> <code>dropna</code>"),
       ('<code>from sklearn.model_selection import train_test_split</code>', '분할', '<code>stratify</code>'),
       ('<code>import matplotlib.pyplot as plt</code> · <code>import seaborn as sns</code>', '분포 · 상관', '<code>plt.hist(bins=4)</code> <code>sns.heatmap</code>'),
       ('<code>RandomForestClassifier</code> · <code>metrics</code>', '분류 · 평가', '<code>n_estimators=100</code>')],
 steps=[
  ('LAB-2 · 데이터 읽기', [
   ("import pandas as pd\n\ncol_Names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach',\\\n             'exang', 'oldpeak', 'slope', 'ca', 'thal', 'label']\ndf_heart = pd.read_csv('http://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data',\\\n                       ⟦names=⟧col_Names)\ndf_heart",
    "열 이름 14개를 col_Names에 담고, UCI 심장질환 데이터를 그 열 이름으로 읽어라.",
    "원본 파일에 <b>머리줄(열 이름)이 없어서</b> <code>names=</code>로 붙임. 특성 13 + label."),
  ]),
  ('LAB-2 · 결측치 지우기', [
   ("import numpy as np\n\ndf_heart.⟦replace⟧('?', np.⟦nan⟧, ⟦inplace=⟧True)\ndf_heart=df_heart.⟦dropna⟧()\ndf_heart",
    "표의 '?'를 모두 NaN으로 바꾸고(원본에 바로), NaN이 있는 행을 지워라.",
    "<code>dropna()</code>는 NaN만 지우므로 <b>‘?’까지 NaN으로 교체</b>한 뒤 한꺼번에 삭제. 303행 → 297행."),
  ]),
  ('LAB-2 · 학습 / 테스트 분할', [
   ("from sklearn.model_selection import train_test_split\n\ntrain, test = train_test_split(df_heart, test_size=0.3, random_state=0, \\\n                               stratify=df_heart['label'])\ntrain_X = train[train.columns[:13]]\ntrain_Y = train[train.columns[13:]]\ntest_X = test[test.columns[:13]]\ntest_Y = test[test.columns[13:]]",
    "label 비율을 유지해 학습 70%, 테스트 30%로 나누고 앞 13열은 특성, 나머지는 레이블로 나눠라.",
    "11-3과 같은 모양. 특성 13개."),
  ]),
  ('LAB-3 · 분포와 상관관계', [
   ("import matplotlib.pyplot as plt\nplt.⟦hist⟧(df_heart.label, ⟦bins=⟧4)",
    "label 열을 구간 4개 히스토그램으로 그려라.",
    "<code>plt.hist</code>는 값을 받아 <b>알아서 구간별 개수</b>를 세서 그림 (Ch12에서는 Counter로 직접 셌음). 0(질환 없음)이 가장 많음."),
   ("import seaborn as sns\nax = sns.heatmap(df_heart.corr(), annot=True, annot_kws={\"size\":6})\nplt.show()",
    "특성 간 상관관계와 레이블과의 관계를 히트맵으로 확인해라.",
    "11-15와 같은 코드 (데이터만 다름)."),
  ]),
  ('LAB-3 · 랜덤 포레스트 분류', [
   ("from sklearn.ensemble import RandomForestClassifier\nfrom sklearn import metrics\n\nmodel = RandomForestClassifier(n_estimators=100)\nmodel.fit(train_X, train_Y)\npred_RF = model.predict(test_X)\n\nprint('랜덤 포레스트 알고리즘 예측 정확도:', metrics.accuracy_score(pred_RF, test_Y))",
    "트리 100개 랜덤 포레스트로 학습·테스트하고 정확도를 출력해라.",
    "출력 <b>0.567</b>. 데이터가 297개로 적고 정도(0~3)까지 맞혀야 해서 낮음."),
  ]),
 ],
 concept=r'''
<div class="tbl"><table>
<tr><th>항목</th><th>내용 (교안)</th></tr>
<tr><td>문제</td><td>심장질환은 빠른 진단과 치료가 중요 → 기계학습으로 신체 데이터를 보고 심장질환 발생 예측</td></tr>
<tr><td>열</td><td>age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal + <b>label</b></td></tr>
<tr><td>label</td><td>범주형, 0부터 3까지 정수. <b>0 질환 없음 · 1 경증 · 2 중등도 · 3 중증</b> 심장질환 보유</td></tr>
<tr><td>LAB-2 순서</td><td>① 열 이름 리스트 → CSV 읽기 ② <code>?</code> → NaN → <code>dropna()</code> ③ 70% / 30% 분할</td></tr>
<tr><td>LAB-3 순서</td><td>① 레이블 분포 히스토그램 ② 특성 히트맵 ③ 랜덤 포레스트 (트리 100) 학습·테스트</td></tr>
</table></div>
''',
 sum=[
  ('<code>read_csv(names=)</code>', '<code>pd.read_csv(url, names=col_Names)</code>', '머리줄 없는 파일에 열 이름'),
  ("<code>replace('?', np.nan, inplace=True)</code>", "<code>df.replace('?', np.nan, inplace=True)</code>", '? → 결측치'),
  ('<code>dropna()</code>', '<code>df=df.dropna()</code>', '결측치 행 삭제'),
  ('<code>plt.hist(bins=)</code>', '<code>plt.hist(df.label, bins=4)</code>', '히스토그램'),
 ]))

# 11장 개념 섹션은 Ch11-2① 앞에 끼워 넣음
CHAPTERS[5]['before'] = AI_HTML
