# pyrefly: ignore [missing-import]
import pytest
# pyrefly: ignore [missing-import]
from pydantic import ValidationError
from validator import UserProfile, run_validation_loop

def test_user_profile_model():
    # Valid
    user = UserProfile(age=25, email="test@example.com")
    assert user.age == 25
    
    # Invalid Age
    with pytest.raises(ValidationError):
        UserProfile(age=17, email="test@example.com")
        
    # Invalid Email
    with pytest.raises(ValidationError):
        UserProfile(age=25, email="not-an-email")

def test_validation_loop_recovery():
    # Mock LLM function state
    call_count = {"count": 0}
    
    def mock_llm(history):
        call_count["count"] += 1
        if call_count["count"] == 1:
            # First call returns invalid age
            return '{"age": 15, "email": "bad-email"}'
        else:
            # Second call: verify history was updated correctly
            assert len(history) >= 3, "History should contain the original prompt, the failed assistant response, and the user error feedback."
            assert history[-2]["role"] == "assistant", "Must append the LLM's failed response as assistant"
            assert history[-1]["role"] == "user", "Must append the error message as user"
            
            error_msg = history[-1]["content"].lower()
            assert "validation error" in error_msg or "age" in error_msg or "email" in error_msg, "The actual Pydantic error message must be appended to the history."
            
            # Return valid data once error is provided
            return '{"age": 25, "email": "good@example.com"}'

    profile = run_validation_loop(mock_llm, max_retries=3)
    
    assert profile is not None, "Must return a valid UserProfile"
    assert profile.age == 25
    assert call_count["count"] == 2, "Loop should have run exactly twice (one failure, one recovery)"

def test_validation_loop_exceeds_retries():
    # Always returns bad data
    def always_bad_llm(history):
        return '{"age": 10, "email": "bad"}'
        
    with pytest.raises(Exception):
        run_validation_loop(always_bad_llm, max_retries=2)
