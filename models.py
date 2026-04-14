from pydantic import Field,BaseModel
from typing import Optional,Annotated

class Patient(BaseModel):
    id: Annotated[Optional[int], Field(None, description="Auto-incremented ID of the patient")]
    name: Annotated[str, Field(..., description="Name of the patient", example="John Doe")]
    age: Annotated[int, Field(..., gt=0, description="Age of the patient", example=30)]
    gender: Annotated[str, Field(..., description="Gender of the patient", example="Male")]
    height: Annotated[Optional[float], Field(..., gt=0, description="Height of the patient in cm", example=175.5)]
    weight: Annotated[Optional[float], Field(..., gt=0, description="Weight of the patient in kg", example=70.2)]
    bmi: Annotated[Optional[float], Field(..., gt=0, description="BMI of the patient", example=22.9)]

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(None, description="Name of the patient", example="John Doe")]
    age: Annotated[Optional[int], Field(None, gt=0, description="Age of the patient", example=30)]
    gender: Annotated[Optional[str], Field(None, description="Gender of the patient", example="Male")]
    height: Annotated[Optional[float], Field(None, gt=0, description="Height of the patient in cm", example=175.5)]
    weight: Annotated[Optional[float], Field(None, gt=0, description="Weight of the patient in kg", example=70.2)]
    bmi: Annotated[Optional[float], Field(None, gt=0, description="BMI of the patient", example=22.9)]