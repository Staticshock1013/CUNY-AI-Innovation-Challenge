from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from typing import Iterable


FIT = "FIT"
PARTIAL = "PARTIAL"
CONFLICT = "CONFLICT"
NOT_SET = "NOT_SET"


@dataclass
class ScheduleResult:
    status: str
    score: float
    overlap_minutes: int
    conflict_minutes: int
    reason: str

    @property
    def label(self) -> str:
        return {
            FIT: "Fits your schedule",
            PARTIAL: "Partial overlap",
            CONFLICT: "Conflicts with your schedule",
            NOT_SET: "Set availability",
        }[self.status]


def _minutes(value: time) -> int:
    return value.hour * 60 + value.minute


def _minutes_label(value: int) -> str:
    return "minute" if value == 1 else "minutes"


def _merge(intervals: Iterable[tuple[int, int]]) -> list[tuple[int, int]]:
    ordered = sorted(intervals)
    merged: list[tuple[int, int]] = []
    for start, end in ordered:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return [(start, end) for start, end in merged]


def _windows_for_day(windows, day: int) -> list[tuple[int, int]]:
    values = []
    for window in windows or []:
        if window.day_of_week == day:
            start = _minutes(window.start_time)
            end = _minutes(window.end_time)
            if end > start:
                values.append((start, end))
    return _merge(values)


def evaluate_interval(start: datetime, end: datetime, windows) -> ScheduleResult:
    duration = max(1, int((end - start).total_seconds() // 60))
    if not windows:
        return ScheduleResult(
            NOT_SET,
            0.45,
            0,
            duration,
            "Add your weekly availability to see whether this event fits.",
        )

    overlap = 0
    for offset in range((end.date() - start.date()).days + 1):
        day = start.date() + timedelta(days=offset)
        day_start = datetime.combine(day, time(0, 0))
        day_end = day_start + timedelta(days=1)
        segment_start = max(start, day_start)
        segment_end = min(end, day_end)
        if segment_end <= segment_start:
            continue
        seg_start = _minutes(segment_start.time())
        seg_end = _minutes(segment_end.time())
        for win_start, win_end in _windows_for_day(windows, day.weekday()):
            overlap += max(0, min(seg_end, win_end) - max(seg_start, win_start))

    overlap = min(overlap, duration)
    conflict = max(0, duration - overlap)
    if overlap >= duration:
        return ScheduleResult(FIT, 1.0, overlap, 0, "This event fits completely inside your availability.")
    if overlap > 0:
        return ScheduleResult(
            PARTIAL,
            round(overlap / duration, 2),
            overlap,
            conflict,
            f"This event overlaps your availability by {overlap} {_minutes_label(overlap)}, with {conflict} {_minutes_label(conflict)} outside it.",
        )
    return ScheduleResult(
        CONFLICT,
        0.0,
        0,
        duration,
        "This event falls outside your saved availability windows.",
    )


def evaluate_weekly(day_of_week: int, start: time, end: time, windows) -> ScheduleResult:
    if not windows:
        return ScheduleResult(
            NOT_SET,
            0.45,
            0,
            max(1, _minutes(end) - _minutes(start)),
            "Add your availability to see whether the club meeting time fits.",
        )
    start_dt = datetime.combine(date.today(), start)
    end_dt = datetime.combine(date.today(), end)
    # Shift both to the club's weekday while preserving times.
    delta = (day_of_week - date.today().weekday()) % 7
    start_dt += timedelta(days=delta)
    end_dt += timedelta(days=delta)
    return evaluate_interval(start_dt, end_dt, windows)


def availability_score(windows) -> float:
    return 1.0 if windows else 0.45
