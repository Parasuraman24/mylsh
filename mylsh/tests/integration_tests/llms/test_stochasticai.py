"""Test StochasticAI API wrapper."""

from mylsh.llms.stochasticai import StochasticAI


def test_stochasticai_call() -> None:
    """Test valid call to StochasticAI."""
    llm = StochasticAI()
    output = llm.invoke("Say foo:")
    assert isinstance(output, str)
