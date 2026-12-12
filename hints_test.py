def is_free(hour: int, booked: list[int]) -> bool:
    """Return True if the hour is not already booked."""
    return hour not in booked

print(is_free("12", [10, 14]))