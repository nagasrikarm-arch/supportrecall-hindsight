# SupportRecall MVP Plan

Ordered plan for the six-hour MVP. Keep the first pass focused on a complete Hindsight-backed support scenario.

1. **Bootstrap (30 min):** Add a minimal Python layout and dependency manifest for Streamlit and `hindsight-client`; document local setup and secret configuration. Confirm the selected SDK version and its official API signatures.
2. **Configuration and client (45 min):** Read Hindsight Cloud endpoint, API key, and bank ID from environment/Streamlit secrets. Build a small service layer and clear configuration/integration error states.
3. **Retain resolved ticket (60 min):** Create the support dashboard and a resolved-ticket form. Call Hindsight `retain` with ticket/customer context and useful metadata; show success only after the real operation succeeds.
4. **Recall history (60 min):** Add the support chat flow. Call `recall` for the incoming issue, scoped consistently to the customer, and render matching memories in the Retrieved Memory Panel.
5. **Reflect response (75 min):** Call Hindsight `reflect` to draft a response grounded in the customer’s recalled history. Show the relevant memory and a clearly labeled no-history comparison so the persistent-memory benefit is visible.
6. **Customer history and polish (45 min):** Assemble Customer History and About the Project / Developer views. Apply the minimal white, soft purple, charcoal, and subtle blue visual style; keep layout usable on narrow screens.
7. **Verify and document (45 min):** With real Hindsight Cloud configuration, exercise storing the OAuth timeout resolution, retrieving it in a later conversation, and generating a contextual response. Document actual setup, screenshots, checks performed, and limitations; prepare local/public deployment instructions.

## MVP acceptance checks

- A resolved ticket is stored through Hindsight `retain`.
- A later related issue retrieves that ticket through Hindsight `recall`.
- A response is generated through Hindsight `reflect` using relevant memory.
- The UI makes retrieved memory visible and demonstrates the difference between responses with and without persistent history.
- The app can run locally; public deployment instructions identify required Hindsight Cloud configuration.

## Explicitly deferred

Authentication, payments, complex analytics, and features outside the support-memory scenario. Do not substitute fake local memory for the real Hindsight path. If cloud access is unavailable, document that blocker instead of claiming the acceptance checks passed.

## Current state and risks

The Streamlit UI and official SDK adapter now implement explicit ticket retain, customer-scoped recall, and cautious reflect flows. The local Python command was not launchable in the inspected environment, and no Hindsight credentials were configured. A real Cloud-backed retain → recall → reflect run remains unverified.
