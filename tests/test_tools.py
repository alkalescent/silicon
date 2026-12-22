"""Tests for the Greeter class in tools module."""

from silicon.tools import Greeter


class TestGreeter:
    """Tests for the Greeter class."""

    def test_greet_default(self) -> None:
        """Test greeting with default name."""
        greeter = Greeter()
        assert greeter.greet() == "Hello, World!"

    def test_greet_custom_name(self) -> None:
        """Test greeting with custom name."""
        greeter = Greeter("Developer")
        assert greeter.greet() == "Hello, Developer!"

    def test_farewell_default(self) -> None:
        """Test farewell with default name."""
        greeter = Greeter()
        assert greeter.farewell() == "Goodbye, World!"

    def test_farewell_custom_name(self) -> None:
        """Test farewell with custom name."""
        greeter = Greeter("Developer")
        assert greeter.farewell() == "Goodbye, Developer!"
