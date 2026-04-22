import pytest
from unittest.mock import MagicMock
from cli import HermesCLI
from hermes_cli.commands import resolve_command


def _make_cli():
    """Create a mock CLI object for testing"""
    cli_obj = HermesCLI.__new__(HermesCLI)
    cli_obj.config = {}
    cli_obj.console = MagicMock()
    cli_obj.agent = None
    cli_obj.conversation_history = []
    cli_obj.session_id = "session-123"
    cli_obj._pending_input = MagicMock()
    cli_obj._status_bar_visible = True
    cli_obj.model = "openai/gpt-5.4"
    cli_obj.provider = "openai"
    cli_obj._agent_running = False
    cli_obj._session_db = MagicMock()
    cli_obj._session_db.get_session.return_value = None
    return cli_obj


class TestCoreCLI:
    """Test core CLI functionality"""

    def test_help_command_is_available(self):
        """Test that help command is available"""
        cmd = resolve_command("help")
        assert cmd is not None

    def test_version_command_is_available(self):
        """Test that version command is available"""
        cmd = resolve_command("version")
        assert cmd is not None

    def test_doctor_command_is_available(self):
        """Test that doctor command is available"""
        cmd = resolve_command("doctor")
        assert cmd is not None

    def test_model_command_is_available(self):
        """Test that model command is available"""
        cmd = resolve_command("model")
        assert cmd is not None

    def test_config_command_is_available(self):
        """Test that config command is available"""
        cmd = resolve_command("config")
        assert cmd is not None

    def test_skills_command_is_available(self):
        """Test that skills command is available"""
        cmd = resolve_command("skills")
        assert cmd is not None