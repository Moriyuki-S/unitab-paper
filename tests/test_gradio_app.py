import gradio as gr

import app


def test_demo_is_gradio_blocks() -> None:
    assert isinstance(app.demo, gr.Blocks)


def test_demo_config_can_be_generated() -> None:
    config = app.demo.get_config_file()

    assert config["title"] == app.APP_TITLE
    assert config["components"]
    assert config["dependencies"]


def test_demo_contains_expected_component_types() -> None:
    config = app.demo.get_config_file()
    component_types = {component["type"] for component in config["components"]}

    assert "file" in component_types
    assert "dropdown" in component_types
    assert "html" in component_types
    assert "tabs" in component_types
    assert "markdown" in component_types
