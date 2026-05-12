# pyrefly: ignore [missing-import]
from pydantic import BaseModel, Field, ValidationError, EmailStr
import json
from typing import Callable, List, Dict

# TODO: Define the UserProfile model
# It must have 'age' (int, strictly greater than 18)
# It must have 'email' (a valid email string, hint: use EmailStr)


def run_validation_loop(llm_generate_fn: Callable[[List[Dict]], str], max_retries: int = 3):
    """
    Runs a self-correcting loop.
    
    1. Call `llm_generate_fn(history)`. It returns a JSON string representing the profile.
    2. Try to parse it into a `UserProfile` using UserProfile.model_validate_json(response_str).
    3. If it throws a `ValidationError`:
       - Append the LLM's raw response to the history as an 'assistant' message.
       - Append the stringified validation error message to the history as a 'user' message to instruct the LLM to fix it.
       - Loop and try again.
    4. Return the valid UserProfile object.
    
    If it exceeds max_retries without succeeding, raise an Exception.
    
    `history` starts as:
    [{"role": "user", "content": "Generate a user profile."}]
    """
    history = [{"role": "user", "content": "Generate a user profile."}]
    
    # TODO: Implement the self-correcting loop
    pass
