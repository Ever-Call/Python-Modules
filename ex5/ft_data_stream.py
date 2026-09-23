#!/usr/bin/env python3

import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan", "emma",
               "frank", "gregory", "helen", "ian", "julia"]
    actions = ["run", "jump", "attack", "defend", "eat",
               "sleep", "climb", "swim", "craft", "search"]
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(events: list[tuple[str, str]]
                  ) -> Generator[tuple[str, str], None, None]:
    while events:
        yield events.pop(random.randrange(len(events)))


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for i in range(1000):
        event = next(stream)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")
    events = []
    for i in range(10):
        events.append(next(stream))
    print("Built list of 10 events:", events)
    for tuple_event in consume_event(events):
        print("Got event from list:", tuple_event)
        print("Remains in list:", events)
