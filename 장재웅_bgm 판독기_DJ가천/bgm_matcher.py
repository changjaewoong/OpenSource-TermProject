import re

# 감정별 BGM 큐레이션 데이터베이스 (Custom 매핑 테이블)
BGM_DATABASE = {
    "기쁨": {
        "mood_title": "☀️ 햇살 가득한 산책길 & 기분 좋은 설렘",
        "genre": "어쿠스틱 팝 (Acoustic Pop) / 청량한 인디 밴드",
        "bpm": "115 ~ 128 BPM (경쾌하고 리드미컬한 템포)",
        "tracks": "1. 잔나비 - 주저하는 연인들을 위해\n2. 10CM - 폰서트\n3. Lauv - I Like Me Better",
        "comment": "오늘의 반짝이는 기분을 더 오래 간직할 수 있도록 경쾌한 어쿠스틱 사운드를 골라봤어요!"
    },
    "슬픔": {
        "mood_title": "🌧️ 비 오는 창가 & 조용한 새벽 감성",
        "genre": "로파이 피아노 (Lo-fi Piano) / 잔잔한 발라드",
        "bpm": "60 ~ 75 BPM (차분하고 느린 호흡의 템포)",
        "tracks": "1. 백예린 - Square (2017)\n2. 아이유 - 밤편지\n3. 이루마 - River Flows in You",
        "comment": "마음이 무거운 날엔 억지로 밝아지려 하지 않아도 괜찮아요. 잔잔한 피아노 선율에 감정을 기대보세요."
    },
    "분노": {
        "mood_title": "⚡ 답답함을 날려버리는 스트레스 해소 비트",
        "genre": "얼터너티브 록 (Alternative Rock) / 강렬한 힙합 비트",
        "bpm": "135 ~ 155 BPM (에너지를 발산하는 빠른 템포)",
        "tracks": "1. DAY6 - Shoot Me\n2. Imagine Dragons - Believer\n3. 윤하 - 사건의 지평선",
        "comment": "쌓인 스트레스를 시원하게 털어낼 수 있도록 타격감 있는 밴드 사운드를 추천합니다!"
    },
    "불안": {
        "mood_title": "🌿 복잡한 머릿속을 비워주는 명상 & 힐링",
        "genre": "앰비언트 (Ambient) / 재즈 로파이 (Jazz Lo-fi)",
        "bpm": "70 ~ 85 BPM (심박수를 안정시키는 편안한 템포)",
        "tracks": "1. Chet Baker - Almost Blue\n2. Max Richter - On The Nature Of Daylight\n3. 스탠딩 에그 - 오래된 노래",
        "comment": "걱정이 꼬리를 무는 밤이네요. 따뜻한 재즈 선율과 함께 깊게 숨을 들이마셔 보세요."
    },
    "당황": {
        "mood_title": "🌀 어수선한 마음을 정리하는 리프레시 재즈",
        "genre": "보사노바 (Bossa Nova) / 칠아웃 (Chill-out)",
        "bpm": "90 ~ 105 BPM (부드럽게 기분을 전환해 주는 템포)",
        "tracks": "1. Astrud Gilberto - The Girl From Ipanema\n2. 크러쉬 - 가끔\n3. Norah Jones - Don't Know Why",
        "comment": "예상치 못한 일로 놀랐다면, 부드러운 보사노바 리듬으로 잠깐 숨을 돌려보세요."
    },
    "상처": {
        "mood_title": "🩹 지친 마음을 다독여주는 따뜻한 위로",
        "genre": "포크 어쿠스틱 (Folk Acoustic) / OST 연주곡",
        "bpm": "65 ~ 80 BPM (포근하게 감싸 안아주는 템포)",
        "tracks": "1. 곽진언 - 자랑\n2. 이하이 - 한숨\n3. 히사이시 조 - Summer",
        "comment": "오늘 하루 정말 고생 많았어요. 이 음악이 당신의 지친 마음에 작은 온기가 되기를 바랍니다."
    }
}

def preprocess_diary(text: str) -> str:
    """일기 텍스트의 불필요한 공백과 특수문자를 정리하는 전처리 함수"""
    if not text:
        return ""
    return re.sub(r'\s+', ' ', text).strip()

def match_bgm_by_emotion(emotion_results: list) -> tuple:
    """
    Huggingface 감정 분석 결과 리스트를 받아
    1) 감정 분포 요약 텍스트와 2) 최적의 BGM 추천 카드를 반환하는 Custom 매칭 함수
    """
    # 상위 3개 감정 확률 시각화 텍스트 생성
    score_lines = []
    for item in emotion_results[:3]:
        label = item['label']
        pct = round(item['score'] * 100, 1)
        bar = "█" * int(pct // 10) + "░" * (10 - int(pct // 10))
        score_lines.append(f"• {label}: {bar} ({pct}%)")
    emotion_summary = "\n".join(score_lines)

    # 가장 높은 점수의 대표 감정 추출
    top_emotion = emotion_results[0]['label']
    top_score = round(emotion_results[0]['score'] * 100, 1)

    # 매칭 데이터베이스에서 BGM 정보 가져오기 (예외 시 '불안' 기본값 사용)
    bgm = BGM_DATABASE.get(top_emotion, BGM_DATABASE["불안"])

    recommendation_card = (
        f"🎭 핵심 감지 감정: [{top_emotion}] (일치도 {top_score}%)\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🎧 추천 무드: {bgm['mood_title']}\n"
        f"🎼 추천 장르: {bgm['genre']}\n"
        f"⏱️ 추천 BPM: {bgm['bpm']}\n\n"
        f"💿 오늘의 추천 플레이리스트:\n{bgm['tracks']}\n\n"
        f"💌 AI DJ의 한마디:\n\"{bgm['comment']}\""
    )

    return emotion_summary, recommendation_card