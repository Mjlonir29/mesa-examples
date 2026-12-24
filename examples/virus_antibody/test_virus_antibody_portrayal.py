"""Regression tests for virus_antibody agent portrayal styling and rendering."""

import importlib.util
import os
import weakref

import pytest

pytest.importorskip("solara")
reacton = pytest.importorskip("reacton")
matplotlib = pytest.importorskip("matplotlib")

from mesa.visualization.components import AgentPortrayalStyle  # noqa: E402
from virus_antibody.agents import AntibodyAgent, VirusAgent  # noqa: E402

APP_PATH = os.path.join(os.path.dirname(__file__), "app.py")


@pytest.fixture(scope="module")
def app_module():
    """Import examples/virus_antibody/app.py under a unique module name."""
    matplotlib.use("Agg")
    spec = importlib.util.spec_from_file_location("virus_antibody_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_agent_portrayal_styles_and_zorder(app_module):
    """agent_portrayal returns AgentPortrayalStyle with distinct zorder values."""
    antibody = app_module.model.agents_by_type[AntibodyAgent][0]
    virus = app_module.model.agents_by_type[VirusAgent][0]

    virus_style = app_module.agent_portrayal(virus)
    assert isinstance(virus_style, AgentPortrayalStyle)
    assert virus_style.color == "red"
    assert virus_style.zorder == 0

    antibody.target = None
    moving_style = app_module.agent_portrayal(antibody)
    assert isinstance(moving_style, AgentPortrayalStyle)
    assert moving_style.color == "blue"
    assert moving_style.zorder == 1

    antibody.target = weakref.ref(virus)
    aiming_style = app_module.agent_portrayal(antibody)
    assert isinstance(aiming_style, AgentPortrayalStyle)
    assert aiming_style.color == "purple"
    assert aiming_style.zorder == 1

    antibody.target = antibody
    ko_style = app_module.agent_portrayal(antibody)
    assert isinstance(ko_style, AgentPortrayalStyle)
    assert ko_style.color == "gray"
    assert ko_style.zorder == 2


def test_virus_antibody_dashboard_renders(app_module):
    """SolaraViz page renders without raising or emitting deprecation warnings."""
    app_module.model.run_for(2)
    _, render_context = reacton.render(app_module.page, handle_error=False)
    render_context.close()
