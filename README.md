# 🎵 감성 일기 BGM 무드 판독기 (AI Mood DJ)

## 1. 프로젝트 개요
사용자가 작성한 일기나 짧은 감성 글귀를 Huggingface의 한국어 감정 분석 모델(`nlp04/korean_sentiment_analysis_kcelectra`)로 분석하여 글에 담긴 복합 감정(기쁨, 슬픔, 분노, 불안, 당황, 상처)의 비율을 측정하고, 자체 설계한 큐레이션 엔진(`bgm_matcher.py`)을 통해 현재 감정에 가장 잘 어울리는 **음악 장르, BPM, 추천 플레이리스트 및 위로 코멘트**를 제공하는 웹 애플리케이션입니다.



## 2. 실행 화면 (Demo)
![실행 데모](./demo.png)
<img width="1842" height="812" alt="demo" src="https://github.com/user-attachments/assets/83ce5f64-7aff-40c6-8a61-07eb693e4180" />

## 3. 사용한 패키지 및 버전
- Python 3.10+
- `transformers==4.45.0`
- `torch`
- `gradio==4.44.0`
- `sentencepiece`

## 4. 설치 및 실행 방법
```bashs
# 1. 필수 패키지 설치
pip install -r requirements.txt

# 2. 프로그램 실행
python main.py
