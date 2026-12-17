# SupportRecall

![SupportRecall logo](assets/logo.png)

**An AI support agent that remembers, learns and responds with context.**

SupportRecall is a Python and Streamlit customer-support application built around Hindsight persistent memory. It is designed for representatives handling repeat issues: explicitly retain a resolved ticket, recall relevant history for a new issue, then use Hindsight reflect to prepare a contextual response that treats old resolutions as clues to verify.

> **Implementation status:** The Streamlit app and official `hindsight-client` calls are in the source. A local Python compile check passed and the headless Streamlit server returned HTTP 200. Interactive browser flows and credentialed Hindsight Cloud retain → recall → reflect behavior have not been verified in this package pass. There is no public deployment.

## Features

- Support Dashboard, AI Support Chat, Customer History, and About the Developer sections.
- Fictional Acme Retail and Northstar Supply examples; these are local preview records, not preloaded Hindsight memories.
- Explicit resolved-ticket retain form for problem, technical environment, root cause, resolution, and relevant context.
- Real SDK calls in `hindsight_service.py`: `retain`, customer-scoped `recall`, and cautious `reflect`.
- Separate derived Hindsight bank IDs per customer account.
- Retrieved recall results shown separately from reflect-generated chat responses, with operation states and clear errors.
- New chat clears the visible session transcript without deleting Hindsight memories.
- Local credentials loaded from environment or `.env`; secret and virtual-environment files are ignored by Git.

## Screenshots

Screenshots are not included yet. A headless browser capture could not be completed in this environment, so no illustrative or fabricated image is used here. Add genuine captures of the running Support Dashboard, AI Support Chat, and retrieved-memory panel under `docs/screenshots/` after a successful configured demo.

## Architecture

![SupportRecall architecture](assets/architecture.png)

```mermaid
flowchart LR
    UI[Streamlit app.py] --> SVC[hindsight_service.py]
    SVC --> SDK[Official hindsight-client]
    SDK --> BANK[Hindsight Cloud<br/>one derived bank per customer]
    UI --> SESSION[Per-customer Streamlit session state]
```

`app.py` owns the screens, session state, and loading/error presentation. `supportrecall/demo_data.py` contains fictional preview customers and profile content; `supportrecall/styles.py` holds shared styling. `hindsight_service.py` validates configuration, derives a customer bank ID, and wraps SDK calls. Hindsight memory is separate from the transient chat transcript.

Read [Architecture](docs/ARCHITECTURE.md) for data flow and limits.

## Technologies

- Python 3
- Streamlit
- Hindsight Cloud and the official [`hindsight-client` Python SDK](https://hindsight.vectorize.io/)
- `python-dotenv` for optional local `.env` loading

## Setup

From PowerShell in the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` locally and set values from your Hindsight Cloud account:

```dotenv
HINDSIGHT_API_KEY=your-real-key
HINDSIGHT_BASE_URL=https://api.hindsight.vectorize.io
HINDSIGHT_BANK_ID=supportrecall
```

Never commit `.env` or paste its values into public issues, screenshots, or documentation. `HINDSIGHT_BANK_ID` is used as a prefix; the service derives a distinct bank for each customer identifier and creates/updates it through the SDK before memory operations.

Start the application:

```powershell
streamlit run app.py
```

The interface starts without credentials, but Hindsight actions will show a configuration error. The first-time setup should retain a resolved ticket from **Customer History** before testing a new issue in **AI Support Chat**. The sample tickets are not automatically written to Hindsight.

## Hindsight workflow

1. In Customer History, review and explicitly retain a resolved ticket. The request includes customer ID, issue, environment, root cause when known, resolution, and context.
2. In AI Support Chat, submit a new issue. Recall runs in that customer's derived bank; returned memory text appears in the memory-insights panel.
3. Reflect prepares the response using the current issue and recalled context. Its instructions ask the representative to verify the current environment instead of treating an earlier fix as certain.

See [Demo Script](docs/DEMO_SCRIPT.md) for a reproducible walkthrough. Real Cloud output requires valid credentials, endpoint access, and a configured account.

## Developer and author

**Mandalaparthi Naga Srikar (MNS)** is a second-year B.Tech Computer Science and Engineering student at ACE Engineering College, India. He is a Gemini Student Ambassador in the Google Student Ambassador Program 2026 and an Incubation Cell Coordinator at ACE VentureX. His profile also lists participation in student innovation and entrepreneurship activities and experience organizing and contributing to college ideathons and technical events.

**Programming:** Python, Java, C, SQL.

**Computer science:** Data Structures, DBMS, Discrete Mathematics.

**Interests:** Artificial Intelligence, Machine Learning, Agentic AI, Quantum Computing.

**Personal brand:** MNS Tech Xplore.

- [GitHub](https://github.com/nagasrikarm-arch)
- [LinkedIn](https://www.linkedin.com/in/naga-srikar-mandalaparthi-1b70ba380/)
- [SupportRecall repository](https://github.com/nagasrikarm-arch/supportrecall-hindsight)
- Live demo: not available; no deployment has been completed.

**Project attribution:** SupportRecall is MNS's featured project. This profile describes the developer; the architecture and operation descriptions above describe the application code. A portfolio-ready entry is in [docs/PORTFOLIO_DESCRIPTION.md](docs/PORTFOLIO_DESCRIPTION.md).

## Documentation package

- [Architecture](docs/ARCHITECTURE.md)
- [Demo Script](docs/DEMO_SCRIPT.md)
- [Article Outline](docs/ARTICLE_OUTLINE.md)
- [Technical Article](docs/TECHNICAL_ARTICLE.md)
- [LinkedIn Post Draft](docs/LINKEDIN_POST.md)
- [Team Video Script](docs/TEAM_VIDEO_SCRIPT.md)
- [Portfolio Description](docs/PORTFOLIO_DESCRIPTION.md)
- [Final Submission Checklist](docs/FINAL_CHECKLIST.md)

## Limits and verification

The examples are fictional and the application has no authentication, roles, deletion/retention controls, or deployment configuration. Protect customer text when configuring a real service. Hindsight Cloud behavior has not been verified with credentials; no successful memory result, customer outcome, benchmark, or deployment is claimed. In this package pass, `compileall` completed and a headless Streamlit HTTP smoke check returned 200. Interactive browser behavior was not verified. A standard-library unittest checks that each service construction creates a fresh SDK client.

The project source and documentation are published on the public [`main` branch](https://github.com/nagasrikarm-arch/supportrecall-hindsight). No Streamlit Community Cloud deployment or public demo URL is available yet.
