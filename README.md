# Self-Correcting Validation Loop

## Objective
LLMs are probabilistic. Even with structured outputs, they sometimes fail strict business logic constraints (like returning an age that is too low, or a string that doesn't match a required regex). 

A powerful pattern in AI engineering is the **Self-Correcting Loop**:
1. Try to parse the LLM's output using a strict schema (Pydantic).
2. If parsing throws an error, catch the error.
3. Automatically append that exact error message to the chat history and send it *back* to the LLM, effectively saying: *"You made a mistake, here is the error, please fix it."*
4. Loop until the LLM gets it right.

## Instructions
1. Open `validator.py`.
2. Define a Pydantic `UserProfile` model. It must have an `age` field (int, strictly greater than 18) and an `email` field (must be a valid email string). Hint: Use Pydantic's `Field(gt=18)` and `EmailStr`.
3. Implement `run_validation_loop`. This function takes a mock LLM generating function.
4. You must loop: call the LLM, try to parse the JSON string it returns into a `UserProfile`.
5. If a `ValidationError` occurs, you must append the LLM's invalid response (as `"assistant"`) and the Pydantic error message (as `"user"`) to the `history` list, and try again.
6. Run tests using `pytest`. Our mock LLM is programmed to fail the first time, and it will only succeed if you properly pass it the error message!

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_validator.py
```
