import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="근감소증 예측",
    page_icon="📋",
    layout="centered"
)
st.markdown("""
<style>
        [data-testid="stWidgetLabel"] p {
        font-size: 24px !important;
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("설문 기반 근감소증 예측")

st.write(
    "65세 이상을 대상으로 건강 및 일상생활 설문정보를 "
    "활용하여 근감소증 여부를 예측합니다."
)

st.info("본 설문은 연구용이며 의료 진단을 대체하지 않습니다.")

# LF-10 설문 문항
lf_questions = {
    "LQ_LF1": "팔걸이 없는 의자에서 일어나기",
    "LQ_LF2": "까치발로 서기",
    "LQ_LF3": "몸을 구부리거나 쭈그리고 앉거나 무릎 꿇기",
    "LQ_LF4": "400m 걷기",
    "LQ_LF5": "쉬지 않고 건물 한 층 올라가기",
    "LQ_LF6": "작은 물건을 집고 사용하기",
    "LQ_LF7": "5kg 정도의 물건 들기",
    "LQ_LF8": "목욕이나 샤워하기",
    "LQ_LF9": "대중교통수단 이용하기",
    "LQ_LF10": "사회활동에 참여하기"
}

lf_options = {
    0: "할 수 없다",
    1: "매우 어렵다",
    2: "어렵다",
    3: "약간 어렵다",
    4: "전혀 어렵지 않다"
}

data = {}

with st.form("survey_form"):

    st.header("1. 기본정보")

    col1, col2 = st.columns(2)

    with col1:
        data["age"] = st.selectbox(
            "나이",
            range(65, 81),
            format_func=lambda x: "80세 이상" if x == 80 else f"{x}세",
            index=None,
            placeholder="나이를 선택해 주세요"
        )

    with col2:
        data["sex"] = st.radio(
            "성별",
            [1, 2],
            format_func=lambda x: {1: "남성", 2: "여성"}[x],
            index=None
        )

    st.header("2. 노인생활기능척도 (LF-10)")

    st.write(
        "다른 사람의 도움이나 보조기 없이 혼자서 "
        "다음 동작을 수행하는 것이 얼마나 어렵습니까?"
    )

    for i, (key, question) in enumerate(lf_questions.items(), 1):
        data[key] = st.radio(
            f"{i}. {question}",
            list(lf_options.keys()),
            format_func=lambda x: lf_options[x],
            index=None,
            key=key,
            horizontal=True
        )

    st.header("3. 생활습관 및 건강상태")

    strength_options = {
        1: "하지 않음",
        2: "1일",
        3: "2일",
        4: "3일",
        5: "4일",
        6: "5일 이상"
    }

    data["BE5_1"] = st.selectbox(
        "최근 1주일간 근력운동 일수",
        list(strength_options.keys()),
        format_func=lambda x: strength_options[x],
        index=None,
        placeholder="선택해 주세요"
    )

    data["BE3_31"] = st.selectbox(
        "최근 1주일간 걷기 일수",
        range(1, 9),
        format_func=lambda x: f"{x - 1}일",
        index=None,
        placeholder="선택해 주세요"
    )

    weight_options = {
        1: "변화 없음 (3kg 미만 변화 포함)",
        2: "체중 감소",
        3: "체중 증가"
    }

    data["BO1_1"] = st.selectbox(
        "최근 1년간 체중 변화",
        list(weight_options.keys()),
        format_func=lambda x: weight_options[x],
        index=None,
        placeholder="선택해 주세요"
    )

    health_options = {
        1: "매우 좋음",
        2: "좋음",
        3: "보통",
        4: "나쁨",
        5: "매우 나쁨"
    }

    data["D_1_1"] = st.selectbox(
        "주관적 건강상태",
        list(health_options.keys()),
        format_func=lambda x: health_options[x],
        index=None,
        placeholder="선택해 주세요"
    )

    chewing_options = {
        1: "매우 불편함",
        2: "불편함",
        3: "그저 그러함",
        4: "불편하지 않음",
        5: "전혀 불편하지 않음"
    }

    data["BM7"] = st.selectbox(
        "치아, 틀니, 잇몸 등으로 인한 씹기 불편 정도",
        list(chewing_options.keys()),
        format_func=lambda x: chewing_options[x],
        index=None,
        placeholder="선택해 주세요"
    )

    submitted = st.form_submit_button("예측하기")


# API 호출 및 예측 결과 출력
if submitted:

    if any(value is None for value in data.values()):
        st.warning("모든 설문 문항에 응답해 주세요.")

    else:
        try:
            response = requests.post(
                API_URL,
                json=data,
                timeout=10
            )

            if response.status_code == 200:

                result = response.json()

                probability = result["probability"]
                prediction = result["prediction"]
                threshold = result["threshold"]

                st.divider()
                st.header("근감소증 예측 결과")

                # 분류 결과 출력
                if prediction == 1:
                    st.warning("근감소증 해당으로 예측됩니다.")

                    st.write(
                        "모델 예측 확률이 분류 임계값 이상이므로 "
                        "근감소증 해당으로 분류되었습니다."
                    )

                else:
                    st.info("근감소증 미해당으로 예측됩니다.")

                    st.write(
                        "모델 예측 확률이 분류 임계값 미만이므로 "
                        "근감소증 미해당으로 분류되었습니다."
                    )

                # 예측 확률 및 임계값 표시
                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "근감소증 해당 클래스 예측 확률",
                        f"{probability * 100:.2f}%"
                    )

                with col2:
                    st.metric(
                        "분류 임계값",
                        f"{threshold * 100:.2f}%"
                    )

                st.progress(float(probability))

                st.divider()

                st.subheader("결과 해석 및 주의사항")

                st.write(
                    "본 결과는 2024년 국민건강영양조사 데이터를 "
                    "학습한 랜덤 포레스트 모델의 예측 결과입니다."
                )

                st.caption(
                    "분류 임계값은 학습 데이터의 교차검증에서 "
                    "F2-score를 기준으로 선정하였습니다."
                )

                st.warning(
                    "본 모델은 오탐과 미검출 가능성이 있으며, "
                    "실제 근감소증 여부를 판단하거나 배제할 수 없습니다. "
                    "정확한 판단을 위해서는 의료기관의 평가가 필요합니다."
                )

            else:
                st.error(f"예측 요청 실패: {response.text}")

        except requests.exceptions.RequestException:
            st.error("API 서버에 연결할 수 없습니다.")