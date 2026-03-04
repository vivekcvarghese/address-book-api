"""Address API routes."""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.address import AddressCreate, AddressUpdate, AddressResponse
from app.repository.address_repository import AddressRepository
from app.core.logging_config import logger

router = APIRouter(prefix="", tags=["addresses"])

@router.post("", response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
async def create_address(
    address: AddressCreate,
    db: Session = Depends(get_db)
) -> AddressResponse:
    """Create a new address."""
    try:
        db_address = AddressRepository.create(db, address)
        logger.info(f"Address created: {db_address.title} (ID: {db_address.id})")
        return db_address
    except Exception as e:
        logger.error(f"Error creating address: {e}")
        raise HTTPException(status_code=500, detail="Error creating address")


@router.get("", response_model=List[AddressResponse])
async def list_addresses(
    page: int = 1,
    per_page: int = 100,
    db: Session = Depends(get_db)
) -> List[AddressResponse]:
    """Get addresses with page/per_page pagination."""
    try:
        if page < 1:
            raise HTTPException(status_code=400, detail="page must be >= 1")
        if per_page < 1:
            raise HTTPException(status_code=400, detail="per_page must be >= 1")
        addresses = AddressRepository.get_paginated(db, page=page, per_page=per_page)
        logger.info(f"Retrieved {len(addresses)} addresses (page={page}, per_page={per_page})")
        return addresses
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error listing addresses: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving addresses")


@router.get("/{address_id}", response_model=AddressResponse)
async def get_address(
    address_id: int,
    db: Session = Depends(get_db)
) -> AddressResponse:
    """Get a specific address by ID."""
    try:
        db_address = AddressRepository.get_by_id(db, address_id)
        if not db_address:
            logger.warning(f"Address not found: {address_id}")
            raise HTTPException(status_code=404, detail="Address not found")
        logger.info(f"Retrieved address: {address_id}")
        return db_address
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving address {address_id}: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving address")


@router.put("/{address_id}", response_model=AddressResponse)
async def update_address(
    address_id: int,
    address_update: AddressUpdate,
    db: Session = Depends(get_db)
) -> AddressResponse:
    """Update an address."""
    try:
        db_address = AddressRepository.update(db, address_id, address_update)
        if not db_address:
            logger.warning(f"Address not found for update: {address_id}")
            raise HTTPException(status_code=404, detail="Address not found")
        logger.info(f"Address updated: {address_id}")
        return db_address
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating address {address_id}: {e}")
        raise HTTPException(status_code=500, detail="Error updating address")


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_address(
    address_id: int,
    db: Session = Depends(get_db)
) -> None:
    """Delete an address."""
    try:
        success = AddressRepository.delete(db, address_id)
        if not success:
            logger.warning(f"Address not found for deletion: {address_id}")
            raise HTTPException(status_code=404, detail="Address not found")
        logger.info(f"Address deleted: {address_id}")
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting address {address_id}: {e}")
        raise HTTPException(status_code=500, detail="Error deleting address")


@router.get("/search/nearby", response_model=List[AddressResponse])
def search_nearby(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    radius_km: float = Query(10.0, gt=0),
    db: Session = Depends(get_db),
) -> List[AddressResponse]:
    """
    Retrieve addresses within a given radius (km)
    from provided geographic coordinates.
    """

    logger.info(
        "Nearby search requested | lat=%s lon=%s radius=%s",
        latitude,
        longitude,
        radius_km,
    )

    results = AddressRepository.find_within_radius(
        db_session=db,
        center_lat=latitude,
        center_lon=longitude,
        radius_km=radius_km,
    )

    logger.info("Nearby search completed | matches=%d", len(results))

    return results
