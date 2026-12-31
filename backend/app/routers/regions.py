
from fastapi import APIRouter, HTTPException
from uuid import uuid4

from app.database.mongodb import get_database
from app.schemas.region import RegionCreate, RegionUpdate


router = APIRouter(
    prefix="/api/v1/regions",
    tags=["Region Management"]
)


# CREATE REGION
@router.post("/")
def create_region(region: RegionCreate):

    db = get_database()

    region_data = region.model_dump()

    region_data["_id"] = str(uuid4())

    db.regions.insert_one(region_data)

    return {
        "message": "Region created successfully",
        "region": region_data
    }


# GET ALL REGIONS
@router.get("/")
def get_regions():

    db = get_database()

    regions = list(db.regions.find())

    for region in regions:
        region["id"] = region.pop("_id")

    return {
        "total": len(regions),
        "regions": regions
    }


# GET REGION BY ID
@router.get("/{region_id}")
def get_region(region_id: str):

    db = get_database()

    region = db.regions.find_one({"_id": region_id})

    if region is None:
        raise HTTPException(
            status_code=404,
            detail="Region not found"
        )

    region["id"] = region.pop("_id")

    return region


# UPDATE REGION
@router.put("/{region_id}")
def update_region(
    region_id: str,
    region: RegionUpdate
):

    db = get_database()

    update_data = region.model_dump(
        exclude_unset=True
    )

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No update data provided"
        )

    result = db.regions.update_one(
        {"_id": region_id},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Region not found"
        )

    updated_region = db.regions.find_one(
        {"_id": region_id}
    )

    updated_region["id"] = updated_region.pop("_id")

    return {
        "message": "Region updated successfully",
        "region": updated_region
    }


# DELETE REGION
@router.delete("/{region_id}")
def delete_region(region_id: str):

    db = get_database()

    result = db.regions.delete_one(
        {"_id": region_id}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Region not found"
        )

    return {
        "message": "Region deleted successfully",
        "id": region_id
    }
