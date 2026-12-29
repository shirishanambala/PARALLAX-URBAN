"""Pure ASGI middleware that enforces authentication, role policy and CSRF protection.

Why middleware instead of per-route dependencies: one place decides access for *every*
request (including the seven existing routers, which stay untouched), and unknown paths
are denied by default.
"""

from __future__ import annotations

from typing import Optional

from starlette.responses import JSONResponse

from ..core.config import get_settings
from ..core.security import constant_time_equals
from .policy import PUBLIC, SAFE_METHODS, authorize, role_allowed
from .runtime import get_auth_service

CSRF_HEADER = "x-csrf-token"
REQUESTED_WITH_HEADER = "x-requested-with"


def _header(scope: dict, name: str) -> Optional[str]:
    target = name.encode("latin-1")
    for key, value in scope.get("headers", []):
        if key == target:
            return value.decode("latin-1")
    return None


def read_cookie(scope: dict, cookie_name: str) -> Optional[str]:
    raw = _header(scope, "cookie")
    if not raw:
        return None
    for part in raw.split(";"):
        name, _, value = part.strip().partition("=")
        if name == cookie_name:
            return value
    return None


class AuthPolicyMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        settings = get_settings()
        method = scope["method"].upper()
        path = scope["path"]

        # Resolve the session first so handlers (e.g. /api/auth/me) can use it even
        # when enforcement is switched off.
        token = read_cookie(scope, settings.cookie_name)
        session = get_auth_service(settings).resolve_session(token) if token else None
        state = scope.setdefault("state", {})
        if session is not None:
            state["manager"] = session.manager
            state["session"] = session
            state["session_token"] = token

        if method == "OPTIONS" or not settings.auth_enforced:
            await self.app(scope, receive, send)
            return

        rule = authorize(method, path, settings.enable_docs)

        if rule is None or rule.access != PUBLIC:
            if session is None:
                response = JSONResponse(
                    {"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401
                )
                await response(scope, receive, send)
                return
            if rule is None:
                response = JSONResponse({"detail": "No access policy for this path.", "code": "no_policy"}, status_code=403)
                await response(scope, receive, send)
                return
            if not role_allowed(rule, session.manager.role):
                get_auth_service(settings).audit("access_denied", session.manager.manager_id, session.manager.role,
                                                 (scope.get("client") or ("",))[0], f"{method} {path}")
                response = JSONResponse(
                    {"detail": "This manager role is not permitted to use this resource.", "code": "forbidden"},
                    status_code=403,
                )
                await response(scope, receive, send)
                return
            if method not in SAFE_METHODS:
                supplied = _header(scope, CSRF_HEADER) or ""
                if not constant_time_equals(supplied, session.csrf_token):
                    response = JSONResponse({"detail": "Missing or invalid CSRF token.", "code": "csrf_failed"}, status_code=403)
                    await response(scope, receive, send)
                    return
        elif method not in SAFE_METHODS and not _header(scope, REQUESTED_WITH_HEADER):
            # Public unsafe request (login): require a custom header so plain cross-site
            # form posts cannot trigger it.
            response = JSONResponse({"detail": "Missing X-Requested-With header.", "code": "csrf_failed"}, status_code=403)
            await response(scope, receive, send)
            return

        await self.app(scope, receive, send)


class SecurityHeadersMiddleware:
    """Adds conservative security headers to every HTTP response."""

    NO_STORE_PREFIXES = ("/api/auth", "/api/scenario", "/api/intelligence", "/api/alerts")

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        path = scope.get("path", "")

        async def send_with_headers(message):
            if message["type"] == "http.response.start":
                headers = list(message.get("headers", []))
                existing = {k.lower() for k, _ in headers}

                def add(name: bytes, value: bytes) -> None:
                    if name not in existing:
                        headers.append((name, value))

                add(b"x-content-type-options", b"nosniff")
                add(b"x-frame-options", b"DENY")
                add(b"referrer-policy", b"no-referrer")
                add(b"permissions-policy", b"geolocation=(), microphone=(), camera=()")
                if path.startswith(self.NO_STORE_PREFIXES):
                    add(b"cache-control", b"no-store")
                message = {**message, "headers": headers}
            await send(message)

        await self.app(scope, receive, send_with_headers)
