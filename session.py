# Tracks session/user context across threads/async
from contextvars import ContextVar
import uuid

_session_id: ContextVar[str] = ContextVar("session_id", default=None)
_user_id: ContextVar[str] = ContextVar("user_id", default=None)
_agent_id: ContextVar[str] = ContextVar("agent_id", default="default")

def set_session_context(session_id: str = None, user_id: str = None, agent_id: str = None):
    if session_id:
        _session_id.set(session_id)
    if user_id:
        _user_id.set(user_id)
    if agent_id:
        _agent_id.set(agent_id)

def get_session_context():
    return {
        "session_id": _session_id.get() or str(uuid.uuid4()),
        "user_id": _user_id.get(),
        "agent_id": _agent_id.get()
    }