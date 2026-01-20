from pathlib import Path
from unittest.mock import MagicMock, patch
import importlib.util


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_module(module_name: str, relative_path: str):
    module_path = PROJECT_ROOT / relative_path
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    assert spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[assignment]
    return module


@patch("openai.OpenAI")
def test_introduce_openai_makes_response_call_and_prints_output(mock_openai, capsys):
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.output_text = "mocked one-sentence story"
    mock_client.responses.create.return_value = mock_response
    mock_openai.return_value = mock_client

    # Importing the module will execute its top-level code using the mocked client
    load_module("introduce_openai", "01_introduce_openai.py")

    # Assert OpenAI client was created and used as expected
    mock_openai.assert_called_once_with()
    mock_client.responses.create.assert_called_once_with(
        model="gpt-5",
        input="Write a one-sentence story about AI",
    )

    # The script should print the model output
    captured = capsys.readouterr()
    assert "mocked one-sentence story" in captured.out

