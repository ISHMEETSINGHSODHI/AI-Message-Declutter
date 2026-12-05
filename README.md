# AI-Message-Declutter
An intelligent 4-tier WhatsApp &amp; chat routing agent for Indian MSME workflows, powered by Superlinked (SIE) for multi-lingual entity extraction and human-in-the-loop safety.

Workflow: Multi-level WhatsApp & chat routing for Indian MSME owners, managing project updates, owner tags, strict channel monitoring, and customer orders.
Input: Multi-lingual (Hinglish, Hindi, English) unstructured WhatsApp messages, voice transcripts, and order texts across 4 distinct security levels.
Action: Classifies chat permissions, extracts structured JSON via Superlinked (SIE), drafts direct owner replies, logs project digests, and holds financial/UPI actions for human approval.
Proof: Built-in benchmark suite validating 5 test cases across 4 security levels with automated entity extraction and guardrail interventions.

Superlinked has permission to republish this project as an example.
```[cite: 3, 4]

---

### Key Features Summary (To paste inside your `README.md`)

* **4-Tier Permission Routing:**
  * `DIRECT_OWNER_MENTION`: Drafts prioritized direct replies when the owner is tagged[cite: 4].
  * `PROJECT_INFORMAL`: Observes team chats and compiles summaries without spamming groups[cite: 4].
  * `STRICT_MONITOR`: Read-only audit mode for policy channels; flags security risks and blocks auto-replies[cite: 4].
  * `CUSTOMER_TRANSACTION`: Processes customer inquiries and holds financial commitments for manual owner approval[cite: 4].
* **Superlinked (SIE) Integration:** Leverages `sie-sdk` for entity extraction (`gliner_multi-v2.1`) and dense vector embeddings (`bge-m3`)[cite: 5, 7].
* **Safety & Guardrails:** Built-in checks to ensure money-committing actions wait for human approval while blocking unvetted replies[cite: 4].




Workflow: Multi-level WhatsApp & chat routing for Indian MSME owners, managing project updates, owner tags, strict channel monitoring, and customer orders.
Input: WhatsApp Hinglish messages, voice transcripts, and image OCR text across 4 chat permission levels.
Action: Extracts structured JSON data, classifies intent, sends owner summaries for project chats, draft replies for direct tags, and holds financial actions for human approval.
Proof: Runs 5 automated test cases validating role-based routing, entity matching, and safety guard interventions.

Superlinked has permission to republish this project as an example.

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
