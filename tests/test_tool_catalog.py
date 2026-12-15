#!/usr/bin/env python3
"""Ensure documentation and core selection cover Xcode 27.1 and 27.3 catalogs."""

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_27_1 = {
    "AddEntitlement", "AddInfoPlist", "BuildProject",
    "DeviceInteractionEndSession", "DeviceInteractionInstallAndRun", "DeviceInteractionStartSession",
    "DeviceInteractionStartWorkspaceSession", "DeviceInteractionSynthesize", "DocumentationSearch",
    "GetBuildLog", "GetConsoleOutput", "GetCrashIssueLogs", "GetFieldPerformanceIssueLogs",
    "GetFileCompilerFlags", "GetTargetBuildSettings", "GetTestList", "GetTopCrashIssues",
    "GetTopFieldPerformanceIssues", "InvokeDebuggerCommand", "LocalizationPlanner", "RenderPreview",
    "RunAllTests", "RunCodeSnippet", "RunProject", "RunSomeTests", "StopProject",
    "StringCatalogContext", "StringCatalogEdit", "StringCatalogRead", "UpdateFileCompilerFlags",
    "UpdateTargetBuildSetting", "XcodeCloseWorkspace", "XcodeGlob", "XcodeGrep", "XcodeLS",
    "XcodeListRunDestinations", "XcodeListSchemes", "XcodeListTargets", "XcodeListTemplates",
    "XcodeListTestPlans", "XcodeListWorkspaces", "XcodeMV", "XcodeMakeDir", "XcodeNewProject",
    "XcodeNewTarget", "XcodeOpenWorkspace", "XcodeRM", "XcodeRead", "XcodeRefreshCodeIssuesInFile",
    "XcodeSwitchRunDestination", "XcodeSwitchScheme", "XcodeSwitchTestPlan", "XcodeUpdate", "XcodeWrite",
}
REMOVED_IN_27_3 = {
    "StringCatalogContext", "StringCatalogEdit", "XcodeGlob", "XcodeGrep", "XcodeLS",
    "XcodeMV", "XcodeMakeDir", "XcodeRead", "XcodeUpdate", "XcodeWrite",
}
ADDED_IN_27_3 = {
    "GetCodeCoverage", "LocalizationStatus", "StringCatalogReadMetadata",
    "StringCatalogTranslationContext", "StringCatalogWriteStrings",
    "StringCatalogWriteTranslation", "XcodeMessageSend",
}
EXPECTED_27_3 = (EXPECTED_27_1 - REMOVED_IN_27_3) | ADDED_IN_27_3
assert len(EXPECTED_27_1) == 54
assert len(EXPECTED_27_3) == 51
text = (ROOT / "docs" / "XCODE_MCP.md").read_text(encoding="utf-8")
documented = set(re.findall(r"`([A-Za-z]+)`", text))
missing = sorted((EXPECTED_27_1 | EXPECTED_27_3) - documented)
assert not missing, f"Tools missing from documentation: {missing}"
manifest = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
assert "scripts/xcode_mcp.py" in manifest["files"]
assert "bin/xcode_mcp_server.py" in manifest["files"]
assert "lib/mcp_stdio.py" in manifest["files"]
assert "docs/XCODE_MCP.md" in manifest["files"]
assert "xcode_tool_search" in text
assert "notifications/tools/list_changed" in text
assert "lib/tool-router.js" not in manifest["files"]
sys.path.insert(0, str(ROOT / "bin"))
from xcode_mcp_server import select_base_tools

core_27_1 = select_base_tools({name: {} for name in EXPECTED_27_1})
core_27_3 = select_base_tools({name: {} for name in EXPECTED_27_3})
assert len(core_27_1) == 10
assert len(core_27_3) == 10
assert {"XcodeRead", "XcodeGrep", "XcodeGlob"}.issubset(core_27_1)
assert not ({"XcodeRead", "XcodeGrep", "XcodeGlob"} & set(core_27_3))
assert {"XcodeRefreshCodeIssuesInFile", "XcodeListRunDestinations", "RunProject"}.issubset(core_27_3)
print("Xcode 27.1 (54 tools), 27.3 (51 tools), docs and adaptive core selection: OK")
