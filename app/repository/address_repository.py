"""Address repository - Data access layer."""

import math
from geopy.distance import geodesic
from sqlalchemy import and_
from sqlalchemy.orm import Session
from app.models.address import Address
from app.schemas.address import AddressCreate, AddressUpdate
from typing import List, Optional


class AddressRepository:
    """Repository for address database operations."""
    
    @staticmethod
    def create(db: Session, address: AddressCreate) -> Address:
        """Create a new address."""
        db_address = Address(**address.model_dump())
        db.add(db_address)
        db.commit()
        db.refresh(db_address)
        return db_address
    
    @staticmethod
    def get_by_id(db: Session, address_id: int) -> Optional[Address]:
        """Get address by ID."""
        return db.query(Address).filter(Address.id == address_id).first()
    

    @staticmethod
    def get_paginated(db: Session, page: int = 1, per_page: int = 100) -> List[Address]:
        """Return addresses using page/per_page pagination."""
        if page < 1:
            raise ValueError("Page must be >= 1")
        if per_page < 1:
            raise ValueError("per_page must be >= 1")
        offset = (page - 1) * per_page
        return db.query(Address).offset(offset).limit(per_page).all()
    
    @staticmethod
    def update(db: Session, address_id: int, address_update: AddressUpdate) -> Optional[Address]:
        """Update an address."""
        db_address = db.query(Address).filter(Address.id == address_id).first()
        if not db_address:
            return None
        
        update_data = address_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_address, field, value)
        
        db.commit()
        db.refresh(db_address)
        return db_address
    
    @staticmethod
    def delete(db: Session, address_id: int) -> bool:
        """Delete an address."""
        db_address = db.query(Address).filter(Address.id == address_id).first()
        if not db_address:
            return False
        
        db.delete(db_address)
        db.commit()
        return True
    
    @staticmethod
    def get_all_for_search(db: Session) -> List[Address]:
        """Get all addresses for geographic search."""
        return db.query(Address).all()
    
    @staticmethod
    def find_within_radius(
        db_session: Session,
        center_lat: float,
        center_lon: float,
        radius_km: float,
    ) -> List[Address]:
        """
        Returns addresses located within the specified radius (km)
        from the given coordinates.
        """

        # --- Step 1: Bounding Box Optimization ---
        lat_margin = radius_km / 111

        lon_margin = radius_km / (
            111 * abs(math.cos(math.radians(center_lat))) or 1
        )

        min_lat = center_lat - lat_margin
        max_lat = center_lat + lat_margin
        min_lon = center_lon - lon_margin
        max_lon = center_lon + lon_margin

        candidates = (
            db_session.query(Address)
            .filter(
                and_(
                    Address.latitude.between(min_lat, max_lat),
                    Address.longitude.between(min_lon, max_lon),
                )
            )
            .all()
        )

        # --- Step 2: Precise Distance Filtering ---
        origin_point = (center_lat, center_lon)
        nearby_results: List[tuple[Address, float]] = []

        for entry in candidates:
            destination_point = (entry.latitude, entry.longitude)
            distance = geodesic(origin_point, destination_point).km

            if distance <= radius_km:
                nearby_results.append((entry, distance))

        # Optional: sort by closest first
        nearby_results.sort(key=lambda item: item[1])

        return [entry for entry, _ in nearby_results]
