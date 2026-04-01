from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from src.config import settings
from src.database import engine, Base
from src.middleware.tenant import TenantMiddleware
from src.middleware.rate_limit import RateLimitMiddleware
from src.auth.router import router as auth_router
from src.events.router import router as events_router
from src.volunteers.router import router as volunteers_router
from src.organizations.router import router as org_router
from src.billing.router import router as billing_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Coveyly API")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    logger.info("Shutting down Coveyly API")

app = FastAPI(
    title="Coveyly API",
    description="Multi-tenant nonprofit community management platform",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(TenantMiddleware)
app.add_middleware(RateLimitMiddleware)

app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(events_router, prefix="/api/events", tags=["events"])
app.include_router(volunteers_router, prefix="/api/volunteers", tags=["volunteers"])
app.include_router(org_router, prefix="/api/organizations", tags=["organizations"])
app.include_router(billing_router, prefix="/api/billing", tags=["billing"])

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}
