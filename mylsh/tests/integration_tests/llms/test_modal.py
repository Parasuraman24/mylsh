"""Test Modal API wrapper."""

from mylsh.llms.modal import Modal


def test_modal_call() -> None:
    """Test valid call to Modal."""
    llm = Modal()
    output = llm.invoke("Say foo:")
    assert isinstance(output, str)
