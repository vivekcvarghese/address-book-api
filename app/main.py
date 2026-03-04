"""FastAPI application factory."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.logging_config import logger
from app.db.base import Base
from app.db.session import engine
from app.api.address_routes import router as address_router


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    
    settings = get_settings()
    
    # Create FastAPI instance
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="A professional Address Book API with geographic search",
        docs_url="/docs",
        openapi_url="/openapi.json",
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Initialize database
    def init_db():
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created/verified")
    
    # Startup event
    @app.on_event("startup")
    async def startup():
        logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
        init_db()
    
    # Shutdown event
    @app.on_event("shutdown")
    async def shutdown():
        logger.info(f"Shutting down {settings.APP_NAME}")
    
    # Health check endpoint
    @app.get("/health")
    async def health_check():
        """Health check endpoint."""
        return {"status": "healthy", "app": settings.APP_NAME}
    
    # Include routers
    app.include_router(
        address_router,
        prefix=f"{settings.API_V1_STR}/addresses",
        tags=["addresses"]
    )
    
    logger.info("FastAPI application created successfully")
    return app


# Create app instance
app = create_app()
