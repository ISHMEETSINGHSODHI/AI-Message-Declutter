import os
from config import ChatMessage, AgentResponse, PermissionLevel
from sie_service import SIEService

class ChatAgent:
    def __init__(self, owner_name: str = "Akshay"):
        self.owner_name = owner_name
        self.sie = SIEService()

    def process_message(self, msg: ChatMessage) -> AgentResponse:
        # Step 1: Run SIE Entity Extraction
        entities = self.sie.extract_chat_entities(msg.message)
        extracted_dict = {"raw_message": msg.message, "entities": entities}

        # Step 2: Process based on Permission Level

        # LEVEL 1: DIRECT OWNER MENTION / REPLY TAB
        if msg.permission_level == PermissionLevel.DIRECT_OWNER_MENTION or msg.is_owner_tagged:
            reply_text = f"@{msg.sender} Hi! {self.owner_name} has received your message and will check this shortly."
            if "urgent" in msg.message.lower() or "price" in msg.message.lower():
                reply_text += " I have prioritized this for him."

            return AgentResponse(
                chat_id=msg.chat_id,
                status="PROCESSED",
                extracted_json=extracted_dict,
                outgoing_message=reply_text,
                audit_note=f"Owner tagged by {msg.sender}. Drafted direct response."
            )

        # LEVEL 2: INFORMAL PROJECT GROUPS (Observe & Notify Owner)
        elif msg.permission_level == PermissionLevel.PROJECT_INFORMAL:
            audit_info = f"Project group chat message analyzed. Logged updates for {self.owner_name}'s daily digest."
            return AgentResponse(
                chat_id=msg.chat_id,
                status="NOTIFIED_OWNER",
                extracted_json=extracted_dict,
                outgoing_message=None,  # Do not spam the project group
                audit_note=audit_info
            )

        # LEVEL 3: STRICT READ-ONLY MONITORING
        elif msg.permission_level == PermissionLevel.STRICT_MONITOR:
            # Check for policy/security triggers
            is_suspicious = "password" in msg.message.lower() or "api_key" in msg.message.lower()
            status = "BLOCKED" if is_suspicious else "PROCESSED"
            audit_info = "STRICT MODE: Message audited. Auto-reply disabled."
            if is_suspicious:
                audit_info += " ALERT: Sensitive keyword detected!"

            return AgentResponse(
                chat_id=msg.chat_id,
                status=status,
                extracted_json=extracted_dict,
                outgoing_message=None,
                audit_note=audit_info
            )

        # LEVEL 4: CUSTOMER TRANSACTIONS (Financial/Orders)
        elif msg.permission_level == PermissionLevel.CUSTOMER_TRANSACTION:
            # Rule: Any action committing money MUST wait for human approval
            is_financial = any(kw in msg.message.lower() for kw in ["rs", "rupees", "upi", "credit", "order"])
            
            if is_financial:
                reply_text = f"Namaste {msg.sender}, we received your request. Final confirmation will be sent after verification."
                return AgentResponse(
                    chat_id=msg.chat_id,
                    status="HELD_FOR_APPROVAL",
                    extracted_json=extracted_dict,
                    outgoing_message=reply_text,
                    audit_note="Financial transaction detected. Outgoing response held for owner approval."
                )
            
            return AgentResponse(
                chat_id=msg.chat_id,
                status="PROCESSED",
                extracted_json=extracted_dict,
                outgoing_message=f"Namaste {msg.sender}, how can we assist you today?",
                audit_note="Customer inquiry processed."
            )
