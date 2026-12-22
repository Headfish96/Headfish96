"""Finite, synthetic replay of two paths with different arrival times.

Run with Python 3.10+. No sockets, credentials or production files are used.
"""
from collections import deque
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Literal

Side = Literal["video", "meta"]
Key = tuple[str, int]


@dataclass(frozen=True)
class Event:
    ms: int
    side: Side
    channel: str
    frame: int

    @property
    def key(self) -> Key:
        return self.channel, self.frame


def replay(events: list[Event], timeout_ms: int = 220) -> list[dict]:
    """Return snapshots for this finite batch, using a half-open join window.

    The naive comparison pairs the two arrival queues in FIFO order per channel.
    The keyed join accepts at most one match per (channel, frame) in this run.
    It ignores duplicate arrivals without restarting the original deadline.
    """
    if timeout_ms <= 0:
        raise ValueError("Expected a positive timeout")
    pending: dict[Key, Event] = {}
    closed: set[Key] = set()
    seen: set[tuple[Side, Key]] = set()
    queues: dict[tuple[str, Side], deque[int]] = {}
    fifo, matched, expired, steps = [], [], [], []

    def snapshot(ms, change, channel, frame):
        steps.append({
            "ms": ms, "action": change, "channel": channel, "frame": frame,
            "waiting": [list(key) for key in pending],
            "expired": list(expired), "fifo": list(fifo), "matched": list(matched)
        })

    def expire(until):
        # Arrival order is also deadline order because the timeout is constant.
        while pending:
            key = next(iter(pending))
            deadline = pending[key].ms + timeout_ms
            if deadline > until:
                break
            del pending[key]
            closed.add(key)
            expired.append(list(key))
            snapshot(deadline, "expired", *key)

    for e in sorted(events, key=lambda event: event.ms):
        if e.ms < 0 or e.side not in ("video", "meta"):
            raise ValueError("Invalid arrival")
        expire(e.ms)
        if (e.side, e.key) in seen:
            snapshot(e.ms, "duplicate", *e.key)
            continue
        seen.add((e.side, e.key))

        video = queues.setdefault((e.channel, "video"), deque())
        meta = queues.setdefault((e.channel, "meta"), deque())
        (video if e.side == "video" else meta).append(e.frame)
        if video and meta:
            fifo.append([e.channel, video.popleft(), meta.popleft()])

        if e.key in closed:
            snapshot(e.ms, "late", *e.key)
            continue
        if e.key in pending:
            del pending[e.key]
            closed.add(e.key)
            matched.append([e.channel, e.frame, e.frame])
        else:
            pending[e.key] = e
        snapshot(e.ms, e.side, *e.key)

    expire(float("inf"))
    return steps


def scenarios() -> dict:
    cases = {}
    for name, arrivals in {
        "ordered": [30, 130, 230, 330],
        "swapped": [190, 125, 350, 320],
        "missing": [30, None, 230, 330],
    }.items():
        events = [Event(i * 100, "video", "A", 41 + i) for i in range(4)]
        events += [Event(ms, "meta", "A", 41 + i)
                   for i, ms in enumerate(arrivals) if ms is not None]
        cases[name] = replay(events)
    return cases


def as_script():
    return "const REPLAYS = " + json.dumps(scenarios(), separators=(",", ":")) + ";\n"


if __name__ == "__main__":
    for name, steps in scenarios().items():
        last = steps[-1]
        correct = sum(a == b for _, a, b in last["fifo"])
        print(f"{name:8} FIFO correct={correct}  by ID={len(last['matched'])}"
              f"  expired={len(last['expired'])}")
    Path(__file__).with_name("traces.js").write_text(as_script(), encoding="utf-8")
