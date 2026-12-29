"""
PARALLAX-URBAN Backend Entry Point
Module 1: Foundation scaffolding + Module 2.2.4: Weather API Integration + Phase 1: Flood Data Integration + Phase 2: Traffic Data Acquisition + Phase 3: Smart Parking Data Acquisition + Phase 4: Event and Incident Integration + Phase 5: Integrated Urban Digital Twin + Phase 6B: Rainfall Baseline Prediction

This entry point includes:
- Root endpoint for foundation check
- Health check endpoint
- Weather API routes (current, forecast, historical)
- Flood API routes (overview, rainfall, river-levels, alerts, extent, history)
- Traffic API routes (overview, road-network, rainfall, flood-events, live-status)
- Parking API routes (overview, data-structure, events, rainfall, locations, availability, summary)
- Events API routes (GET events, POST event, PUT event, DELETE event)
- OSM routes (roads, buildings, points, summary)
- Prediction routes (rainfall prediction, flood concern indicator, model evaluation)
- CORS (lets the Vite dev server call this API) and GZip (OSM GeoJSON is large)
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from app.routes import weather, flood, traffic, parking, events, osm, prediction
from app.routes import auth as auth_routes, scenario, intelligence, alerts, rainfall, flood_evidence
from app.auth.middleware import AuthPolicyMiddleware, SecurityHeadersMiddleware
from app.auth.runtime import get_auth_service
from app.core.config import get_settings

settings = get_settings()
get_auth_service(settings)  # creates data/sqlite/parallax.db on first run (credentials and sessions only)

app = FastAPI(
    title="PARALLAX-URBAN",
    description="AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence",
    version="0.2.0",
    # Interactive API docs are off unless PARALLAX_ENABLE_DOCS=true (the API requires login).
    docs_url="/docs" if settings.enable_docs else None,
    redoc_url="/redoc" if settings.enable_docs else None,
    openapi_url="/openapi.json" if settings.enable_docs else None,
)

# Security layers. Middleware added first is innermost, so a request passes through:
# GZip -> CORS -> Security headers -> Auth/role policy -> routes.
app.add_middleware(AuthPolicyMiddleware)
app.add_middleware(SecurityHeadersMiddleware)

# CORS: the browser blocks the frontend (localhost:5173/5174) from reading responses from
# 127.0.0.1:8000 unless this backend explicitly allows that origin. The regex accepts any
# local port, so it keeps working if Vite picks another port.
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Compress large GeoJSON responses
app.add_middleware(GZipMiddleware, minimum_size=1024)

app.include_router(weather.router)
app.include_router(flood.router)
app.include_router(traffic.router)
app.include_router(parking.router)
app.include_router(events.router)
app.include_router(osm.router)
app.include_router(prediction.router)
app.include_router(rainfall.router)
app.include_router(flood_evidence.router)
app.include_router(auth_routes.router)
app.include_router(scenario.router)
app.include_router(intelligence.router)
app.include_router(alerts.router)


@app.get("/")
async def root():
    """
    Root endpoint - Module 1 foundation + Module 2.2.4 Weather API + Phase 1 Flood Data Integration + Phase 2 Traffic Data Acquisition + Phase 3 Smart Parking Data Acquisition + Phase 4 Event Integration + Phase 5 Integrated Urban Digital Twin + Phase 6B Rainfall Baseline Prediction
    """
    return {
        "message": "PARALLAX-URBAN Backend - Module 1 Foundation + Module 2.2.4 Weather API + Phase 1 Flood Data Integration + Phase 2 Traffic Data Acquisition + Phase 3 Smart Parking Data Acquisition + Phase 4 Event Integration + Phase 5 Integrated Urban Digital Twin + Phase 6B Rainfall Baseline Prediction",
        "status": "Project foundation established with weather, flood, traffic, parking, event data integration, and rainfall prediction",
        "version": "0.1.0",
        "weather_endpoints": {
            "current": "/api/weather/current",
            "forecast": "/api/weather/forecast",
            "historical": "/api/weather/historical"
        },
        "flood_endpoints": {
            "overview": "/api/flood/overview",
            "rainfall": "/api/flood/rainfall",
            "rainfall_historical": "/api/flood/rainfall/historical",
            "river_levels": "/api/flood/river-levels",
            "alerts": "/api/flood/alerts",
            "extent": "/api/flood/extent",
            "history": "/api/flood/history",
            "apsdma_layer": "/api/flood/apsdma/layer/{layer_id}"
        },
        "traffic_endpoints": {
            "overview": "/api/traffic/overview",
            "road_network": "/api/traffic/road-network",
            "rainfall": "/api/traffic/rainfall",
            "flood_events": "/api/traffic/flood-events",
            "live_status": "/api/traffic/live-status"
        },
        "parking_endpoints": {
            "overview": "/api/parking/overview",
            "data_structure": "/api/parking/data-structure",
            "events": "/api/parking/events",
            "rainfall": "/api/parking/rainfall",
            "locations": "/api/parking/locations",
            "availability": "/api/parking/availability",
            "summary": "/api/parking/summary"
        },
        "events_endpoints": {
            "overview": "/api/events/overview",
            "list": "/api/events/",
            "by_id": "/api/events/{event_id}",
            "create": "POST /api/events/",
            "update": "PUT /api/events/{event_id}",
            "delete": "DELETE /api/events/{event_id}"
        },
        "osm_endpoints": {
            "roads": "/api/osm/roads",
            "buildings": "/api/osm/buildings",
            "points": "/api/osm/points",
            "summary": "/api/osm/summary"
        },
        "auth_endpoints": {
            "login": "POST /api/auth/login",
            "logout": "POST /api/auth/logout",
            "me": "/api/auth/me"
        },
        "intelligence_endpoints": {
            "scenario_options": "/api/scenario/options",
            "scenario_assess": "POST /api/scenario/assess",
            "signals": "/api/intelligence/signals",
            "readiness": "/api/intelligence/readiness",
            "study_area": "/api/intelligence/study-area",
            "alerts": "/api/alerts",
            "acknowledge_alert": "POST /api/alerts/{alert_id}/acknowledge",
            "rainfall_series": "/api/prediction/rainfall/series",
            "flood_evidence_register": "/api/flood/evidence"
        },
        "prediction_endpoints": {
            "persistence": "/api/prediction/rainfall/persistence",
            "moving_average": "/api/prediction/rainfall/moving-average",
            "flood_concern": "/api/prediction/rainfall/concern",
            "eval_persistence": "/api/prediction/evaluation/persistence",
            "eval_moving_average": "/api/prediction/evaluation/moving-average",
            "comparison": "/api/prediction/evaluation/comparison",
            "models": "/api/prediction/models"
        }
    }


@app.get("/health")
async def health():
    """
    Health check endpoint
    """
    return {"status": "healthy"}
