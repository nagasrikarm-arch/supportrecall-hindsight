# How Hindsight Helped My Support Agent Remember Customers

Customer support often has a continuity problem. A representative may spend time diagnosing an issue, record the root cause and resolution, and then meet the same customer again without that history in front of them. The customer repeats the symptoms, the representative repeats the investigation, and a useful lesson stays trapped in an earlier ticket.

I built SupportRecall to explore a more continuous workflow. It is a Python and Streamlit support workspace that uses the official Hindsight Python SDK for persistent memory. The implementation includes real `retain`, `recall`, and `reflect` calls, but I have not yet verified those calls against Hindsight Cloud with credentials. The Acme Retail tickets in the app are fictional examples. This article describes the code and intended workflow, not measured customer results.

## Why persistent memory matters

A new support message rarely arrives in a vacuum. Its wording may be brief, but the right response can depend on what was tried before, which environment was involved, and whether an old fix actually solved the issue. Without a memory layer, a stateless chat interface sees only the current message unless someone manually copies in history.

I wanted SupportRecall to make that history explicit. The representative chooses the customer, submits a resolved ticket to memory, and later asks about a new problem. The system can then search prior experience and prepare a response that uses the returned context. That is different from simply keeping every chat message in the current browser session: a new conversation clears the visible transcript while the Hindsight bank remains separate.

Hindsight organizes this workflow around three operations: retain information, recall relevant memories, and reflect on them. Its [open-source repository](https://github.com/vectorize-io/hindsight) and [open-source overview](https://hindsight.vectorize.io/) explain the project and available interfaces. The [agent memory explainer](https://vectorize.io/what-is-agent-memory) also gives useful background on why storing experience and reasoning over it are related but distinct problems.

## SupportRecall architecture

The Streamlit UI lives in `app.py`. It provides a support dashboard, customer history, an AI Support Chat, a memory-insights panel, and an About the Developer view. `supportrecall/demo_data.py` holds fictional Acme Retail and Northstar Supply tickets. The examples are not inserted into Hindsight automatically; a representative must submit the explicit retain form.

The Hindsight calls live in `hindsight_service.py`, away from widget rendering. `HindsightSettings.from_environment()` reads the API key, base URL, and bank prefix from environment variables or a local `.env` file. The API key is never hardcoded. The app creates its SDK client for the current Streamlit run, while the visible messages and last operation results stay in session state.

Customer separation matters. Recall for one account should not accidentally search another account's support history. The service derives a bank ID from the configured prefix and stable customer identifier:

```python
raw = customer_id.strip()
prefix = _bank_slug(self.bank_prefix)
customer_slug = _bank_slug(raw)
digest = hashlib.sha256(raw.casefold().encode("utf-8")).hexdigest()[:10]
return f"{prefix}-{customer_slug}-{digest}"
```

Before an operation, the SDK's `create_bank()` create/update call prepares that customer's bank. Retain, recall, and reflect then use the same derived bank. The account ID is also included in retained content and the recall query, making the intended scope clear at both the bank and request levels.

## Retain: save the resolved case

When a ticket is resolved, the representative opens Customer History and reviews the ticket details before submitting them. The service validates the problem, technical environment, and resolution. It records the root cause as “Not established” if the investigation has not confirmed one, rather than making one up.

The actual SDK call includes content, context, and metadata:

```python
result = self.client.retain(
    bank_id=self._ensure_customer_bank(customer_id, customer_name),
    content=content,
    context=f"Resolved customer support ticket for {customer_name} ({customer_id}).",
    metadata={
        "customer_id": customer_id,
        "customer_name": customer_name,
        "ticket_id": ticket_id,
        "source": "support_ticket",
    },
)
```

The text includes the customer identifier, ticket identifier, problem description, technical environment, root cause, resolution, and relevant context. The UI displays success only if the call returns without an exception and does not explicitly report `success=False`. If configuration is missing or Hindsight rejects the request, the app shows an error instead.

## Recall: find related incidents

When a new issue arrives, SupportRecall builds a query with the customer ID and current report, then calls Hindsight recall against that customer's bank:

```python
result = self.client.recall(
    bank_id=self._ensure_customer_bank(customer_id, customer_name),
    query=(
        f"Customer identifier: {customer_id}\n"
        f"Find prior support incidents relevant to this issue:\n{query.strip()}"
    ),
    max_tokens=3000,
    budget="mid",
)
```

The service reads `result.results` and returns the actual memory text and type. The UI displays those returned items in Memory Insights, separately from the chat response. An empty result is shown as “no matching memories”; an API error is shown as a failure. Neither case is replaced with the local ticket example.

## Reflect: prepare a careful response

Recall tells the app what Hindsight returned. Reflect asks Hindsight to reason over bank memories and prepare an answer. The service sends the current issue and the recalled text as context, and asks the model to explain a prior incident only when memory supports it. It also says to treat an old resolution as a clue, not a confirmed diagnosis, and to ask the representative to verify the current symptoms and environment.

The operation itself is a real SDK call:

```python
response = self.client.reflect(
    bank_id=self._ensure_customer_bank(customer_id, customer_name),
    query=(
        f"For {customer_name} ({customer_id}), prepare a cautious support response to this new issue: "
        f"{issue.strip()}. Relate it to relevant prior incidents when supported by memory."
    ),
    context=context,
    budget="mid",
)
```

The returned `response.text` is appended as the assistant message. When Hindsight returns `based_on` sources, the chat can show them in an expandable source section. If reflect fails or returns empty text, the app reports the failure rather than inventing an answer.

## Before and after: an OAuth timeout

The fictional Acme Retail example begins with an earlier OAuth login timeout. Its sample ticket describes an expired OAuth token and stale session; the recorded resolution is to refresh the token and clear the stale session. In a later conversation, the employee reports: “Our employees are experiencing login timeouts again.”

Without persistent memory, a representative looking only at that sentence has to start with general diagnostic questions. With the intended SupportRecall flow, the representative first retained the resolved case. The new report then triggers recall in Acme Retail's bank. If Hindsight returns the earlier incident, the memory panel shows it and reflect can explain that the new timeout resembles the previous one. The response should still ask the representative to verify token expiry and current session state before applying the old resolution. The demo records are fictional, and I have not captured a verified live Cloud response, so this is an illustrative before-and-after rather than a customer outcome.

## Lessons and limitations

Separating service calls from the Streamlit UI makes it easier to see which operation failed and keeps credentials out of widget code. Deriving a bank per customer provides a stronger isolation boundary than relying only on query wording. Showing recall results separately from reflect output also helps a representative distinguish stored memory from generated synthesis.

There are important limits. Hindsight Cloud requests have not been tested with a configured API key in this workspace. The current UI uses fictional examples, has no authentication or role controls, and does not provide a memory deletion or retention-management workflow. Clearing New chat resets the session transcript; it does not remove bank memories. The application also has no production deployment or customer-success metrics to report.

The next meaningful validation is concrete: configure Hindsight Cloud, retain SR-1042 through the UI, submit the new timeout report in a fresh chat, and confirm that the actual recall response and reflect sources match what the interface displays. Until that run succeeds, I describe the Hindsight path as implemented in code but not live-verified.

Persistent memory is useful only when the right information is stored, the right customer's history is recalled, and the resulting response remains honest about uncertainty. SupportRecall is my attempt to make those steps visible to the representative instead of hiding them behind a chat bubble.
