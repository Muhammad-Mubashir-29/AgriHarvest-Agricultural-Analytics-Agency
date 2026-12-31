
from pydantic import BaseModel, Field
from typing import Optional, Literal


class RegionCreate(BaseModel):

    region_name: str = Field(min_length=2, max_length=100)

    country: str
    province: str
    district: str

    latitude: Optional[float] = Field(
        default=None,
        ge=-90,
        le=90
    )

    longitude: Optional[float] = Field(
        default=None,
        ge=-180,
        le=180
    )

    total_agricultural_area: float = Field(gt=0)

    assigned_officer: Optional[str] = None

    status: Literal["active", "inactive"] = "active"


class RegionUpdate(BaseModel):

    region_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    country: Optional[str] = None
    province: Optional[str] = None
    district: Optional[str] = None

    latitude: Optional[float] = Field(
        default=None,
        ge=-90,
        le=90
    )

    longitude: Optional[float] = Field(
        default=None,
        ge=-180,
        le=180
    )

    total_agricultural_area: Optional[float] = Field(
        default=None,
        gt=0
    )

    assigned_officer: Optional[str] = None

    status: Optional[Literal["active", "inactive"]] = None
