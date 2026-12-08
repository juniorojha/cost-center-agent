"""Integration test: end-to-end agent flow with mocked LLM and MCP tools."""

from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

APP_DIR = Path(__file__).parent.parent / "app"
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))


def _make_llm_response(content: str):
    """Build a minimal mock LangChain AIMessage-like object."""
    msg = MagicMock()
    msg.content = content
    return msg


@pytest.mark.asyncio
async def test_agent_returns_completed_response():
    """Integration: agent.invoke() completes successfully with mocked LLM + tools."""
    from agent import SampleAgent

    mock_tool = MagicMock()
    mock_tool.name = "list_a_costcenter_2_for_sap_self"
    mock_tool.description = "List cost centers"

    mock_response_msg = _make_llm_response(
        "Here are the cost centers in controlling area 1000: CC-10001000 (Corporate IT, responsible: John Smith), CC-10002000 (Finance, responsible: Jane Doe)."
    )

    with patch("mcp_providers.agw.get_mcp_tools", AsyncMock(return_value=[mock_tool])):
        with patch("langchain.agents.create_agent") as mock_create_agent:
            mock_graph = MagicMock()
            mock_graph.ainvoke = AsyncMock(
                return_value={"messages": [mock_response_msg]}
            )
            mock_create_agent.return_value = mock_graph

            agent = SampleAgent()
            result = await agent.invoke(
                query="List all cost centers in controlling area 1000",
                context_id="test-context-1",
                tools=[mock_tool],
            )

    assert result.status == "completed"
    assert result.message


@pytest.mark.asyncio
async def test_agent_handles_no_tools_gracefully():
    """Integration: agent handles empty tool list without crashing."""
    from agent import SampleAgent

    mock_response_msg = _make_llm_response(
        "I'm sorry, but MCP tools are currently unavailable. Please try again later."
    )

    with patch("langchain.agents.create_agent") as mock_create_agent:
        mock_graph = MagicMock()
        mock_graph.ainvoke = AsyncMock(
            return_value={"messages": [mock_response_msg]}
        )
        mock_create_agent.return_value = mock_graph

        agent = SampleAgent()
        result = await agent.invoke(
            query="List cost centers",
            context_id="test-context-2",
            tools=[],
        )

    assert result.status == "completed"
    assert result.message


@pytest.mark.asyncio
async def test_agent_milestone_m1_achieved_for_cost_center_query():
    """Integration: M1 milestone is logged for a cost center query."""
    from agent import SampleAgent

    mock_response_msg = _make_llm_response("Found 2 cost centers.")
    mock_graph = MagicMock()
    mock_graph.ainvoke = AsyncMock(return_value={"messages": [mock_response_msg]})

    agent = SampleAgent()

    with patch.object(agent, "_create_graph", return_value=mock_graph), \
         patch("agent.logger") as mock_logger:
        await agent._run_agent(
            query="Show all cost centers in controlling area 1000",
            context_id="test-context-3",
            tools=[],
        )
        log_calls = [str(call) for call in mock_logger.info.call_args_list]
        assert any("M1.achieved" in call for call in log_calls), \
            f"Expected M1.achieved in logs but got: {log_calls}"


@pytest.mark.asyncio
async def test_agent_milestone_m4_delivered():
    """Integration: M4 milestone is logged when response is delivered."""
    from agent import SampleAgent

    mock_response_msg = _make_llm_response("Cost center 10001000 is managed by John Smith.")
    mock_graph = MagicMock()
    mock_graph.ainvoke = AsyncMock(return_value={"messages": [mock_response_msg]})

    agent = SampleAgent()

    with patch.object(agent, "_create_graph", return_value=mock_graph), \
         patch("agent.logger") as mock_logger:
        result = await agent._run_agent(
            query="cost center details",
            context_id="test-context-4",
            tools=[],
        )
        log_calls = [str(call) for call in mock_logger.info.call_args_list]
        assert any("M4.achieved" in call for call in log_calls), \
            f"Expected M4.achieved in logs but got: {log_calls}"

    assert result["response"]
