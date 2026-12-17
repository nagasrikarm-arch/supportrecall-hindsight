# Technical Article Outline

**Working title:** “How Hindsight Helped My Support Agent Remember Customers”

**Target length:** 1,200–1,500 words. First person. Do not mention a hackathon.

1. **Opening: support agents lose continuity** (100–140 words)  
   Introduce repeated customer issues and context that disappears between tickets.
2. **Why persistent memory belongs in the workflow** (130–170 words)  
   Explain the distinction between storing/retrieving accumulated experience and treating every issue as new. Link to [Hindsight's open-source project](https://github.com/vectorize-io/hindsight), its [open-source overview](https://hindsight.vectorize.io/), and the [agent-memory explainer](https://vectorize.io/what-is-agent-memory).
3. **What SupportRecall is** (100–140 words)  
   Describe the actual Streamlit screens and fictional Acme Retail demo data. Do not imply real customer use.
4. **Architecture from UI to Hindsight** (150–200 words)  
   Cover `app.py`, `hindsight_service.py`, cached SDK client, environment configuration, per-customer bank derivation, and Streamlit session state.
5. **Retain: writing a resolved ticket** (160–200 words)  
   Include the actual `retain()` snippet. Explain fields, context, metadata, explicit user submission, and success/error behavior.
6. **Recall: searching the correct customer bank** (140–180 words)  
   Include the actual `recall()` snippet. Describe actual `.results` rendering and empty/error states.
7. **Reflect: answer with context and caution** (150–190 words)  
   Include the actual `reflect()` call. Explain the prompt's uncertainty and verification guidance; source references are displayed when returned.
8. **Before-and-after OAuth timeout scenario** (120–160 words)  
   Explain the fictional expired-token/stale-session case as an illustrative flow, not a measured result. Say the live Cloud sequence remains unverified until credentials are configured.
9. **Technical lessons and limits** (150–190 words)  
   Cover separation by customer bank, no seeded fake memories, durable memory vs transcript state, error truthfulness, no auth/deletion/production deployment, and the unverified integration.
10. **Closing** (60–90 words)  
    Summarize why the retain/recall/reflect pattern is useful and state the next verification step.

**Evidence rule:** Code excerpts must match `hindsight_service.py`. Do not add benchmark numbers, customer outcomes, or successful live Cloud results.
