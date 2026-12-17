# SupportRecall Architecture

## Purpose and current verification status

SupportRecall is a Streamlit support workspace backed by the official Hindsight Python SDK. The application code implements resolved-ticket retain, customer-scoped recall, and reflect-based response preparation. A local Python compile check passed and the headless Streamlit server returned HTTP 200; interactive browser flows and missing-configuration rendering were not verified in this package pass. Live Hindsight Cloud requests have not been verified.

## Components

| Component | Responsibility |
| --- | --- |
| `app.py` | Streamlit navigation, screens, per-customer UI session state, loading indicators, operation status, and error display. |
| `hindsight_service.py` | Environment configuration, derived bank IDs, SDK client creation, and retain/recall/reflect calls. |
| `supportrecall/demo_data.py` | Clearly fictional Acme Retail and Northstar Supply ticket examples and profile data. Samples are not automatically inserted into Hindsight. |
| `supportrecall/styles.py` | Shared white, charcoal, soft-purple, and blue Streamlit styling. |
| `requirements.txt` | Streamlit, official `hindsight-client`, and `python-dotenv` dependencies. |

## Data flow

```mermaid
sequenceDiagram
    actor Rep as Support representative
    participant UI as Streamlit app
    participant Svc as HindsightService
    participant SDK as hindsight-client
    participant Bank as Customer-specific Hindsight bank

    Rep->>UI: Submit resolved ticket in Customer History
    UI->>Svc: retain_resolved_ticket(customer, issue, environment, cause, resolution, context)
    Svc->>SDK: create_bank(bank_id, background)
    SDK->>Bank: Create/update isolated customer bank
    Svc->>SDK: retain(bank_id, content, context, metadata)
    SDK->>Bank: Store ticket for memory processing
    SDK-->>UI: Retain result or API error

    Rep->>UI: Submit a new issue in AI Support Chat
    UI->>Svc: recall_incidents(customer_id, customer_name, issue)
    Svc->>SDK: recall(bank_id, query, max_tokens, budget)
    SDK->>Bank: Search that customer's memories
    SDK-->>UI: Actual recall results
    UI->>Svc: reflect_on_issue(issue, recalled results)
    Svc->>SDK: reflect(bank_id, query, context, budget)
    SDK->>Bank: Reason over customer memory
    SDK-->>UI: Reflect text and source references
    UI-->>Rep: Show retrieved memories and response separately
```

## Customer isolation

`HINDSIGHT_BANK_ID` is a namespace prefix, not a shared customer bank. `HindsightSettings.customer_bank_id()` lowercases and normalizes the customer identifier, then appends a stable SHA-256 fragment. Each account therefore gets its own bank ID. The service invokes the SDK's create/update bank method before a memory operation. Recall and reflect receive the same customer ID and bank mapping as retain.

## Operation details

### Retain

The representative explicitly submits a resolved ticket. `retain_resolved_ticket()` validates the problem description, technical environment, and resolution, then builds natural-language content containing the customer identifier, customer name, ticket identifier, problem, environment, root cause (or “Not established”), resolution, and relevant context. It also passes ticket/customer metadata and a support-ticket context string. The UI reports success only after the SDK call returns without an error and without an explicit unsuccessful result.

Fictional tickets in `demo_data.py` are not preloaded. To demonstrate recall, first use the Customer History form to retain the OAuth timeout sample.

### Recall

`recall_incidents()` includes the customer identifier and current issue in the query, and targets the derived customer bank with a token budget and `mid` budget. It reads actual `result.results` items and returns their text and memory type. The UI renders those items in the Memory Insights panel; it does not substitute the local ticket sample when recall is empty or fails.

### Reflect

`reflect_on_issue()` passes the current issue and recall results as context to `client.reflect()`. Its prompt asks Hindsight to describe a prior incident only when supported by memory, treat old resolutions as hypotheses, and have the representative verify current symptoms and environment before reusing a fix. If recall is empty, the prompt asks for that limitation and diagnostic questions. Reflect output and any `based_on` values are shown in the chat.

## Configuration and secrets

- `HINDSIGHT_API_KEY`: required, loaded from the process environment or ignored local `.env` file.
- `HINDSIGHT_BASE_URL`: optional; defaults to `https://api.hindsight.vectorize.io`.
- `HINDSIGHT_BANK_ID`: required bank namespace prefix.

`.gitignore` excludes `.env`, `.env.*` except `.env.example`, `.streamlit/secrets.toml`, and `.venv`. The UI tells representatives that submitted issue text and the customer ID are sent to the configured Hindsight Cloud bank. Do not use production customer data in the fictional demo.

## State and persistence

Chat messages, status summaries, and the last recall items are held in Streamlit session state keyed by customer account ID. The New chat control resets the visible transcript and its current error only. It does not call a memory deletion method. Retained ticket memory belongs to the Hindsight bank and is outside the transcript state. Cross-session persistence is intended by this design but has not been confirmed with a live Cloud test.

## Error handling and limits

Missing required settings, SDK import errors, request exceptions, unexpected recall result shapes, explicit retain failures, and empty reflect responses surface as UI errors. A failed recall prevents reflect from running. There is no authentication/authorization layer, memory deletion/retention UI, rate limiting, production deployment, or credentialed integration result in this package. The UI and response quality are not claims of production readiness.
