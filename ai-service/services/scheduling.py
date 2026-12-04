"""
Scheduling service — detects conflicts and suggests available time slots.
"""
from datetime import datetime


def find_available_slots(existing_events: list[dict]) -> list[dict]:
    """
    Given a list of existing events (each with 'start' and 'end' ISO strings),
    returns suggested open time slots.
    TODO: Implement conflict detection logic.
    """
    return []
