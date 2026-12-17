# SupportRecall Demo Script

## Before recording

1. Install dependencies and start the app with `streamlit run app.py`.
2. Configure `HINDSIGHT_API_KEY`, `HINDSIGHT_BASE_URL`, and `HINDSIGHT_BANK_ID` in a local ignored `.env` file. Never show the file or key in the recording.
3. Confirm the app can reach Hindsight Cloud. The current implementation has not completed a credentialed integration test in this workspace; if the connection is not available, show the error state and label the live-memory demonstration as blocked.
4. In **Customer History**, use the Acme Retail sample ticket **SR-1042 · OAuth login timeout**. Review the fictional problem, technical environment, root cause, and resolution, then submit **Retain resolved ticket in Hindsight**. Proceed only if the app reports the actual SDK call succeeded.

## Walkthrough cues

### 0:00–0:25 — Open the workspace

**Screen:** Show the Support Dashboard and the sidebar. Point to the Acme Retail selector, previous tickets, and Hindsight configuration status.

**Say:** “This is SupportRecall, a Streamlit support workspace for recurring customer issues. The Acme Retail records on screen are fictional demo data. The memory status tells us whether this session has configuration; the operation panel reports results from actual Hindsight calls.”

### 0:25–0:50 — Retain the resolved ticket

**Screen:** Open Customer History, expand SR-1042, and point out the issue, environment, root cause, and resolution fields. Submit the retain form. Keep the result visible.

**Say:** “I explicitly retain a resolved case. The service sends its customer identifier, technical context, root cause when known, resolution, and ticket context to the customer's separate Hindsight bank. I wait for the SDK result before calling it successful.”

### 0:50–2:30 — Recall and reflect on the new issue

**Screen:** Open AI Support Chat. Enter: `Our employees are experiencing login timeouts again.` Submit **Recall & respond**. Show the recall and reflect loading indicators, the actual returned memory in Memory Insights, and the resulting chat response. Expand reflect sources if present.

**Say:** “This is a new issue in the same customer context. Recall searches only the Acme Retail bank. The panel displays the text returned by Hindsight; it does not display the local sample ticket as if it had been retrieved. Reflect then gets the current issue and the retrieved context. The response can connect the earlier expired token and stale session to the new timeout as a possibility, but it should ask us to verify current symptoms before reusing the old fix.”

**Screen:** Click New chat, then submit the issue again. Point out that the transcript clears while Hindsight memory is not deleted; show the new recall result if returned.

**Say:** “Starting a fresh chat clears this session's visible messages. It does not erase the stored customer memory, so recall can search the bank again.”

### 2:30–3:00 — Close

**Screen:** Return to the memory panel, then open About the Developer briefly if useful.

**Say:** “SupportRecall separates what Hindsight actually recalled from what reflect generated. The code is in the public project package when published. This walkthrough demonstrates the memory path only when the configured Cloud calls succeed; otherwise I show the error and make no success claim.”

## Verification note

This is a recording plan, not evidence that Hindsight Cloud has returned SR-1042. The app must be configured and the actual retain, recall, and reflect responses visible before narrating the live-memory sequence as completed.
