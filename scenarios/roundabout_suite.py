"""Team members: Anthony Pollard, Cole Pulaski, Will Cunningham, Brandon Debrosse

Our rebuild of the leaderboard's ``roundabout_pedestrian_yield`` scene (team 4),
whose code we cannot see.  It is built from what the leaderboard shows:

* baseline: goal reached in 38.1 s, score 95.5 (ideal time 29.5 s);
* our team9 planner (1 Dec 2026): collision with actor #4 at t = 27.35 s, 82 % progress.

The ego car leaves the junction ("roundabout") with a right turn onto the east
arm (route 251 m, desired speed 8.5 m/s, ideal time 29.5 s).  About 45 m before
the goal a pedestrian (actor #4) steps off the right kerb, appearing only at
t = 25 s (hidden until then), and walks across our lane.  A car arriving at the
desired speed has just enough room to stop and yield; a car that has sped up on
the "empty" final stretch does not.  This rebuild reproduces both leaderboard
results: baseline 95.5 in 38.1 s, team9 collision with #4 at t = 27.35 s.

The rpy_* variants move the pedestrian and its timing around, and add
circulating traffic, so a fix is not tuned to one exact timing.
Names start with "rpy_" (plus the rebuilt scene under its leaderboard name).
"""

from __future__ import annotations

from scenarios.scenario_tools import (
    INTERSECTION_LANE, MPH, TURN_RIGHT, Scenario, car, intersection, pedestrian,
)

KERB_RIGHT = -6.0      # right kerb of the exit road as seen by the ego car (arm A3 frame)
CENTRE_LEFT = 0.5      # just left of the exit lane, at the centre line


def _scene(name, desc, actors, *, desired=8.5, t_max=60.0):
    return Scenario(name=name, description=desc, road=intersection(), route=TURN_RIGHT,
                    ego_start_s_m=30.0, ego_speed_mps=desired, desired_speed_mps=desired,
                    speed_limit_mps=25 * MPH, time_limit_s=t_max, actors=tuple(actors))


def _walker(s_m=52.0, side=KERB_RIGHT, appear=25.0, speed=1.3, actor_id=4):
    toward = "right" if side < 0 else "left"       # always walks INTO our exit lane
    return pedestrian(actor_id, s_m, side, toward, speed, road="A3", appear_at_s=appear)


def roundabout_pedestrian_yield():
    """Rebuild of the leaderboard scene (see module docstring)."""
    return _scene("roundabout_pedestrian_yield",
                  "Leaving the roundabout, a hidden pedestrian steps out near the goal; yield to them",
                  [_walker()])


def rpy_early():
    return _scene("rpy_early", "Exit-road pedestrian appears a little earlier", [_walker(appear=24.6)])


def rpy_late():
    return _scene("rpy_late", "Exit-road pedestrian appears a little later", [_walker(s_m=50.0, appear=25.2)])


def rpy_further():
    return _scene("rpy_further", "Exit-road pedestrian closer to the goal",
                  [_walker(s_m=44.0, appear=25.8)])


def rpy_from_centre():
    return _scene("rpy_from_centre", "Pedestrian steps out from the centre line instead of the kerb",
                  [_walker(side=CENTRE_LEFT, appear=25.0)])


def rpy_fast_walker():
    return _scene("rpy_fast_walker", "Pedestrian jogs across (2.2 m/s)",
                  [_walker(s_m=50.0, appear=25.6, speed=2.2)])


def rpy_circulating():
    """Cars from the west cross the junction ahead of us first (circulating
    traffic), then the hidden pedestrian steps out on the exit road."""
    cars = [car(10 + i, 20.0 - 14.0 * i, INTERSECTION_LANE, 8.0, road="A1") for i in range(2)]
    return _scene("rpy_circulating", "Circulating cars exit ahead of us, then a hidden pedestrian crosses",
                  cars + [_walker(s_m=40.0, appear=27.5)])


ROUNDABOUT_SCENARIOS = {f.__name__: f for f in (
    roundabout_pedestrian_yield, rpy_early, rpy_late, rpy_further, rpy_from_centre, rpy_fast_walker,
    rpy_circulating,
)}
