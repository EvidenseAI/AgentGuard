from fastapi import Request

def add_middleware(app):
    @app.middleware("http")
    async def session_middleware(request: Request, call_next):
        # Extract from headers or auth
        user_id = request.headers.get("x-user-id")
        session_id = request.headers.get("x-session-id") or str(uuid.uuid4())
        set_session_context(session_id=session_id, user_id=user_id)
        return await call_next(request)