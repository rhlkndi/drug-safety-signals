import pytest

from drug_safety_signals import main


def test_main_prints_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    main()
    captured = capsys.readouterr()
    assert "drug-safety-signals" in captured.out
