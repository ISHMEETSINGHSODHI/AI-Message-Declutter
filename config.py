from enum import Enum
from pydantic import BaseModel
from typing import Optional, Dict, Any, List

class PermissionLevel(str, Enum):
    DIRECT_OWNER_MENTION = "DIRECT_OWNER_MENTION"  # Level 1: Tagged/addressed to owner
    PROJECT_INFORMAL = "PROJECT_INFORMAL"          # Level 2: Team/project chat observation
    STRICT_MONITOR = "STRICT_MONITOR"              # Level 3: Strict read-only audit channel
    CUSTOMER_TRANSACTION = "CUSTOMER_TRANSACTION"  # Level 4: External business/financial order

class ChatMessage(BaseModel):
    chat_id: str
    chat_name: str
    sender: str
    message: str
    permission_level: PermissionLevel
    is_owner_tagged: bool = False
    language: str = "Hinglish"

class AgentResponse(BaseModel):
    chat_id: str
    status: str  # PROCESSED, NOTIFIED_OWNER, BLOCKED, HELD_FOR_APPROVAL
    extracted_json: Dict[str, Any]
    outgoing_message: Optional[str] = None
    audit_note: str
