"""Unit tests for cost center MCP tools via mcp-mock.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

# Ensure app/ is on sys.path
APP_DIR = Path(__file__).parent.parent / "app"
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _load_mock() -> dict:
    mock_file = Path(__file__).parent.parent / "mcp-mock.json"
    return json.loads(mock_file.read_text())


# ---------------------------------------------------------------------------
# Tool: list_a_costcenter_2_for_sap_self
# ---------------------------------------------------------------------------

class TestListCostCenters:
    """Tests for the list cost centers tool."""

    def test_mock_response_has_results(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-ce-costcenter-0001"]["tools"]["list_a_costcenter_2_for_sap_self"]
        assert "mock_response" in tool
        assert "results" in tool["mock_response"]
        assert len(tool["mock_response"]["results"]) >= 1

    def test_mock_result_has_expected_fields(self):
        mock = _load_mock()
        result = mock["servers"]["sap-s4-ce-costcenter-0001"]["tools"]["list_a_costcenter_2_for_sap_self"]["mock_response"]["results"][0]
        assert "ControllingArea" in result
        assert "CostCenter" in result
        assert "ValidityEndDate" in result
        assert "CostCtrResponsiblePersonName" in result

    def test_input_schema_allows_filter(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-ce-costcenter-0001"]["tools"]["list_a_costcenter_2_for_sap_self"]
        assert "filter" in tool["input_schema"]["properties"]

    def test_input_schema_allows_top(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-ce-costcenter-0001"]["tools"]["list_a_costcenter_2_for_sap_self"]
        assert "top" in tool["input_schema"]["properties"]


# ---------------------------------------------------------------------------
# Tool: get_a_costcenter_2_for_sap_self
# ---------------------------------------------------------------------------

class TestGetCostCenter:
    """Tests for the get single cost center tool."""

    def test_mock_response_is_dict(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-ce-costcenter-0001"]["tools"]["get_a_costcenter_2_for_sap_self"]
        assert isinstance(tool["mock_response"], dict)

    def test_mock_response_has_required_keys(self):
        mock = _load_mock()
        result = mock["servers"]["sap-s4-ce-costcenter-0001"]["tools"]["get_a_costcenter_2_for_sap_self"]["mock_response"]
        assert "ControllingArea" in result
        assert "CostCenter" in result

    def test_input_schema_requires_controlling_area(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-ce-costcenter-0001"]["tools"]["get_a_costcenter_2_for_sap_self"]
        assert "ControllingArea" in tool["input_schema"].get("required", [])


# ---------------------------------------------------------------------------
# Tool: list_costcenterhierarchy_for_sap_self
# ---------------------------------------------------------------------------

class TestListHierarchy:
    """Tests for the list cost center hierarchies tool."""

    def test_mock_response_has_results(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-ce-costcenterhierarchy-0001"]["tools"]["list_costcenterhierarchy_for_sap_self"]
        assert "results" in tool["mock_response"]
        assert len(tool["mock_response"]["results"]) >= 1

    def test_hierarchy_has_expected_fields(self):
        mock = _load_mock()
        result = mock["servers"]["sap-s4-ce-costcenterhierarchy-0001"]["tools"]["list_costcenterhierarchy_for_sap_self"]["mock_response"]["results"][0]
        assert "HierarchyID" in result
        assert "HierarchyName" in result
        assert "ControllingArea" in result


# ---------------------------------------------------------------------------
# Tool: list_costcenterhierarchynode_for_sap_self
# ---------------------------------------------------------------------------

class TestListHierarchyNodes:
    """Tests for the list hierarchy nodes tool."""

    def test_mock_response_has_nodes(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-ce-costcenterhierarchy-0001"]["tools"]["list_costcenterhierarchynode_for_sap_self"]
        assert "results" in tool["mock_response"]
        assert len(tool["mock_response"]["results"]) >= 1

    def test_node_has_hierarchy_id(self):
        mock = _load_mock()
        node = mock["servers"]["sap-s4-ce-costcenterhierarchy-0001"]["tools"]["list_costcenterhierarchynode_for_sap_self"]["mock_response"]["results"][0]
        assert "HierarchyID" in node
        assert "NodeID" in node


# ---------------------------------------------------------------------------
# Tool: list_a_controllingarea_for_api_controllingarea_srv
# ---------------------------------------------------------------------------

class TestListControllingAreas:
    """Tests for the list controlling areas tool."""

    def test_mock_response_has_results(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-controllingarea-srv"]["tools"]["list_a_controllingarea_for_api_controllingarea_srv"]
        assert "results" in tool["mock_response"]
        assert len(tool["mock_response"]["results"]) >= 1

    def test_controlling_area_has_required_fields(self):
        mock = _load_mock()
        result = mock["servers"]["sap-s4-controllingarea-srv"]["tools"]["list_a_controllingarea_for_api_controllingarea_srv"]["mock_response"]["results"][0]
        assert "ControllingArea" in result
        assert "ControllingAreaName" in result


# ---------------------------------------------------------------------------
# Tool: get_a_controllingarea_for_api_controllingarea_srv
# ---------------------------------------------------------------------------

class TestGetControllingArea:
    """Tests for the get single controlling area tool."""

    def test_mock_response_has_controlling_area(self):
        mock = _load_mock()
        result = mock["servers"]["sap-s4-controllingarea-srv"]["tools"]["get_a_controllingarea_for_api_controllingarea_srv"]["mock_response"]
        assert "ControllingArea" in result

    def test_input_schema_requires_controlling_area(self):
        mock = _load_mock()
        tool = mock["servers"]["sap-s4-controllingarea-srv"]["tools"]["get_a_controllingarea_for_api_controllingarea_srv"]
        assert "ControllingArea" in tool["input_schema"].get("required", [])
