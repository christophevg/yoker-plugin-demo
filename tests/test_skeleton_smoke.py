"""Smoke tests for the yoker-plugin-demo reference skeleton.

Per the DEC-23 extraction ruling, this repo carries NO behavioral suite —
the plugin *machinery* is tested by yoker-core (synthetic fixtures) and
yoker-cli. This suite is a CI smoke wrapper only: it answers one question —

    "does this reference skeleton still yoke against the current
     yoker-core floor?"

It loads the skeleton through the REAL plugin loader (`load_plugin`) and
asserts the manifest shape: tools, skills, agents, typed config class, and
hook factories all present. If yoker-core ever changes the plugin contract,
this goes red and the skeleton gets adapted.

DEV NOTE: tests resolve yoker-core via the DEV-ONLY editable path link
([tool.uv.sources] → ../yoker-core) in the dev venv; in CI, install the
published floor pin (yoker-core>=0.15,<0.16) instead.
"""

from __future__ import annotations

import pytest

import yoker_plugin_demo
from yoker.plugins import load_plugin


class TestSkeletonYokes:
  """One job: prove the skeleton still loads and stays well-formed."""

  def test_loads_through_real_loader(self) -> None:
    """The skeleton loads via load_plugin (bypassing trust gating)."""
    components = load_plugin("yoker_plugin_demo")
    assert components is not None

  def test_manifest_shape(self) -> None:
    """The manifest declares the full reference surface."""
    manifest = yoker_plugin_demo.__YOKER_MANIFEST__
    assert manifest is not None
    assert callable(manifest.tools[0])            # the echo tool
    assert manifest.config_class is not None      # typed tool config
    assert manifest.hooks and len(manifest.hooks) == 2   # hook factories
    assert manifest.skills_dir == "skills"
    assert manifest.agents_dir == "agents"

  @pytest.mark.asyncio
  async def test_echo_tool_executes(self) -> None:
    """The reference tool executes with its typed config default (ctx injected)."""
    from yoker.config import ToolsSharedConfig
    from yoker.tools.context import ToolContext
    from yoker_plugin_demo import DemoPluginConfig, echo

    result = echo("hello", ctx=ToolContext(config=DemoPluginConfig(), shared=ToolsSharedConfig(), backends={}))
    assert "Echo: hello" in result

  def test_skill_and_agent_files_present(self) -> None:
    """The reference skill and agent definitions ship with the package."""
    import pathlib

    pkg_dir = pathlib.Path(yoker_plugin_demo.__file__).parent
    assert (pkg_dir / "skills" / "greeting" / "SKILL.md").exists()
    assert (pkg_dir / "agents" / "demo.md").exists()
