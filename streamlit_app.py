from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title='김현기 | AI 교육 혁신가', page_icon='🌱', layout='wide')

st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, var(--background-color) 0%, var(--secondary-background-color) 100%);
    }
    .stApp {
        color: var(--text-color);
    }
    .hero-card {
        background: linear-gradient(135deg, rgba(37,99,235,0.16), rgba(6,182,212,0.12));
        border: 1px solid rgba(59,130,246,0.22);
        border-radius: 24px;
        padding: 24px;
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.12);
        margin-bottom: 18px;
        color: #0f172a;
    }
    .hero-card h1 {
        color: #0f172a;
        margin-bottom: 8px;
    }
    .hero-card p {
        color: #334155;
        font-size: 1rem;
        line-height: 1.6;
    }
    .eyebrow {
        display: inline-block;
        padding: 6px 10px;
        border-radius: 999px;
        background: rgba(15, 23, 42, 0.08);
        color: #1d4ed8;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .chip-row {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 14px;
    }
    .chip {
        padding: 7px 12px;
        border-radius: 999px;
        background: rgba(255,255,255,0.85);
        border: 1px solid rgba(59,130,246,0.2);
        color: #1e3a8a;
        font-size: 0.9rem;
        font-weight: 600;
    }
    .info-card {
        background: rgba(255,255,255,0.9);
        border: 1px solid rgba(148,163,184,0.28);
        border-radius: 18px;
        padding: 16px;
        margin-bottom: 12px;
        backdrop-filter: blur(8px);
        color: #0f172a;
    }
    .section-title {
        color: #1d4ed8;
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 10px;
    }
    .stSidebar > div {
        background: rgba(248,250,252,0.95);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-card">
        <div class="eyebrow">Global Export Company Profile</div>
        <h1>안녕하세요. 교육과 기술을 연결하는 김현기입니다.</h1>
        <p>대형 수출 기업에서 인재를 소개하는 방식처럼, 제 역량은 문제 해결 능력, 협업, 실행력, 그리고 지속 가능한 성장 가능성 중심으로 정리했습니다.</p>
        <div class="chip-row">
            <span class="chip">AI 기반 교육 설계</span>
            <span class="chip">데이터 리터러시</span>
            <span class="chip">협업형 실행력</span>
            <span class="chip">지속적 성장</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown(
    """
    <div class="info-card">
        <div class="section-title">프로필 요약</div>
        <p><strong>이름</strong><br>김현기</p>
        <p><strong>직무</strong><br>체육교사 / AI 교육 혁신 실천가</p>
        <p><strong>핵심 목표</strong><br>학생과 조직이 더 나은 성과를 낼 수 있도록 교육과 기술을 연결하는 것</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("핵심 역량", "AI·데이터 활용", "High")
with col2:
    st.metric("협업 스타일", "프로젝트형", "Strong")
with col3:
    st.metric("실행 의지", "빠른 학습", "Consistent")

st.markdown('<div class="section-title">자기소개</div>', unsafe_allow_html=True)
intro_col, image_col = st.columns([2, 1])
with intro_col:
    st.write(
        "저는 교육 현장에서 학생 경험을 높이고, 수업의 질을 높이기 위해 AI와 디지털 도구를 적극적으로 탐구하는 인재입니다. "
        "단순히 기술을 사용하는 것을 넘어, 실제 수업과 운영에 적용 가능한 방식으로 설계하는 데 가치를 두고 있습니다."
    )
    st.write(
        "특히 저는 새로운 환경에서도 빠르게 적응하고, 팀과 협업하며, 결과를 명확하게 문서화하는 태도를 중요하게 생각합니다. "
        "이러한 역량은 교육 현장의 변화 속에서도 지속 가능한 성장을 만들 수 있다고 믿습니다."
    )

with image_col:
    image_path = Path(__file__).parent / "5d64dccf-62a1-42ab-934d-00fb08abb757.jpg"
    if image_path.exists():
        st.image(
            str(image_path),
            caption="AI와 교육을 연결하는 미래형 인재",
            width="stretch",
        )
    else:
        st.info("이미지를 불러올 수 없어 대체 안내를 표시합니다.")
    st.caption("미래형 교육 환경을 상상하며 만든 이미지입니다.")

st.markdown('<div class="section-title">핵심 강점</div>', unsafe_allow_html=True)
strength_col1, strength_col2, strength_col3 = st.columns(3)
with strength_col1:
    st.markdown(
        """
        <div class="info-card">
            <strong>문제 해결력</strong><br>
            복잡한 상황에서도 현실적인 개선안을 제안할 수 있습니다.
        </div>
        """,
        unsafe_allow_html=True,
    )
with strength_col2:
    st.markdown(
        """
        <div class="info-card">
            <strong>협업 능력</strong><br>
            서로 다른 관점을 조율하고 함께 실행해 나가는 데 강점이 있습니다.
        </div>
        """,
        unsafe_allow_html=True,
    )
with strength_col3:
    st.markdown(
        """
        <div class="info-card">
            <strong>지속 학습</strong><br>
            새로운 기술과 방향을 빠르게 익혀 실제 적용까지 이어갑니다.
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="section-title">역량 지표</div>', unsafe_allow_html=True)
skill_scores = np.array([94, 91, 89, 96])
skill_df = pd.DataFrame({'점수': skill_scores}, index=['협업', 'AI 활용', '문서화', '실행력'])
st.bar_chart(skill_df)

tab1, tab2, tab3 = st.tabs(["역량 요약", "데이터 인사이트", "질문 응답"])

with tab1:
    selected_topic = st.selectbox(
        "관심 분야를 선택하세요",
        ["AI 기반 수업 설계", "데이터 기반 의사결정", "협업과 실행력"],
    )
    if selected_topic == "AI 기반 수업 설계":
        st.write("학생 참여와 학습 효과를 높이기 위해 AI 도구를 교육 맥락에 맞게 적용하는 데 강점을 가지고 있습니다.")
    elif selected_topic == "데이터 기반 의사결정":
        st.write("수업과 운영의 방향을 데이터로 확인하고, 더 나은 선택을 만들 수 있는 사고방식을 갖추고 있습니다.")
    else:
        st.write("다양한 이해관계자와 협력하며 실행 가능한 결과를 만들어내는 태도를 중요하게 생각합니다.")

with tab2:
    gdp_df = pd.read_csv("data/gdp_data.csv", skipinitialspace=True)
    year_columns = [col for col in gdp_df.columns if col.isdigit()]
    numeric_columns = [col for col in year_columns if col]
    for col in numeric_columns:
        gdp_df[col] = pd.to_numeric(gdp_df[col], errors="coerce")
    countries = [c for c in gdp_df["Country Name"].tolist() if isinstance(c, str)]
    if "Korea, Rep." in countries:
        default_country = "Korea, Rep."
    else:
        default_country = countries[0]
    selected_country = st.selectbox("국가를 선택하세요", countries, index=countries.index(default_country))
    country_series = gdp_df.loc[gdp_df["Country Name"] == selected_country, numeric_columns].iloc[0].dropna()
    st.line_chart(country_series)
    st.caption("GDP 데이터 기반으로 국가별 경제 흐름을 간단히 확인할 수 있는 인사이트 섹션입니다.")

with tab3:
    question = st.text_input("궁금한 점을 입력해보세요", "제가 가장 강한 점은 무엇인가요?")
    if question:
        st.success(f"질문: {question}")
        st.write(
            "제 강점은 교육 현장에 기술을 연결하고, 실행 가능한 개선안을 제시하는 능력입니다. "
            "빠르게 배우고, 협업하며, 실제 결과로 이어지도록 설계하는 점이 큰 장점입니다."
        )

st.write("")
st.slider("현재 성장 집중도", 0, 100, 82)
st.progress(82)
st.success("지속 가능한 성장을 위해 끊임없이 배우고 실행하는 인재로 발전해 나가겠습니다.")
