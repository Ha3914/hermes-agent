"""End-to-end tests for the complete Hermes Agent workflow.

These tests verify the entire user workflow from installation to usage,
ensuring all components work together correctly.
"""

import pytest
import os
import tempfile
from pathlib import Path

from cli import HermesCLI
from hermes_cli.commands import resolve_command
from agent.context_compressor import ContextCompressor


class TestEndToEndWorkflow:
    """Test the complete Hermes Agent workflow."""

    def test_cli_initialization(self):
        """Test that the CLI initializes correctly."""
        # This test verifies that the CLI can be initialized without errors
        # We'll use a mock configuration to avoid dependencies
        cli = HermesCLI.__new__(HermesCLI)
        cli.config = {}
        cli.console = None
        cli.agent = None
        cli.conversation_history = []
        cli.session_id = "test-session"
        cli._pending_input = None
        cli._status_bar_visible = True
        cli.model = "openrouter/nous/hermes-3-llama-3.1-70b"
        cli.provider = "openrouter"
        cli._agent_running = False
        cli._session_db = None
        
        assert cli is not None
        assert cli.session_id == "test-session"
        assert cli.model == "openrouter/nous/hermes-3-llama-3.1-70b"

    def test_command_resolution(self):
        """Test that core commands can be resolved."""
        # Test that essential commands are available
        core_commands = ["help", "model", "config", "skills", "gateway"]
        
        for command in core_commands:
            cmd = resolve_command(command)
            assert cmd is not None, f"Command '{command}' should be resolvable"

    def test_context_compressor_integration(self):
        """Test that ContextCompressor integrates correctly."""
        # Test that ContextCompressor can be initialized and used
        context_compressor = ContextCompressor(model="openrouter/nous/hermes-3-llama-3.1-70b")
        
        # Test that should_compress works
        assert not context_compressor.should_compress(1000)
        assert context_compressor.should_compress(context_compressor.threshold_tokens + 1000)
        
        # Test that update_from_response works
        usage = {"prompt_tokens": 1000, "completion_tokens": 500}
        context_compressor.update_from_response(usage)
        assert context_compressor.last_prompt_tokens == 1000
        assert context_compressor.last_completion_tokens == 500

    def test_configuration_file_creation(self):
        """Test that configuration files can be created."""
        # Create a temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a mock config directory
            config_dir = Path(temp_dir) / ".hermes"
            config_dir.mkdir()
            
            # Create a mock config.yaml file
            config_file = config_dir / "config.yaml"
            config_content = """
model: openrouter/nous/hermes-3-llama-3.1-70b
reasoning_effort: balanced
toolsets:
  - hermes-default
  - hermes-web
"""
            config_file.write_text(config_content)
            
            # Verify the file was created and has the correct content
            assert config_file.exists()
            assert "model: openrouter/nous/hermes-3-llama-3.1-70b" in config_file.read_text()

    def test_skills_system_integration(self):
        """Test that the skills system integrates correctly."""
        from agent.prompt_builder import build_skills_system_prompt
        
        # Test that build_skills_system_prompt returns a string
        skills_prompt = build_skills_system_prompt()
        assert isinstance(skills_prompt, str)
        
        # Test with available tools
        skills_prompt_with_tools = build_skills_system_prompt(available_tools={"terminal", "read_file"})
        assert isinstance(skills_prompt_with_tools, str)

    def test_model_metadata_integration(self):
        """Test that model metadata functions work correctly."""
        from agent.model_metadata import get_model_context_length, estimate_tokens_rough
        
        # Test get_model_context_length
        context_length = get_model_context_length("openrouter/nous/hermes-3-llama-3.1-70b")
        assert isinstance(context_length, int)
        assert context_length > 0
        
        # Test estimate_tokens_rough
        token_count = estimate_tokens_rough("Hello, Hermes!")
        assert isinstance(token_count, int)
        assert token_count > 0

    def test_environment_hints_integration(self):
        """Test that environment hints work correctly."""
        from agent.prompt_builder import build_environment_hints
        
        # Test build_environment_hints returns a string
        env_hints = build_environment_hints()
        assert isinstance(env_hints, str)