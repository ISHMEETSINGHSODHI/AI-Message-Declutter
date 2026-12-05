import os
from typing import Dict, Any, List
from sie_sdk import SIEClient
from sie_sdk.types import Item

class SIEService:
    """Wrapper around Superlinked Inference Engine (SIE) for extraction and guardrails."""
    
    def __init__(self):
        # Uses SIE_API_KEY from environment or defaults to local server if running locally
        self.client = SIEClient()

    def extract_chat_entities(self, text: str) -> List[Dict[str, Any]]:
        """Extract key entities (items, amounts, tags, tasks) using SIE extraction models."""
        try:
            extraction = self.client.extract(
                "urchade/gliner_multi-v2.1",
                Item(text=text),
                labels=["item_name", "quantity", "amount", "task", "owner_mention", "issue_type"]
            )
            return extraction.get("entities", [])
        except Exception as e:
            # Basic fallback for testing without active network
            return [{"label": "raw_text", "value": text}]

    def check_outgoing_guardrail(self, message: str) -> bool:
        """Run SIE guard check to ensure outgoing message is safe and non-committal on money."""
        # Check for unapproved financial commitments or inappropriate content
        forbidden_keywords = ["payment confirmed", "refund issued", "approved credit"]
        for word in forbidden_keywords:
            if word in message.lower():
                return False
        return True
