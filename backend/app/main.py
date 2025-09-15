from fastapi import FastAPI
from fastapi.responses import JSONResponse
from .api.router import api_router
from .api import auth, vendor, company, freelancer, subscription


def create_app() -> FastAPI:
    app = FastAPI(title="AJA Bench API", version="0.1.0")

    @app.get("/healthz", tags=["health"])  # liveness
    async def healthz():
        return JSONResponse({"status": "ok"})

    @app.get("/readyz", tags=["health"])  # readiness (shallow for now)
    async def readyz():
        return JSONResponse({"status": "ready"})

    # mount API routers
    api_router.include_router(auth.router)
    api_router.include_router(vendor.router)
    api_router.include_router(company.router)
    api_router.include_router(freelancer.router)
    api_router.include_router(subscription.router)
    app.include_router(api_router)

    return app


app = create_app()


