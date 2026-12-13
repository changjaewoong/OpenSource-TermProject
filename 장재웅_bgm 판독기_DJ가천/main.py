import gradio as gr
from transformers import pipeline
from bgm_matcher import preprocess_diary, match_bgm_by_emotion

# 한국어 다중 감정 분석 모델 로드 (기쁨, 슬픔, 분노, 불안, 당황, 상처 등 분류)
MODEL_NAME = "nlp04/korean_sentiment_analysis_kcelectra"
emotion_classifier = pipeline("text-classification", model=MODEL_NAME, top_k=None)

def analyze_diary_and_recommend_bgm(diary_text):
    cleaned = preprocess_diary(diary_text)
    if len(cleaned) < 5:
        return "⚠️ 분석할 일기나 글귀를 5자 이상 입력해 주세요.", ""

    # 모델 최대 토큰 길이에 맞춰 500자 내외로 슬라이싱 후 감정 추론
    results = emotion_classifier(cleaned[:500])[0]
    
    # Custom BGM 매칭 엔진 호출
    emotion_chart, bgm_card = match_bgm_by_emotion(results)
    return emotion_chart, bgm_card

# Gradio 웹 UI 구성 (예시 버튼 포함으로 시연 편의성 극대화)
demo = gr.Interface(
    fn=analyze_diary_and_recommend_bgm,
    inputs=gr.Textbox(
        lines=6,
        placeholder="오늘 있었던 일이나 지금 느끼는 감정을 자유롭게 적어보세요...",
        label="📖 오늘의 일기 / 감성 글귀 입력"
    ),
    outputs=[
        gr.Textbox(lines=4, label="📊 AI 감정 분석 분포 (Top 3)"),
        gr.Textbox(lines=12, label="🎵 맞춤형 BGM 무드 & 플레이리스트 처방전")
    ],
    title="🎵 감성 일기 BGM 무드 판독기 (AI Mood DJ)",
    description="일기장이나 짧은 글귀를 입력하면 AI가 글 속의 감정을 분석해 지금 딱 어울리는 음악 장르, BPM, 추천곡을 처방해 줍니다.",
    examples=[
        ["오늘 팀프로젝트 발표를 무사히 마쳤다! 팀원들이 다 같이 고생해서 좋은 결과가 나오니 날아갈 것처럼 기분이 좋다."],
        ["비가 추적추적 내리는 밤이다. 왠지 모르게 마음이 허전하고 옛날 생각도 나면서 조용히 혼자 있고 싶은 기분이다."],
        ["내일이 시험인데 아직도 범위를 다 못 봤다. 머릿속이 하얘지고 심장이 두근거려서 집중이 전혀 안 된다."]
    ]
)

if __name__ == "__main__":
    demo.launch()