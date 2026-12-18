# DEUEXAM

기말고사 대비 Jekyll 사이트 (GitHub Pages). 과목별로 **이론** / **문제** 메뉴가 있습니다. 중간고사판([deug3middleexam](https://github.com/hamsterganggang/deug3middleexam))과 같은 구조입니다.

## 구조

```
_config.yml              baseurl = /deu-exam  →  https://enrkwk.github.io/deu-exam/
_data/subjects.yml       과목 목록 (상단 과목 탭, 홈 카드)
_data/ml/quiz.json       머신러닝 문제 (객관식 + 계산 문제, type: qa)
_layouts/                공통 헤더 · 이론 · 문제 레이아웃
_includes/ml/fig/        머신러닝 이론 그림 (SVG)
assets/css, assets/js    스타일 · 문제 엔진(qa.js, blank.js) · 이론 보기 필터(lens.js)
ml/theory.html           머신러닝 이론 1~7장 겹치는 것 + 8~16장 (교수님 시험 안내 기준 ★ 출제 / 출제 예상 / 용어 이해 · 참고 설명과 몰라도 되는 내용은 뺌) → /ml/theory/
ml/quiz.html             머신러닝 객관식 예상 문제 + 계산 문제 → /ml/quiz/
_data/bigdata/quiz.json  빅데이터 코드 빈칸 문제 (build_bigdata.py가 생성)
bigdata/theory.html      빅데이터 예제 해석: Ch11 인공지능 분석 → Ch12 데이터 시각화, 코드 줄마다 위에 # 해석 주석 (build_bigdata.py가 생성) → /bigdata/theory/
bigdata/quiz.html        빅데이터 코드 빈칸 문제 → /bigdata/quiz/
scripts/                 빅데이터 페이지 생성 스크립트 (build_bigdata.py · bigdata_content.py 코드 · bigdata_study.py 줄별 해석/문제 상황) · 사이트 빌드에서는 제외
3_2/MachineLearning/     머신러닝 강의 대본 원문 (Chapter9~16.txt) · 교안 chap01~16.pptx(저작권 때문에 git 제외) · 빌드 제외
3_2/BigData/             빅데이터 강의 노트북·자료 · 빌드 제외 (교안 PDF는 저작권 때문에 git에 올리지 않음)
```

## 표시 기준 (머신러닝)

교수님 기말 시험 안내(이론 페이지 맨 위 "원문 보기")와 `3_2/MachineLearning/` 강의 대본·교안을 근거로 했습니다. 시험: 27문항, 8장부터 중심, 1~7장은 2~3문제 겹침, 중간보다 어려움.

- ★ 출제: 교수님 시험 안내에서 짚은 것, 또는 강의에서 "시험 나올 수 있으니까 · 알아두십시오"라고 직접 말한 것
- 출제 예상: 강의에서 설명·강조했거나 숫자를 짚어 준 예제
- 참고 설명 · 강의 인용 · "몰라도 되는 것"과, 시험 안내와 관계없는 데이터 개수 · 코드 세부는 2026-12-18에 모두 뺌
- 7·8장은 중간고사 사이트(deug3middleexam)의 정리와 그림을 옮겨 옴

## 빅데이터 고치는 법

`bigdata/theory.html`과 `_data/bigdata/quiz.json`은 직접 고치지 말고 `scripts/bigdata_content.py`(예제 코드 · 빈칸 · 포인트)와 `scripts/bigdata_study.py`(코드 줄별 해석 · 문제의 상황/요구사항)를 고친 뒤 다시 만듭니다. 해석이 없는 코드 줄이 있으면 빌드가 멈춥니다. 코드 안의 `⟦단어⟧`(또는 `⟦단어|문법카드키⟧`)가 이론의 형광 표시이자 문제의 빈칸입니다.

```
python scripts/build_bigdata.py
```

## 내용 추가하는 법

1. 이론: `<과목>/theory.html` 본문에 HTML을 넣습니다 (`section > h2`, `.card > h3`가 목차가 됨).
2. 문제: `_data/<과목>/quiz.json`
   - 코드 빈칸: `answers: { "번호": ["정답", ...] }`, `sections: [{ id, title, items: [{ desc, code }] }]` — `code` 안의 `[[n]]`이 빈칸
   - 객관식/계산: `"type": "qa"`, `items: [{ q, choices, answer, a }]` 또는 `[{ q, fields: [{l, v}], steps }]`

## 로컬 실행

```
bundle install
bundle exec jekyll serve
# http://localhost:4000/deu-exam/
```
