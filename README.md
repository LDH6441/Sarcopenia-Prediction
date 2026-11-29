# 설문 정보를 활용한 머신러닝 기반 근감소증 예측

## 1. 프로젝트 소개

2024년 국민건강영양조사 데이터를 활용하여 신체계측 없이 설문 정보만으로 근감소증을 예측할 수 있는지
알아보는 머신러닝 프로젝트이다.
이진 분류 문제로 정의하고, 로지스틱 회귀와 랜덤 포레스트의 성능을 비교하고, 최종적으로 선정한 모델을 활용하여 FastAPI와 Streamlit 기반의 웹 응용 프로그램을 구현하였다.

## 2. 사용 데이터

- 출처: 질병관리청 국민건강영양조사
- 데이터: 2024년 기본 원시자료 (hn24_all.sas7bdat)
- 분석 대상: 65세 이상 1,166명
- 예측 대상: 근감소증 해당 여부 (GS_SP_DXA)
- 다운로드: https://knhanes.kdca.go.kr

## 3. 개발 환경

- Python 3.11.7
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- FastAPI
- Uvicorn
- Streamlit
- Requests

## 4. 파일 구성

| 파일명            | 설명                              |
| ----------------- | --------------------------------- |
| sarcopenia.ipynb  | 데이터 분석, 모델 학습 및 평가    |
| sarcopenia.joblib | 최종 학습 모델 및 분류 임계값     |
| api.py            | FastAPI 기반 예측 API             |
| app.py            | Streamlit 기반 설문 응용 프로그램 |
| requirements.txt  | 실행에 필요한 라이브러리          |
| README.md         | 프로젝트 설명 및 실행 방법        |

## 5. 실행 방법

### 라이브러리 설치

```bash
python -m pip install -r requirements.txt
```

### 모델 학습

- 2024년 국민건강영양조사 원시자료 다운로드
- 원시자료를 프로젝트 폴더에 저장
- sarcopenia.ipynb 실행

### 응용 프로그램 실행

터미널 1 (FastAPI)

```bash
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```

터미널 2 (Streamlit)

```bash
python -m streamlit run app.py
```

접속 주소: http://localhost:8501

※ 저장된 모델을 사용하므로 응용 프로그램 실행 시
원시자료 및 모델 재학습은 필요하지 않다.

## 6. 주의 사항

연구 및 학습 목적으로 구현되었으며, 실제 의료에는 활용할 수 없다.

원시자료는 자료 이용 준수사항을 고려하여
GitHub에 포함하지 않았으며, 공식 홈페이지에서
직접 다운로드할 수 있다.
