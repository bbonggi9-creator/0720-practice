import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.set_page_config(page_title="시각화 비교 예시", page_icon="📊", layout="wide")

st.title("데이터 시각화 라이브러리 비교 예시")
st.write("아래 예시는 matplotlib, seaborn, plotly를 각각 사용해 같은 데이터를 시각화한 비교용 예시입니다.")

sample_df = pd.DataFrame(
    {
        "항목": ["교육", "AI", "협업", "실행력"],
        "점수": [88, 92, 85, 95],
    }
)

st.subheader("공통 데이터")
st.dataframe(sample_df, use_container_width=True)

st.markdown("---")
st.subheader("라이브러리별 비교")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("### matplotlib")
    st.write("matplotlib는 기본적인 바 차트와 세밀한 스타일 조정에 익숙합니다.")
    fig, ax = plt.subplots(figsize=(5, 3.2))
    ax.bar(sample_df["항목"], sample_df["점수"], color="#2563eb")
    ax.set_title("matplotlib: 항목별 점수 비교")
    ax.set_ylabel("점수")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    st.pyplot(fig)
    st.caption("기본 구조를 명확하게 보여주는 데 적합합니다.")

with col2:
    st.markdown("### seaborn")
    st.write("seaborn은 통계적 시각화와 깔끔한 분위기를 표현하기 좋습니다.")
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(5, 3.2))
    sns.barplot(data=sample_df, x="항목", y="점수", palette="pastel", ax=ax)
    ax.set_title("seaborn: 항목별 점수 비교")
    ax.set_ylabel("점수")
    ax.set_ylim(0, 100)
    st.pyplot(fig)
    st.caption("통계적 느낌의 그래프를 자연스럽게 그릴 수 있습니다.")

with col3:
    st.markdown("### plotly")
    st.write("plotly는 인터랙티브한 대시보드에 잘 어울립니다.")
    fig = px.bar(
        sample_df,
        x="항목",
        y="점수",
        color="항목",
        title="plotly: 항목별 점수 비교",
        text="점수",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, yaxis_range=[0, 100])
    st.plotly_chart(fig, use_container_width=True)
    st.caption("마우스로 확대 및 호버 확인이 가능합니다.")

st.markdown("---")
st.subheader("한눈에 보는 비교")

st.write("- matplotlib: 구조가 명확하고 커스터마이징이 쉽습니다.")
st.write("- seaborn: 통계적이고 깔끔한 스타일로 빠르게 시각화할 수 있습니다.")
st.write("- plotly: 인터랙티브 기능이 있어 대시보드와 함께 쓰기 좋습니다.")
