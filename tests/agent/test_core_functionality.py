import pytest
from agent.context_compressor import ContextCompressor
from agent.prompt_builder import build_skills_system_prompt, build_context_files_prompt, build_environment_hints, build_nous_subscription_prompt
from agent.model_metadata import get_model_context_length, estimate_tokens_rough, estimate_messages_tokens_rough

class TestCoreFunctionality:
    """Test core agent functionality"""

    def test_context_compressor_initialization(self):
        """Test that ContextCompressor initializes correctly"""
        context_compressor = ContextCompressor(model="openrouter/nous/hermes-3-llama-3.1-70b")
        assert context_compressor is not None
        assert hasattr(context_compressor, "name")
        assert hasattr(context_compressor, "compress")
        assert hasattr(context_compressor, "should_compress")
        assert hasattr(context_compressor, "update_from_response")

    def test_context_compressor_should_compress(self):
        """Test that should_compress works correctly"""
        context_compressor = ContextCompressor(model="openrouter/nous/hermes-3-llama-3.1-70b")
        
        # Test with tokens below threshold
        assert not context_compressor.should_compress(1000)
        
        # Test with tokens above threshold
        assert context_compressor.should_compress(context_compressor.threshold_tokens + 1000)

    def test_context_compressor_update_from_response(self):
        """Test that update_from_response works correctly"""
        context_compressor = ContextCompressor(model="openrouter/nous/hermes-3-llama-3.1-70b")
        usage = {"prompt_tokens": 1000, "completion_tokens": 500}
        context_compressor.update_from_response(usage)
        assert context_compressor.last_prompt_tokens == 1000
        assert context_compressor.last_completion_tokens == 500

    def test_context_compressor_update_model(self):
        """Test that update_model works correctly"""
        context_compressor = ContextCompressor(model="openrouter/nous/hermes-3-llama-3.1-70b")
        new_model = "openai/gpt-4"
        context_compressor.update_model(model=new_model, context_length=8192)
        assert context_compressor.model == new_model
        assert context_compressor.context_length == 8192

    def test_prompt_builder_functions(self):
        """Test prompt builder functions"""
        # Test build_skills_system_prompt
        skills_prompt = build_skills_system_prompt()
        assert isinstance(skills_prompt, str)
        
        # Test build_context_files_prompt
        context_prompt = build_context_files_prompt()
        assert isinstance(context_prompt, str)
        
        # Test build_environment_hints
        env_hints = build_environment_hints()
        assert isinstance(env_hints, str)
        
        # Test build_nous_subscription_prompt
        nous_prompt = build_nous_subscription_prompt()
        assert isinstance(nous_prompt, str)

    def test_model_metadata_functions(self):
        """Test model metadata functions"""
        # Test get_model_context_length
        context_length = get_model_context_length("openrouter/nous/hermes-3-llama-3.1-70b")
        assert isinstance(context_length, int)
        assert context_length > 0
        
        # Test estimate_tokens_rough
        token_count = estimate_tokens_rough("Hello, Hermes!")
        assert isinstance(token_count, int)
        assert token_count > 0
        
        # Test estimate_messages_tokens_rough
        messages = [{"role": "user", "content": "Hello, Hermes!"}]
        message_token_count = estimate_messages_tokens_rough(messages)
        assert isinstance(message_token_count, int)
        assert message_token_count > 0