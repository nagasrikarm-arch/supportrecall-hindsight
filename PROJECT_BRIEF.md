# PROJECT BRIEF: SupportRecall

## Project Name
SupportRecall

## Tagline
An AI support agent that remembers, learns and responds with context.

## Problem
Traditional customer support agents often lose context between conversations. Customers repeat previous issues, technical details and solutions.

## Solution
SupportRecall is a business-focused AI customer support agent using Hindsight for persistent memory.

## Main User
Customer support representatives handling recurring customer issues.

## Main Scenario
A customer previously experienced an OAuth login timeout. The issue was resolved by refreshing an expired token and clearing a stale session.

In a new conversation, the customer reports another login timeout. SupportRecall recalls the previous incident and provides a contextual response.

## Core Technology
- Python
- Streamlit
- Hindsight Cloud
- Official hindsight-client Python SDK
- LLM-based contextual response generation

## Required Memory Operations
1. RETAIN: Save resolved tickets.
2. RECALL: Retrieve related historical tickets.
3. REFLECT: Generate a contextual response from accumulated memories.

## Application Pages
1. Support Dashboard
2. AI Support Chat
3. Customer History
4. Retrieved Memory Panel
5. About the Project / Developer

## Design
- Minimal professional SaaS interface
- White background
- Soft purple and blue accents
- Clean typography
- Clear customer history and memory visibility
- Responsive layout

## Success Criteria
- A real ticket can be stored in Hindsight.
- A new conversation can retrieve the previous ticket.
- The AI can generate a response using relevant history.
- The interface visibly demonstrates the difference between an agent with and without persistent memory.
- The project runs locally and can be publicly deployed.

## Scope
Build a working six-hour MVP. Avoid authentication, payments, complex analytics and unnecessary features.

## Documentation
Include architecture, installation, setup, screenshots, testing and project limitations.