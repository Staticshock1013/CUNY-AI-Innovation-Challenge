"""
Analytics service — computes engagement metrics for club organizers.
"""


def get_club_analytics(club_id: str) -> dict:
    """
    Returns engagement metrics for a given club.
    TODO: Connect to database and compute real metrics.
    """
    return {
        "club_id": club_id,
        "views": 0,
        "rsvps": 0,
        "engagement_rate": 0.0,
    }
