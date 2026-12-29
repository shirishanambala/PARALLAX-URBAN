"""Authentication endpoints: POST /api/auth/login, POST /api/auth/logout, GET /api/auth/me.

Handlers are written against Starlette's Request/JSONResponse and registered on a FastAPI
APIRouter with `add_api_route`, so they are small, explicit and easy to test.
"""

from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Request
from starlette.responses import JSONResponse

from ..auth.policy import ROLE_TO_SLUG, SLUG_TO_ROLE
from ..auth.runtime import get_auth_service
from ..auth.service import AuthError
from ..core.config import get_settings

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


def _iso(epoch: int) -> str:
    return datetime.fromtimestamp(epoch, tz=timezone.utc).isoformat()


def profile(session) -> dict:
    manager = session.manager
    return {
        "manager_id": manager.manager_id,
        "display_name": manager.display_name,
        "role": manager.role,
        "manager": ROLE_TO_SLUG[manager.role],
    }


def session_payload(session) -> dict:
    settings = get_settings()
    return {
        "authenticated": True,
        "manager": profile(session),
        "csrf_token": session.csrf_token,
        "session": {
            "expires_at": _iso(session.expires_at),
            "idle_expires_at": _iso(session.idle_expires_at),
            "idle_timeout_seconds": settings.session_idle_minutes * 60,
        },
    }


async def login(request: Request):
    settings = get_settings()
    try:
        body = await request.json()
    except Exception:
        return JSONResponse({"detail": "Request body must be JSON.", "code": "bad_request"}, status_code=400)
    if not isinstance(body, dict):
        return JSONResponse({"detail": "Request body must be a JSON object.", "code": "bad_request"}, status_code=400)

    manager_id = body.get("manager_id")
    password = body.get("password")
    slug = body.get("manager")
    if (not isinstance(manager_id, str) or not isinstance(password, str)
            or not isinstance(slug, str) or slug not in SLUG_TO_ROLE
            or not manager_id.strip() or len(manager_id) > 64 or not password or len(password) > 256):
        return JSONResponse({"detail": "Manager ID, password and manager workspace are required.",
                             "code": "bad_request"}, status_code=400)

    service = get_auth_service(settings)
    ip = request.client.host if request.client else ""
    try:
        manager = service.authenticate(manager_id, password, SLUG_TO_ROLE[slug], ip)
    except AuthError as exc:
        if exc.code in ("locked", "rate_limited"):
            minutes = max(1, (exc.retry_after + 59) // 60)
            return JSONResponse(
                {"detail": f"Too many failed attempts. Try again in about {minutes} minute(s).",
                 "code": exc.code, "retry_after_seconds": exc.retry_after},
                status_code=429, headers={"Retry-After": str(exc.retry_after)},
            )
        return JSONResponse({"detail": "Manager ID or password is incorrect for this workspace.",
                             "code": "invalid_credentials"}, status_code=401)

    # Replace any previous session held by this browser.
    service.revoke_session(request.cookies.get(settings.cookie_name))
    token, session = service.create_session(manager, ip, request.headers.get("user-agent", ""))
    response = JSONResponse(session_payload(session))
    response.set_cookie(
        settings.cookie_name, token, httponly=True, samesite="lax", secure=settings.cookie_secure, path="/",
    )
    return response


async def logout(request: Request):
    settings = get_settings()
    session = getattr(request.state, "session", None)
    service = get_auth_service(settings)
    service.revoke_session(request.cookies.get(settings.cookie_name))
    if session is not None:
        service.audit("logout", session.manager.manager_id, session.manager.role,
                      request.client.host if request.client else "")
    response = JSONResponse({"success": True})
    response.delete_cookie(settings.cookie_name, path="/")
    return response


async def me(request: Request):
    session = getattr(request.state, "session", None)
    if session is None:
        return JSONResponse({"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401)
    return JSONResponse(session_payload(session))


router.add_api_route("/login", login, methods=["POST"], response_model=None, summary="Manager login")
router.add_api_route("/logout", logout, methods=["POST"], response_model=None, summary="Manager logout")
router.add_api_route("/me", me, methods=["GET"], response_model=None, summary="Current manager session")
