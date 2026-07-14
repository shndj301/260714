import streamlit as st

st.set_page_config(page_title="MBTI 직업 & 포켓몬 추천", page_icon="✨", layout="centered")

# MBTI별 직업 + 포켓몬(도감번호) + 추천 이유
mbti_data = {
    "INTJ": {
        "job": "전략 컨설턴트",
        "reason": "치밀한 계획과 장기적인 통찰력으로 최적의 해법을 설계하는 유형이에요.",
        "pokemon": "윤겔라 (Alakazam)",
        "pokemon_id": 65,
        "pokemon_reason": "뛰어난 지능과 계산 능력으로 전투를 설계하는 모습이 전략가와 닮았어요.",
    },
    "INTP": {
        "job": "연구원 / 데이터 사이언티스트",
        "reason": "논리적 분석과 호기심을 바탕으로 새로운 이론을 탐구하는 데 강점이 있어요.",
        "pokemon": "폴리곤 (Porygon)",
        "pokemon_id": 137,
        "pokemon_reason": "데이터로 만들어진 존재로, 분석적이고 실험적인 INTP의 이미지와 잘 맞아요.",
    },
    "ENTJ": {
        "job": "경영자 / CEO",
        "reason": "카리스마와 추진력으로 조직을 이끄는 타고난 리더예요.",
        "pokemon": "리자몽 (Charizard)",
        "pokemon_id": 6,
        "pokemon_reason": "강력한 존재감과 압도적인 카리스마로 무리를 이끄는 모습이 리더십과 어울려요.",
    },
    "ENTP": {
        "job": "스타트업 창업가",
        "reason": "새로운 아이디어를 즐기고 변화를 두려워하지 않는 혁신가예요.",
        "pokemon": "로토무 (Rotom)",
        "pokemon_id": 479,
        "pokemon_reason": "다양한 형태로 변신하며 기발한 발상을 즐기는 모습이 ENTP와 닮았어요.",
    },
    "INFJ": {
        "job": "심리상담가",
        "reason": "깊은 통찰력과 공감 능력으로 타인의 내면을 이해하는 데 탁월해요.",
        "pokemon": "가디안 (Gardevoir)",
        "pokemon_id": 282,
        "pokemon_reason": "트레이너의 마음을 읽고 조용히 지켜주는 신비로운 이미지가 INFJ와 잘 맞아요.",
    },
    "INFP": {
        "job": "작가 / 예술가",
        "reason": "풍부한 상상력과 진정성으로 자신만의 세계를 표현하는 유형이에요.",
        "pokemon": "이브이 (Eevee)",
        "pokemon_id": 133,
        "pokemon_reason": "무한한 가능성을 품고 자신만의 길을 찾아가는 모습이 INFP의 잠재력과 닮았어요.",
    },
    "ENFJ": {
        "job": "교사 / 교육 리더",
        "reason": "따뜻한 카리스마로 사람들을 성장시키고 이끄는 데 재능이 있어요.",
        "pokemon": "루카리오 (Lucario)",
        "pokemon_id": 448,
        "pokemon_reason": "타인의 기운을 감지하고 이끄는 능력이 ENFJ의 리더십과 잘 어울려요.",
    },
    "ENFP": {
        "job": "콘텐츠 크리에이터",
        "reason": "넘치는 에너지와 창의력으로 사람들에게 영감을 주는 유형이에요.",
        "pokemon": "피카츄 (Pikachu)",
        "pokemon_id": 25,
        "pokemon_reason": "밝고 사랑스러운 에너지로 모두에게 사랑받는 모습이 ENFP와 닮았어요.",
    },
    "ISTJ": {
        "job": "회계사 / 공무원",
        "reason": "성실함과 꼼꼼함으로 원칙을 지키며 안정적으로 일을 수행해요.",
        "pokemon": "메탕그로스 (Metagross)",
        "pokemon_id": 376,
        "pokemon_reason": "정교한 계산 능력과 흔들림 없는 견고함이 ISTJ의 신뢰성과 잘 맞아요.",
    },
    "ISFJ": {
        "job": "간호사",
        "reason": "헌신적이고 세심하게 타인을 돌보는 데 강점을 가진 유형이에요.",
        "pokemon": "럭키 (Chansey)",
        "pokemon_id": 113,
        "pokemon_reason": "다정하게 남을 돌보는 성격이 ISFJ의 보살핌과 정확히 일치해요.",
    },
    "ESTJ": {
        "job": "경영 관리자",
        "reason": "체계적인 관리 능력과 실행력으로 조직을 효율적으로 운영해요.",
        "pokemon": "괴력몬 (Machamp)",
        "pokemon_id": 68,
        "pokemon_reason": "강한 실행력과 추진력으로 목표를 완수하는 모습이 ESTJ와 닮았어요.",
    },
    "ESFJ": {
        "job": "이벤트 플래너",
        "reason": "사교적이고 배려심 깊어 사람들을 챙기고 분위기를 이끄는 데 능해요.",
        "pokemon": "삐삐 (Clefairy)",
        "pokemon_id": 35,
        "pokemon_reason": "사랑스럽고 친화력 있는 매력이 사람들을 모으는 ESFJ와 잘 어울려요.",
    },
    "ISTP": {
        "job": "엔지니어",
        "reason": "논리적이고 손재주가 좋아 문제를 직접 해결하는 데 능숙해요.",
        "pokemon": "쌍검자루 (Scizor)",
        "pokemon_id": 212,
        "pokemon_reason": "정교하고 날카로운 실전형 특성이 ISTP의 실용적 문제해결력과 닮았어요.",
    },
    "ISFP": {
        "job": "디자이너",
        "reason": "섬세한 미적 감각과 자유로운 감성으로 창작 활동에 뛰어나요.",
        "pokemon": "샤미드 (Vaporeon)",
        "pokemon_id": 134,
        "pokemon_reason": "유연하고 부드러운 이미지가 ISFP의 감성적이고 예술적인 면과 잘 맞아요.",
    },
    "ESTP": {
        "job": "프로 스포츠 선수",
        "reason": "행동력과 순발력이 뛰어나 실전에서 강한 모습을 보이는 유형이에요.",
        "pokemon": "블레이범 (Blaziken)",
        "pokemon_id": 257,
        "pokemon_reason": "폭발적인 스피드와 파워로 승부를 즐기는 모습이 ESTP와 닮았어요.",
    },
    "ESFP": {
        "job": "배우 / 엔터테이너",
        "reason": "타고난 표현력과 사교성으로 무대 위에서 빛나는 유형이에요.",
        "pokemon": "푸린 (Jigglypuff)",
        "pokemon_id": 39,
        "pokemon_reason": "노래와 무대를 사랑하는 특성이 ESFP의 엔터테이너 기질과 딱 맞아요.",
    },
}

st.title("✨ MBTI 직업 & 포켓몬 추천기")
st.write("당신의 MBTI를 선택하면 어울리는 직업과 포켓몬을 추천해드려요!")

mbti_list = list(mbti_data.keys())
selected_mbti = st.selectbox("당신의 MBTI를 선택하세요", mbti_list)

if selected_mbti:
    data = mbti_data[selected_mbti]

    st.header(f"🔎 {selected_mbti} 결과")

    st.subheader("💼 추천 직업")
    st.markdown(f"**{data['job']}**")
    st.write(data["reason"])

    st.subheader("🐾 어울리는 포켓몬")
    st.markdown(f"**{data['pokemon']}**")
    st.write(data["pokemon_reason"])

    image_url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{data['pokemon_id']}.png"
    st.image(image_url, caption=data["pokemon"], width=300)

st.markdown("---")
st.caption("Made with Streamlit ⚡ | 이미지 출처: PokeAPI")
