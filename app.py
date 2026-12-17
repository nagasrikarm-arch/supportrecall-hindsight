"""SupportRecall Streamlit application with real Hindsight Cloud operations."""

from __future__ import annotations

from typing import Any

import streamlit as st

from hindsight_service import (
    HindsightConfigurationError,
    HindsightService,
    HindsightSettings,
    create_hindsight_client,
)
from supportrecall.demo_data import CUSTOMERS, DEVELOPER, Customer, SAMPLE_CHAT, Ticket
from supportrecall.styles import apply_styles


st.set_page_config(
    page_title="SupportRecall · Support workspace",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_styles()


@st.cache_resource(show_spinner=False)
def get_cached_service(api_key: str, base_url: str, bank_prefix: str) -> HindsightService:
    """Reuse the SDK connection across Streamlit reruns."""
    settings = HindsightSettings(api_key=api_key, base_url=base_url, bank_prefix=bank_prefix)
    return HindsightService(create_hindsight_client(settings), settings)


def get_service() -> HindsightService:
    settings = HindsightSettings.from_environment()
    return get_cached_service(settings.api_key, settings.base_url, settings.bank_prefix)


def init_state() -> None:
    defaults: dict[str, Any] = {
        "selected_customer": "Acme Retail",
        "active_page": "AI Support Chat",
        "selected_ticket": "SR-1042",
        "messages_by_customer": {},
        "operations_by_customer": {},
        "memories_by_customer": {},
        "errors_by_customer": {},
        "clear_notice": False,
        "retained_tickets_by_customer": {},
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
    for customer in CUSTOMERS.values():
        st.session_state.messages_by_customer.setdefault(
            customer.account_id, list(SAMPLE_CHAT)
        )
        st.session_state.operations_by_customer.setdefault(
            customer.account_id,
            {
                "retain": {"state": "idle", "message": "No retain operation run."},
                "recall": {"state": "idle", "message": "No recall operation run."},
                "reflect": {"state": "idle", "message": "No reflect operation run."},
            },
        )
        st.session_state.memories_by_customer.setdefault(customer.account_id, [])
        st.session_state.errors_by_customer.setdefault(customer.account_id, "")
        st.session_state.retained_tickets_by_customer.setdefault(customer.account_id, [])


def current_customer() -> Customer:
    return CUSTOMERS[st.session_state.selected_customer]


def customer_key(customer: Customer) -> str:
    return customer.account_id


def select_ticket(ticket_id: str) -> None:
    st.session_state.selected_ticket = ticket_id
    st.session_state.active_page = "Customer History"


def clear_conversation(customer_id: str) -> None:
    """Clear only the visible conversation; Hindsight memory remains persistent."""
    st.session_state.messages_by_customer[customer_id] = list(SAMPLE_CHAT)
    st.session_state.errors_by_customer[customer_id] = ""
    st.session_state.chat_prompt = ""
    st.session_state.clear_notice = True


def safe_error(exc: Exception) -> str:
    message = str(exc).strip() or exc.__class__.__name__
    try:
        api_key = HindsightSettings.from_environment().api_key
        if api_key:
            message = message.replace(api_key, "[redacted]")
    except HindsightConfigurationError:
        pass
    return message


def operation_status(customer: Customer, name: str, state: str, message: str) -> None:
    st.session_state.operations_by_customer[customer_key(customer)][name] = {
        "state": state,
        "message": message,
    }


def run_support_turn(customer: Customer, prompt: str) -> None:
    key = customer_key(customer)
    messages = st.session_state.messages_by_customer[key]
    messages.append({"role": "user", "content": prompt})
    st.session_state.errors_by_customer[key] = ""
    st.session_state.memories_by_customer[key] = []
    operation_status(customer, "recall", "running", "Searching this customer's memory bank…")
    operation_status(customer, "reflect", "idle", "Waiting for recall to complete.")

    try:
        service = get_service()
        with st.spinner("Recalling relevant customer incidents from Hindsight…"):
            memories = service.recall_incidents(
                customer_id=customer.account_id,
                customer_name=customer.name,
                query=prompt,
            )
        st.session_state.memories_by_customer[key] = memories
        operation_status(
            customer,
            "recall",
            "success",
            f"Recall complete · {len(memories)} matching memory item(s).",
        )
    except Exception as exc:  # API/network errors are shown in the UI.
        operation_status(customer, "recall", "error", "Recall failed.")
        st.session_state.errors_by_customer[key] = (
            "Hindsight recall failed: " + safe_error(exc)
        )
        return

    operation_status(customer, "reflect", "running", "Preparing a cautious, context-aware response…")
    try:
        with st.spinner("Reflecting over the retrieved history…"):
            answer = service.reflect_on_issue(
                customer_id=customer.account_id,
                customer_name=customer.name,
                issue=prompt,
                recalled=memories,
            )
        messages.append(
            {
                "role": "assistant",
                "content": answer.text,
                "based_on": answer.based_on,
                "had_memories": bool(memories),
            }
        )
        operation_status(customer, "reflect", "success", "Reflect complete · response received from Hindsight.")
    except Exception as exc:
        operation_status(customer, "reflect", "error", "Reflect failed.")
        st.session_state.errors_by_customer[key] = (
            "Hindsight recall succeeded, but reflect failed: " + safe_error(exc)
        )


def retain_ticket(customer: Customer, ticket: Ticket, fields: dict[str, str]) -> None:
    operation_status(customer, "retain", "running", f"Retaining {ticket.ticket_id} in Hindsight…")
    try:
        service = get_service()
        with st.spinner("Retaining resolved ticket in Hindsight…"):
            service.retain_resolved_ticket(
                customer_id=customer.account_id,
                customer_name=customer.name,
                ticket_id=ticket.ticket_id,
                problem=fields["problem"],
                technical_environment=fields["environment"],
                root_cause=fields["root_cause"],
                resolution=fields["resolution"],
                relevant_context=fields["context"],
            )
        retained = st.session_state.retained_tickets_by_customer[customer_key(customer)]
        if ticket.ticket_id not in retained:
            retained.append(ticket.ticket_id)
        operation_status(customer, "retain", "success", f"{ticket.ticket_id} retained successfully by Hindsight.")
        st.session_state.errors_by_customer[customer_key(customer)] = ""
    except Exception as exc:
        operation_status(customer, "retain", "error", "Retain failed.")
        st.session_state.errors_by_customer[customer_key(customer)] = (
            "Hindsight retain failed: " + safe_error(exc)
        )


def render_sidebar() -> str:
    with st.sidebar:
        st.markdown(
            '<div class="sr-brand"><div class="sr-brand-mark" aria-hidden="true">S</div>'
            '<div><div class="sr-brand-name">SupportRecall</div>'
            '<div class="sr-brand-caption">Customer support workspace</div></div></div>',
            unsafe_allow_html=True,
        )
        st.markdown('<div class="sr-eyebrow">Workspace</div>', unsafe_allow_html=True)
        page = st.radio(
            "Workspace pages",
            ("Support Dashboard", "AI Support Chat", "Customer History", "About the Developer"),
            key="active_page",
            label_visibility="collapsed",
        )
        st.markdown("---")
        st.markdown('<div class="sr-eyebrow">Customer</div>', unsafe_allow_html=True)
        customer_name = st.selectbox(
            "Select customer",
            tuple(CUSTOMERS),
            key="selected_customer",
            label_visibility="collapsed",
        )
        customer = CUSTOMERS[customer_name]
        st.markdown(
            f'<div class="sr-card"><div class="sr-customer"><div class="sr-avatar">{customer.initials}</div>'
            f'<div><strong>{customer.name}</strong><div class="sr-muted">{customer.segment}</div>'
            f'<div class="sr-muted">Customer ID {customer.account_id}</div></div></div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(" ")
        st.markdown('<div class="sr-eyebrow">Previous tickets · sample records</div>', unsafe_allow_html=True)
        for ticket in customer.tickets:
            st.button(
                f"{ticket.ticket_id} · {ticket.subject}",
                key=f"ticket_{customer.account_id}_{ticket.ticket_id}",
                use_container_width=True,
                type="secondary" if st.session_state.selected_ticket != ticket.ticket_id else "primary",
                on_click=select_ticket,
                args=(ticket.ticket_id,),
            )
        try:
            HindsightSettings.from_environment()
            st.markdown('<div class="sr-status"><span class="sr-status-dot" style="background:#4e9a68"></span><span><strong>Credentials configured</strong><br>Cloud connection not yet verified</span></div>', unsafe_allow_html=True)
        except HindsightConfigurationError as exc:
            st.markdown('<div class="sr-status"><span class="sr-status-dot"></span><span><strong>Hindsight needs setup</strong><br>Credentials or bank prefix missing</span></div>', unsafe_allow_html=True)
            st.caption(str(exc))
        st.caption("Ticket examples are fictional. They are retained only when you explicitly submit a retain action.")
    return page


def render_page_header(title: str, subtitle: str) -> None:
    st.markdown(f'<div class="sr-title">{title}</div><div class="sr-muted">{subtitle}</div>', unsafe_allow_html=True)


def render_operation_row(label: str, operation: dict[str, str]) -> None:
    state = operation["state"]
    icon = {"idle": "○", "running": "◌", "success": "✓", "error": "!"}.get(state, "○")
    st.markdown(
        f'<div class="sr-step"><span class="sr-step-icon" aria-hidden="true">{icon}</span>'
        f'<span><strong>{label}</strong><br><span class="sr-muted">{operation["message"]}</span></span></div>',
        unsafe_allow_html=True,
    )


def render_memory_panel(customer: Customer) -> None:
    key = customer_key(customer)
    operations = st.session_state.operations_by_customer[key]
    memories = st.session_state.memories_by_customer[key]
    with st.container(border=True):
        st.markdown("#### Hindsight memory insights")
        try:
            HindsightSettings.from_environment()
            st.info("Credentials configured · operation results below are from actual SDK calls.", icon="🔐")
        except HindsightConfigurationError:
            st.warning("Not configured · memory operations are unavailable.", icon="⚠️")
        st.markdown('<div class="sr-eyebrow">Operation status</div>', unsafe_allow_html=True)
        render_operation_row("Retain · resolved ticket", operations["retain"])
        render_operation_row("Recall · related incidents", operations["recall"])
        render_operation_row("Reflect · contextual response", operations["reflect"])
        st.divider()
        st.markdown('<div class="sr-eyebrow">Retrieved memory content</div>', unsafe_allow_html=True)
        recall_state = operations["recall"]["state"]
        if recall_state == "success" and memories:
            for index, memory in enumerate(memories, start=1):
                with st.container(border=True):
                    st.caption(f"Retrieved item {index} · {memory.memory_type}")
                    st.write(memory.text)
        elif recall_state == "success":
            st.info("Recall completed. Hindsight returned no matching memories for this issue.")
        elif recall_state == "error":
            st.error("Retrieved memories are unavailable because recall failed.")
        else:
            st.caption("Send a customer issue to retrieve related memories from this customer's Hindsight bank.")
        st.caption("Memories remain in Hindsight when the visible conversation is cleared.")


def render_customer_context(customer: Customer) -> None:
    with st.container(border=True):
        st.markdown('<div class="sr-eyebrow">Customer context</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="sr-customer" style="margin:.6rem 0"><div class="sr-avatar">{customer.initials}</div><strong>{customer.name}</strong></div>', unsafe_allow_html=True)
        st.markdown('<div class="sr-muted">Recent tickets · local examples</div>', unsafe_allow_html=True)
        for ticket in customer.tickets[:3]:
            st.markdown(f'<div class="sr-memory-item"><span class="sr-ticket-id">{ticket.ticket_id}</span><br><strong>{ticket.subject}</strong><br><span class="sr-muted">{ticket.updated}</span></div>', unsafe_allow_html=True)


def render_chat(customer: Customer) -> None:
    key = customer_key(customer)
    left, center, right = st.columns([1.1, 2.5, 1.2], gap="medium")
    with left:
        render_customer_context(customer)
    with center:
        render_page_header("AI Support Chat", "Describe the current issue to recall prior incidents and prepare a careful response.")
        st.markdown(" ")
        st.markdown('<div class="sr-chat-note"><strong>Acme Retail demo</strong> · Fictional ticket records are not Hindsight memories until explicitly retained.</div>', unsafe_allow_html=True)
        messages = st.session_state.messages_by_customer[key]
        chat_box = st.container(height=405, border=True)
        with chat_box:
            for message in messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
                    if message.get("based_on"):
                        with st.expander("Hindsight reflect sources"):
                            for source in message["based_on"]:
                                st.write(source)
                    elif message.get("role") == "assistant" and "had_memories" in message:
                        if message["had_memories"]:
                            st.caption("Response generated by Hindsight reflect using customer-scoped history. Verify before applying an earlier fix.")
                        else:
                            st.caption("Hindsight found no relevant history; this response does not claim a prior incident.")
        if st.session_state.errors_by_customer[key]:
            st.error(st.session_state.errors_by_customer[key])
        with st.form("support_chat_form", clear_on_submit=True, border=False):
            st.caption("Submitting an issue sends its text and this customer ID to the configured Hindsight Cloud bank.")
            prompt = st.text_area(
                "Customer issue",
                placeholder='For example: “Our employees are experiencing login timeouts again.”',
                height=74,
                label_visibility="collapsed",
                key="chat_prompt",
            )
            submit_col, clear_col, _ = st.columns([1.2, 1.1, 2.7])
            submitted = submit_col.form_submit_button("Recall & respond", type="primary", use_container_width=True)
            clear_col.form_submit_button(
                "New chat",
                use_container_width=True,
                on_click=clear_conversation,
                args=(key,),
            )
        if submitted:
            if not prompt.strip():
                st.warning("Enter the customer issue before submitting.")
            else:
                run_support_turn(customer, prompt.strip())
                st.rerun()
        if st.session_state.pop("clear_notice", False):
            st.toast("New conversation started. Hindsight memories were preserved.")
    with right:
        render_memory_panel(customer)


def retain_button(customer: Customer, ticket: Ticket) -> None:
    key = customer_key(customer)
    already_retained = ticket.ticket_id in st.session_state.retained_tickets_by_customer[key]
    with st.form(f"retain_{key}_{ticket.ticket_id}", border=False):
        st.caption("Review the sample details. Submitting sends these fields to Hindsight.")
        problem = st.text_area("Problem description", value=ticket.summary, key=f"problem_{key}_{ticket.ticket_id}")
        environment = st.text_input("Technical environment", value=ticket.technical_environment, key=f"env_{key}_{ticket.ticket_id}")
        root_cause = st.text_input("Root cause (if established)", value=ticket.root_cause, key=f"cause_{key}_{ticket.ticket_id}")
        resolution = st.text_area("Resolution", value=ticket.resolution, key=f"resolution_{key}_{ticket.ticket_id}")
        context = st.text_area("Relevant context", value=ticket.relevant_context, key=f"context_{key}_{ticket.ticket_id}")
        submitted = st.form_submit_button(
            "Retain resolved ticket in Hindsight" if not already_retained else "Retained this session",
            type="primary" if not already_retained else "secondary",
            disabled=already_retained,
            use_container_width=True,
        )
    if submitted:
        retain_ticket(
            customer,
            ticket,
            {
                "problem": problem,
                "environment": environment,
                "root_cause": root_cause,
                "resolution": resolution,
                "context": context,
            },
        )
        st.rerun()


def render_dashboard(customer: Customer) -> None:
    render_page_header("Support Dashboard", "Resolve recurring issues with verified customer memory.")
    st.markdown(" ")
    a, b, c = st.columns(3)
    for column, label, value, note in (
        (a, "Selected account", customer.name, f"Customer ID {customer.account_id}"),
        (b, "Prior support tickets", str(len(customer.tickets)), "Fictional examples · retain explicitly"),
        (c, "Memory scope", "Customer isolated", "Separate Hindsight bank per customer"),
    ):
        with column:
            st.markdown(f'<div class="sr-card"><div class="sr-eyebrow">{label}</div><div style="font-size:1.3rem;font-weight:750;margin:.35rem 0">{value}</div><div class="sr-muted">{note}</div></div>', unsafe_allow_html=True)
    st.markdown(" ")
    main, side = st.columns([1.65, 1], gap="large")
    with main:
        st.markdown("#### Recent resolved tickets")
        for ticket in customer.tickets:
            with st.container(border=True):
                id_col, body_col, status_col = st.columns([.85, 2.6, .8])
                id_col.markdown(f"**{ticket.ticket_id}**")
                body_col.markdown(f"**{ticket.subject}**  \n{ticket.summary}")
                status_col.markdown('<span class="sr-pill">Resolved</span>', unsafe_allow_html=True)
                st.caption(f"{ticket.category} · Updated {ticket.updated} · Fictional example")
    with side:
        st.markdown("#### Memory readiness")
        try:
            settings = HindsightSettings.from_environment()
            st.info("Credentials set · Cloud connection will be verified by the next operation.", icon="🔐")
            st.caption(f"A separate customer bank is derived from the configured prefix `{settings.bank_prefix}`.")
        except HindsightConfigurationError as exc:
            st.warning(str(exc), icon="⚠️")
        st.info("Retain a resolved sample ticket, then submit a related new issue in AI Support Chat to verify persistent recall.")


def render_history(customer: Customer) -> None:
    render_page_header("Customer History", f"Resolved support cases for {customer.name}.")
    st.markdown(" ")
    st.info("These are fictional local examples. They enter Hindsight only after you explicitly submit the retain form.")
    for ticket in customer.tickets:
        with st.container(border=True):
            col_a, col_b = st.columns([3, 1])
            col_a.markdown(f"**{ticket.subject}** · `{ticket.ticket_id}`")
            col_b.markdown('<span class="sr-pill">Resolved</span>', unsafe_allow_html=True)
            st.caption(f"{ticket.category} · {ticket.updated}")
            st.write(ticket.summary)
            with st.expander("Review details and retain ticket"):
                st.write(f"**Root cause:** {ticket.root_cause or 'Not established'}")
                st.write(f"**Resolution:** {ticket.resolution}")
                retain_button(customer, ticket)
    status = st.session_state.operations_by_customer[customer_key(customer)]["retain"]
    if status["state"] == "success":
        st.success(status["message"])
    elif status["state"] == "error":
        st.error(st.session_state.errors_by_customer[customer_key(customer)])


def render_about() -> None:
    render_page_header("About the Developer", "MNS · MNS Tech Xplore · Developer profile and project contribution.")
    st.markdown(" ")
    left, right = st.columns([1, 2], gap="large")
    with left:
        with st.container(border=True):
            st.markdown('<div class="sr-profile-mark" style="margin:0 auto 1rem">MNS</div>', unsafe_allow_html=True)
            st.markdown("### Mandalaparthi Naga Srikar")
            st.caption("MNS · MNS Tech Xplore")
            st.markdown("**Education**")
            st.write(f"{DEVELOPER['role']}  \n{DEVELOPER['institution']}  \n{DEVELOPER['graduation']} · CGPA {DEVELOPER['cgpa']}")
            st.link_button("GitHub profile", DEVELOPER["github"], use_container_width=True)
            st.link_button("LinkedIn profile", DEVELOPER["linkedin"], use_container_width=True)
    with right:
        with st.container(border=True):
            st.markdown("### Developer profile")
            st.markdown("**Programming**  \n" + " · ".join(DEVELOPER["skills"][:4]))
            st.markdown("**Computer science**  \n" + " · ".join(DEVELOPER["skills"][4:]))
            st.markdown("**Interests**  \n" + " · ".join(DEVELOPER["interests"]))
            st.markdown("**Leadership and campus experience**")
            for item in DEVELOPER["achievements"]:
                st.markdown(f"- {item}")
        st.markdown(" ")
        with st.container(border=True):
            st.markdown("### Personal project contribution")
            st.markdown("**SupportRecall** is MNS’s featured project: an AI customer support agent using Hindsight persistent memory.")
            st.write("The application brings together a Python and Streamlit support interface with the official Hindsight Python SDK. Its technical workflow retains resolved tickets, recalls customer-scoped history, and uses reflect to prepare a contextual response that treats earlier resolutions as clues to verify.")
            st.markdown("**Technologies**  \nPython · Streamlit · Hindsight · LLMs")
            st.caption("The code includes the SDK integration flow. Live Hindsight Cloud behavior has not yet been verified with credentials.")
        st.caption("No phone number, private email, or other personal contact details are displayed.")


def main() -> None:
    init_state()
    page = render_sidebar()
    customer = current_customer()
    if page == "Support Dashboard":
        render_dashboard(customer)
    elif page == "Customer History":
        render_history(customer)
    elif page == "About the Developer":
        render_about()
    else:
        render_chat(customer)


if __name__ == "__main__":
    main()
