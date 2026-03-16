import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

# Streamlit 주요 요소 데모
st.header("Streamlit 주요 요소 데모")

st.subheader("텍스트 관련 요소")
st.text("이것은 일반 텍스트입니다.")
st.markdown("**마크다운** _스타일링_ 지원!")
st.code("print('Hello, Streamlit!')", language="python")
st.latex(r"E=mc^2")

st.subheader("데이터 표시 요소")
import pandas as pd
import numpy as np
df = pd.DataFrame(
    np.random.randn(5, 3),
    columns=['A', 'B', 'C']
)
st.dataframe(df)
st.table(df.head(3))

st.subheader("차트 요소")
st.line_chart(df)
st.bar_chart(df)
st.area_chart(df)

st.subheader("입력 위젯")
name = st.text_input("이름을 입력하세요:")
age = st.number_input("나이", min_value=0, max_value=120, value=25)
agree = st.checkbox("동의합니다")
option = st.selectbox("좋아하는 색상", ["빨강", "파랑", "초록"])
st.button("버튼")

st.subheader("미디어 요소")
st.image(
    "https://static.streamlit.io/examples/cat.jpg",
    caption="고양이 이미지 예시",
    use_column_width=True
)
st.audio(
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
    format="audio/mp3"
)
st.video(
    "https://www.youtube.com/watch?v=JwSS70SZdyM"
)

st.subheader("상태 표시 및 진행 바")
st.success("성공 메시지 예시")
st.info("정보 메시지 예시")
st.warning("경고 메시지 예시")
st.error("에러 메시지 예시")
import time
with st.spinner("로딩 중..."):
    time.sleep(1)
st.progress(70)
