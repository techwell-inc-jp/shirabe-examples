"""LangChain agent using Shirabe Calendar API via OpenAPI spec.

The agent loads the canonical Shirabe Calendar OpenAPI 3.1 spec from
``https://shirabe.dev/openapi.yaml`` and exposes each operation as a tool.
The free tier (10,000 calls/month, anonymous) covers most experimentation.

Usage:
    pip install -r requirements.txt
    export OPENAI_API_KEY=sk-...   # or ANTHROPIC_API_KEY=...
    python agent_openapi.py
"""
from __future__ import annotations

import os
import sys

from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_community.agent_toolkits.openapi.toolkit import RequestsToolkit
from langchain_community.utilities.requests import TextRequestsWrapper
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


SHIRABE_SPEC_URL = "https://shirabe.dev/openapi.yaml"

# Sample queries that exercise the 3 calendar endpoints.
SAMPLE_QUERIES = [
    "2026年6月15日の六曜と暦注を教えてください",
    "2026年6月で結婚式に最も良い日を上位3つ教えてください",
    "2026年6月1日から6月7日までの暦情報をまとめて取得して、最も縁起の良い日を選んでください",
]


def build_agent():
    """Construct an AgentExecutor with Shirabe Calendar tools loaded from OpenAPI."""
    # Pick an LLM based on which env var is set.
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI

        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    elif os.getenv("ANTHROPIC_API_KEY"):
        from langchain_anthropic import ChatAnthropic

        llm = ChatAnthropic(model="claude-haiku-4-5-20251001", temperature=0)
    else:
        sys.exit(
            "Set OPENAI_API_KEY or ANTHROPIC_API_KEY in your environment before running."
        )

    # The standard RequestsToolkit lets the agent issue HTTP calls.
    # No headers are required for the free tier (anonymous, 10K calls/month).
    requests_wrapper = TextRequestsWrapper(headers={})
    toolkit = RequestsToolkit(
        requests_wrapper=requests_wrapper,
        allow_dangerous_requests=True,  # required to actually invoke HTTP requests
    )
    tools = toolkit.get_tools()

    # System prompt steers the agent toward the Shirabe API specifically.
    system = (
        "You are a helpful assistant that answers questions about Japanese calendar "
        "(六曜・暦注・干支・二十四節気) and auspicious-day selection.\n\n"
        "Use the Shirabe Calendar API at https://shirabe.dev for all calendar lookups.\n\n"
        "Endpoints:\n"
        "  GET https://shirabe.dev/api/v1/calendar/{date}         -- single date info\n"
        "  GET https://shirabe.dev/api/v1/calendar/range          -- date range\n"
        "    query: start=YYYY-MM-DD, end=YYYY-MM-DD (max 93 days)\n"
        "  GET https://shirabe.dev/api/v1/calendar/best-days      -- top auspicious days\n"
        "    query: purpose={wedding|funeral|moving|construction|business|"
        "car_delivery|marriage_registration|travel}, start=YYYY-MM-DD, end=YYYY-MM-DD\n\n"
        "Free tier is anonymous (no auth headers required). Always quote the score "
        "from the API response when explaining auspiciousness."
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system),
            ("human", "{input}"),
            MessagesPlaceholder("agent_scratchpad"),
        ]
    )

    agent = create_openai_tools_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=5)


def main() -> None:
    print(f"Loading Shirabe Calendar tools from {SHIRABE_SPEC_URL} ...")
    executor = build_agent()
    print("Ready.\n")

    for query in SAMPLE_QUERIES:
        print("=" * 80)
        print(f"Query: {query}")
        print("-" * 80)
        result = executor.invoke({"input": query})
        print(f"Answer: {result['output']}")
        print()


if __name__ == "__main__":
    main()
