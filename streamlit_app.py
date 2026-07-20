import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title='자기소개 페이지',
    page_icon=':wave:',
    layout='wide',
)

st.title('안녕하세요! 저는 김현기입니다')
st.subheader('Streamlit으로 만든 한글 자기소개 페이지')
st.write(
    '이 페이지는 나를 다양하게 소개하기 위해 준비되었습니다. '
    '텍스트, 테이블, 차트, 컬럼, 인터랙티브 위젯을 활용하여 나를 보여줍니다.'
)

st.markdown(
    """
    <div style='border: 2px solid #7f8c8d; border-radius:16px; padding:18px; background:#f4f7fb; margin-bottom:24px;'>
        <h3 style='margin-top:0; color:#2c3e50;'>섹션을 클릭하여 나의 소개를 확인하세요</h3>
        <p style='margin:0; color:#34495e;'>각 섹션은 네모 박스와 색상으로 구분되어 있습니다.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 사이드바 소개
st.sidebar.title('간단한 정보')
st.sidebar.markdown(
    '### 기본 정보\n'
    '- 이름: 김현기\n'
    '- 직무: 체육교사\n'
    '- 관심사: ai 활용 수업 설계\n'
    '- 목표: 학생에게 의미 있는 있는 ai 활용 수업을 만드는 것'
)

# -----------------------------------------------------------------------------
# 주요 소개
st.markdown(
    """
    <div style='border: 2px solid #2d6cdf; border-radius:20px; padding:20px; background:#eef6ff;'>
        <h2 style='margin-top:0; color:#1f3c88;'>나를 소개합니다</h2>
    </div>
    """,
    unsafe_allow_html=True,
)

intro_col, intro_img = st.columns([2, 1])
with intro_col:
    st.markdown('#### 나는 어떤 사람인가요?')
    st.write(
        '저는 웹 애플리케이션을 체육교과에 적용해보기 위해 공부 중인 교사입니다. '
        '다양하고 실용적인 수업 설계와 AI를 활용한 평가 계획 수립에 가치를 두고 있습니다.'
    )
    st.markdown('#### 주요 강점')
    st.markdown(
        '- 배우려는 열정적인 자세\n'
        '- 창의적인 수업 설계\n'
        '- 협업과 문서화에 대한 강한 태도\n'
        '- 새로운 기술을 빠르게 학습하고 적용'
    )

with intro_img:
    st.image(
        '5d64dccf-62a1-42ab-934d-00fb08abb757.jpg',
        caption='AI를 사용하는 체육교사',
        use_column_width=True,
    )
    st.markdown('**AI를 활용한 체육수업을 상상하며 제작된 이미지**')

# -----------------------------------------------------------------------------
# 가치와 성격
st.markdown(
    """
    <div style='border: 2px solid #27ae60; border-radius:20px; padding:20px; background:#eaf8ef; margin-top:24px;'>
        <h2 style='margin-top:0; color:#1b5e35;'>나의 가치</h2>
        <div style='display:flex; gap:16px; flex-wrap:wrap;'>
            <div style='flex:1; min-width:260px;'>
                <div style='padding:16px; background:#ffffff; border-radius:16px; border:1px solid #c8e6c9;'>
                    <h3 style='margin-top:0; color:#1b5e35;'>주요 가치</h3>
                    <p>사용자 중심</p>
                </div>
                <div style='padding:16px; background:#ffffff; border-radius:16px; border:1px solid #c8e6c9; margin-top:12px;'>
                    <h3 style='margin-top:0; color:#1b5e35;'>협업 태도</h3>
                    <p>적극적</p>
                </div>
            </div>
            <div style='flex:1; min-width:260px;'>
                <div style='padding:16px; background:#ffffff; border-radius:16px; border:1px solid #c8e6c9;'>
                    <h3 style='margin-top:0; color:#1b5e35;'>학습 태도</h3>
                    <p>지속 성장</p>
                </div>
                <div style='padding:16px; background:#ffffff; border-radius:16px; border:1px solid #c8e6c9; margin-top:12px;'>
                    <h3 style='margin-top:0; color:#1b5e35;'>문서화</h3>
                    <p>명확함</p>
                </div>
            </div>
        </div>
        <p style='color:#2e7d32; margin-top:18px;'>나는 데이터를 단순히 분석하는 것을 넘어, 결과를 쉽게 이해할 수 있도록 만드는 것을 중요하게 생각합니다. 기술과 협업을 통해 실질적인 변화를 만드는 것이 나의 목표입니다.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 인터랙티브 요소
st.markdown(
    """
    <div style='border: 2px solid #9b59b6; border-radius:20px; padding:20px; background:#f5eef8; margin-top:24px;'>
        <h2 style='margin-top:0; color:#6c3483;'>나에게 질문해보세요</h2>
        <p style='color:#5b2c6f;'>궁금한 점을 입력하면 소개 내용을 바탕으로 답변을 보여드립니다.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader('나에게 질문해보세요')
question = st.text_input('궁금한 점을 입력해보세요', '저의 강점은 무엇인가요?')
if question:
    st.write('질문:', question)
    st.write(
        '답변: 이 페이지에서는 사용자 중심의 시각화와 협업을 중요하게 생각하는 사람이라는 점을 '
        '강조하고 싶습니다. 데이터를 쉽게 이해할 수 있도록 전달하고, 새로운 기술을 빠르게 학습하며 적용하는 태도를 갖고 있습니다.'
    )

st.write('### 오늘의 상태')
focus = st.slider('오늘의 집중도', 0, 100, 80)
st.progress(focus)
st.write(f'현재 집중도: {focus}%')

st.success('감사합니다! 이 페이지는 나를 소개하기 위한 예시 페이지입니다.')
