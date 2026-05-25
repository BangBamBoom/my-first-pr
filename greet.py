def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    if not name or not name.strip():
        raise ValueError("Name must not be empty")
    return f"Hello, {name.strip()}!"


def farewell(name: str) -> str:
    """Return a farewell message for the given name."""
    if not name or not name.strip():
        raise ValueError("Name must not be empty")
    return f"Goodbye, {name.strip()}!"


if __name__ == "__main__":
    print(greet("World"))
    print(farewell("World"))
