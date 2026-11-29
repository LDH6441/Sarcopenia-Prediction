from fastapi import FastAPI, HTTPException
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# 모델 파일 경로
MODEL_PATH = Path(__file__).resolve().parent / "sarcopenia.joblib"

# 저장된 모델 및 관련 정보 불러오기
model_bundle = joblib.load(MODEL_PATH)

model = model_bundle["model"]
features = model_bundle["features"]
special_codes = model_bundle["special_codes"]
threshold = float(model_bundle["threshold"])

# 모델 로드 확인
print("모델 불러오기 완료")
print("입력 변수 개수:", len(features))
print("입력 변수:", features)
print("적용 임계값:", threshold)

app = FastAPI(title="Sarcopenia Prediction API")

# 변수별 유효 입력 범위
valid_values = {
    "age": range(65, 81),
    "sex": [1, 2],
    **{f"LQ_LF{i}": range(0, 5) for i in range(1, 11)},
    "BE5_1": range(1, 7),
    "BE3_31": range(1, 9),
    "BO1_1": [1, 2, 3],
    "D_1_1": range(1, 6),
    "BM7": range(1, 6)
}


@app.post("/predict")
def predict(data: dict[str, int | float | None]):

    # 입력 변수 확인
    missing = [col for col in features if col not in data]
    extra = [col for col in data if col not in features]

    if missing or extra:
        raise HTTPException(
            status_code=400,
            detail={"missing": missing, "extra": extra}
        )

    # 입력값의 유효 범위 검증
    for col, allowed in valid_values.items():
        if data[col] not in allowed:
            raise HTTPException(
                status_code=400,
                detail=f"{col}: 허용되지 않는 입력값입니다."
            )

    # 입력 데이터를 학습 당시의 구조로 변환
    input_data = pd.DataFrame([data], columns=features)

    # 특수 응답코드를 결측값으로 변환
    input_data = input_data.replace(special_codes, np.nan)

    # 근감소증 양성 클래스의 예측 확률 계산
    positive_index = list(model.classes_).index(1)
    probability = float(
        model.predict_proba(input_data)[0][positive_index]
    )

    # F2-score를 기준으로 선정한 임계값 적용
    prediction = int(probability >= threshold)

    # 예측 결과 반환
    return {
        "prediction": prediction,
        "probability": probability,
        "threshold": threshold
    }