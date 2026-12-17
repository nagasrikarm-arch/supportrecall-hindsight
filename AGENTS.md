# Development Instructions

## Project

SupportRecall is an AI customer support agent concept with persistent memory. The intended interface is Streamlit and the Hindsight integration must use the official Python SDK (`hindsight-client`). Core behavior centers on actual Hindsight `retain`, `recall`, and `reflect` operations.

## Working rules

- Read `PROJECT_BRIEF.md` and `PORTFOLIO_PROFILE.md` before changing product scope or profile details. If either is unavailable, state that constraint and do not invent requirements, personal details, credentials, or functionality.
- Keep the MVP small and prioritize the six-hour scope described by the brief once available. Record deferred work explicitly.
- Keep UI code separate from Hindsight client/service code. Surface integration errors clearly; do not silently simulate a successful operation.
- Configure Hindsight endpoint, API key, and bank identity through environment variables or Streamlit secrets. Never hard-code or commit credentials.
- Treat customer conversation content as sensitive. Retain only the data required by the agreed workflow and avoid logging secrets or full conversations unnecessarily.
- Use the official Hindsight SDK and confirm current method signatures against its official documentation when implementing calls. Do not replace real retain/recall/reflect behavior with local mock behavior in the product path.
- Do not claim tests, runtime checks, integrations, or functionality that have not actually been run or implemented. Report verification limits plainly.
- Preserve unrelated files and user changes. Make focused edits that match the requested task.

## Current repository caveat

The project brief and developer profile are present as Markdown files. The Streamlit UI and real Hindsight SDK calls are implemented, but live Cloud behavior remains unverified until valid credentials are configured and the end-to-end flow is run. Keep statuses tied to actual call results.
