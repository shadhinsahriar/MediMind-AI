# Module dependencies

Record dependencies before implementation. Suggested foundational capabilities:
- Identity and access management
- User health profile and consent
- Document storage and metadata
- Health record persistence
- Notification delivery

Functional modules may consume these capabilities through service interfaces.
The AI agent coordinates approved tools; it should not become the owner of every
module's data. The dashboard reads authorized summaries from other modules.
