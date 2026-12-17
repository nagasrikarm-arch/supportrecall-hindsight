# Team Video Script · 3:30

## Timing

The requested section lengths total **3:30** (30 seconds + 30 seconds + 2 minutes + 30 seconds), so this script follows those section lengths.

**Recording precondition:** For a real memory demonstration, configure Hindsight Cloud and retain Acme Retail ticket SR-1042 before recording. The local sample ticket is not automatically stored. If a live SDK operation fails, show that error and do not narrate a retrieval or response as successful.

## 0:00–0:30 · Introduction (30 seconds)

**Screen cue:** Open SupportRecall on the Support Dashboard. Keep the sidebar branding and customer selector visible.

**Presenter:** “Hi, I’m MNS. This is SupportRecall, a Python and Streamlit customer-support workspace built around Hindsight persistent memory. I’ll show how a representative can connect a new issue to a customer's earlier support history.”

## 0:30–1:00 · Problem (30 seconds)

**Screen cue:** Point to the Acme Retail sample account and the previous OAuth login-timeout ticket. Keep the “fictional sample” label visible.

**Presenter:** “Support teams often lose context between conversations. Customers repeat the same symptoms, while the earlier cause and resolution sit in an old ticket. This Acme Retail case is fictional, and I’ll use it to show the memory flow.”

## 1:00–3:00 · Demonstration (2 minutes)

**1:00–1:25 — Retain a resolved ticket**  
**Screen cue:** Open Customer History → expand SR-1042 → review the problem, technical environment, root cause, and resolution → submit **Retain resolved ticket in Hindsight**. Pause for the operation result.

**Presenter:** “First, I explicitly retain the resolved ticket. The Python service sends the customer identifier, issue, environment, root cause when known, resolution, and context through the official Hindsight SDK. The status changes only when that real call returns successfully.”

**1:25–1:35 — Start a fresh conversation**  
**Screen cue:** Open AI Support Chat. Show that the earlier ticket is not a chat transcript. Enter the new issue.

**Presenter:** “Now I start a new conversation. The transcript is separate from Hindsight memory.”

**1:35–2:05 — Recall**  
**Screen cue:** Submit `Our employees are experiencing login timeouts again.` Show the recall spinner/status and then the Memory Insights panel with the returned incident, if one is returned.

**Presenter:** “The app scopes recall to Acme Retail’s derived bank and searches for related history. This panel shows the memory text returned by Hindsight; it does not substitute the local sample ticket if recall is empty.”

**2:05–2:40 — Reflect**  
**Screen cue:** Show the reflect loading indicator and the resulting chat response. Expand reflect sources when present.

**Presenter:** “Reflect receives the new issue and recalled context. Its instructions ask it to explain a possible connection, treat the old resolution as a clue, and ask us to verify the current token and session before applying a fix. The response is shown separately from retrieved memory.”

**2:40–3:00 — Persistence and status**  
**Screen cue:** Click **New chat**, then show the operation status and memory panel. If time permits, submit the new issue again and show the second actual recall result.

**Presenter:** “New chat clears the visible transcript, not the Hindsight bank. Each operation reports its own state, and failures remain visible instead of becoming a made-up response.”

## 3:00–3:30 · Key takeaway (30 seconds)

**Screen cue:** Hold on the retrieved-memory panel beside the reflect response; finish on the SupportRecall title and repository address.

**Presenter:** “The key idea is that persistent support memory has three visible steps: retain a resolved experience, recall it for the right customer, and reflect on it carefully. SupportRecall keeps the retrieved evidence separate from the generated response, so a representative can verify the context before acting. The live Cloud path must be tested with real credentials before calling the full demo verified.”

## Capture checklist

- Hide terminal windows and `.env`; never show API keys.
- Keep sample/fictional labels visible.
- Record the successful operation statuses only if the real SDK calls succeeded.
- If any call fails or recall is empty, narrate exactly what the UI reports.
- Do not imply public deployment or customer use.
