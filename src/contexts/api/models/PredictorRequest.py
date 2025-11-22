from enum import Enum
from pydantic import BaseModel, validator


class SexEnum(str, Enum):
    M = "M"
    F = "F"


class PredictorRequest(BaseModel):
    # sex: SexEnum
    # nuevo: int
    x1: int
    x2: int
    x3: int



    # @validator("sex")
    # def validate_sex(cls, sex):
    #     sex_ranges = [SexEnum.F, SexEnum.M]
    #     if sex not in sex_ranges:
    #         raise ValueError("Invalid sex range")
    #     return sex
    
    # @validator("nuevo")
    # def validate_nuevo(cls, nuevo):
    #     try:
    #         int(nuevo)
    #     except ValueError:
    #         raise ValueError("nuevo must be an integer")
    #     return nuevo

    @validator("x1", pre=True, always=True)
    def validate_x1(cls, v):
        try:
            return int(v)
        except (ValueError, TypeError):
            raise ValueError("x1 must be an integer")

    @validator("x2", pre=True, always=True)
    def validate_x2(cls, v):
        try:
            return int(v)
        except (ValueError, TypeError):
            raise ValueError("x2 must be an integer")

    @validator("x3", pre=True, always=True)
    def validate_x3(cls, v):
        try:
            return int(v)
        except (ValueError, TypeError):
            raise ValueError("x3 must be an integer")
    


