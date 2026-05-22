from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schema import PredictionInput, PredictionOutput
from app.model import predict as _predict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionOutput)
def predict(body: PredictionInput) -> PredictionOutput:
    result = _predict(AT=body.AT, V=body.V, AP=body.AP, RH=body.RH)
    return PredictionOutput(
        prediction=round(result["prediction"], 2),
        lower=round(result["lower"], 2),
        upper=round(result["upper"], 2),
    )
