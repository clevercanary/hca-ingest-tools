"""Example for a check of the coverage job. Do not merge."""


def untested_example(value: int) -> int:
    """Return a value that no test reads."""
    if value > 1:
        return value * 2
    return value
