from pydantic import BaseModel, Field


class PredictionInput(BaseModel):
    AT: float = Field(..., ge=1.81, le=37.11, description="Ambient temperature (°C)")
    V: float = Field(..., ge=25.36, le=81.56, description="Vacuum (cm Hg)")
    AP: float = Field(..., ge=992.89, le=1033.30, description="Atmospheric pressure (mbar)")
    RH: float = Field(..., ge=25.56, le=100.16, description="Relative humidity (%)")


class PredictionOutput(BaseModel):
    prediction: float = Field(..., description="Predicted net electrical output (MW)")
    lower: float = Field(..., description="5th percentile of tree predictions (MW)")
    upper: float = Field(..., description="95th percentile of tree predictions (MW)")
