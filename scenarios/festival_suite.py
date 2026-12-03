"""Team members: Anthony Pollard, Cole Pulaski, Will Cunningham, Brandon Debrosse

Long "event day" scenes, like the leaderboard's downtown rush hour / youth
tournament / school sports day / county fair scenes: slow traffic, parked
cars, crowds on the sidewalks, groups crossing mid-block, and traffic that is
only near the goal AFTER a careful driver has passed (it punishes a planner
that is late).  Several crowds stand beyond the 80 m sensor range when the car
nears the goal.  Names start with "fe_".
"""

from __future__ import annotations

from scenarios.scenario_tools import (
    LEFT_LANE, MPH, ONCOMING_LANE, RIGHT_LANE, Scenario, bicycle, car, pedestrian, truck, two_lane_road,
)

F2 = "two_lane_road:F2"
KERB = 8.6          # parked on the shoulder, just clear of the right lane
SIDEWALK = 9.5


def _base(name, desc, actors, goal=400.0, v0=10.0, desired=10.0, limit=25 * MPH, t_max=120.0, start=30.0):
    return Scenario(name=name, description=desc, road=two_lane_road(), route=(F2,), ego_start_s_m=start,
                    ego_speed_mps=v0, desired_speed_mps=desired, speed_limit_mps=limit,
                    goal_distance_m=goal, time_limit_s=t_max, actors=tuple(actors))


def _crowd(first_id, s, n, t_start, side=SIDEWALK, toward="left", speed=1.3, spacing=1.5):
    return [pedestrian(first_id + i, s + spacing * i, side + 0.6 * (i % 2), toward, 0.0,
                       speed_changes=[(t_start + 0.2 * (i % 3), 0.0), (t_start + 0.3 + 0.2 * (i % 3), speed)])
            for i in range(n)]


def _parked_row(first_id, s0, n, gap=7.0):
    return [car(first_id + i, s0 + gap * i, KERB, 0.0) for i in range(n)]


def fe_hidden_crowd():
    """A crowd crosses 60 m before the goal; it is out of sensor range when the
    car is 150 m from the goal.  Arriving early means waiting in the crowd."""
    return _base("fe_hidden_crowd", "Crowd crossing just beyond sensor range near the goal",
                 _crowd(200, 375.0, 5, 32.0))


def fe_hidden_crowd_late():
    return _base("fe_hidden_crowd_late", "Crowd crossing near the goal, slightly later",
                 _crowd(200, 375.0, 5, 31.0) + _crowd(220, 420.0, 3, 36.0, toward="left"))


def fe_downtown_rush_hour():
    """Stop-and-go queue ahead, busy left lane, parked cars, pedestrians at the end."""
    queue = [car(10 + i, 60.0 + 12.0 * i, RIGHT_LANE, 6.0,
                 speed_changes=[(8.0 + i * 0.4, 6.0), (11.0 + i * 0.4, 0.0), (17.0 + i * 0.4, 0.0),
                                (20.0 + i * 0.4, 8.0)]) for i in range(4)]
    left = [car(100 + i, -60.0 + 18.0 * i, LEFT_LANE, 9.0) for i in range(8)]
    oncoming = [car(300 + i, 600.0 + 40.0 * i, ONCOMING_LANE, 9.0, oncoming=True) for i in range(5)]
    return _base("fe_downtown_rush_hour", "Stop-and-go rush hour queue with busy lanes and a crowd near the goal",
                 queue + left + oncoming + _crowd(200, 430.0, 4, 52.0), goal=450.0, t_max=130.0)


def fe_youth_tournament():
    """Parked cars line the street; kids step out between them; a parent's car pulls out."""
    parked = _parked_row(20, 120.0, 6) + _parked_row(40, 300.0, 6)
    kids = [pedestrian(200, 160.0, KERB + 1.0, "left", 0.0, speed_changes=[(8.0, 0.0), (8.3, 1.8)]),
            pedestrian(201, 162.0, KERB + 1.5, "left", 0.0, speed_changes=[(8.4, 0.0), (8.7, 1.8)])]
    pull_out = car(60, 250.0, KERB, 0.0, speed_changes=[(18.0, 0.0), (20.0, 5.0)],
                   lane_changes=[(18.0, KERB), (21.0, RIGHT_LANE)])
    crowd = _crowd(220, 390.0, 5, 35.5)
    return _base("fe_youth_tournament", "Kids between parked cars, a car pulling out, a crowd near the goal",
                 parked + kids + [pull_out] + crowd, goal=420.0)


def fe_school_sports_day():
    """A school bus stops ahead to unload; the left lane is busy; teams cross later."""
    bus = truck(1, 140.0, RIGHT_LANE, 5.0, speed_changes=[(3.0, 5.0), (6.0, 0.0), (16.0, 0.0), (19.0, 6.0)])
    left = [car(100 + i, 40.0 + 20.0 * i, LEFT_LANE, 9.0) for i in range(5)]
    team1 = _crowd(200, 280.0, 6, 22.0, side=-SIDEWALK + 2.0, toward="right")
    team2 = _crowd(220, 395.0, 6, 42.0)
    bike = bicycle(80, 330.0, KERB, 4.0)
    return _base("fe_school_sports_day", "School bus unloading, busy lane, teams crossing, a cyclist",
                 [bus, bike] + left + team1 + team2, goal=420.0)


def fe_county_fair():
    """A slow tractor, oncoming traffic, a crowd at the fair entrance, and an
    oncoming car that cuts the corner into our lane just after a careful
    driver has reached the goal."""
    tractor = car(1, 90.0, RIGHT_LANE, 4.0, kind="truck", length_m=6.0, width_m=2.4,
                  speed_changes=[(25.0, 4.0), (28.0, 0.0)], lane_changes=[(25.0, RIGHT_LANE), (28.0, KERB + 1.0)])
    oncoming = [car(300 + i, 260.0 + 35.0 * i, ONCOMING_LANE, 9.0, oncoming=True) for i in range(6)]
    crowd = _crowd(200, 380.0, 6, 40.0)
    return _base("fe_county_fair", "Slow tractor, oncoming traffic, a crowd at the fair entrance",
                 [tractor] + oncoming + crowd, goal=420.0, t_max=140.0)


def fe_parade_waves():
    """Three groups cross at the same place, one after another (a parade route)."""
    waves = _crowd(200, 200.0, 4, 14.0) + _crowd(210, 200.0, 4, 22.0, side=-SIDEWALK + 2.0, toward="right") \
        + _crowd(220, 200.0, 4, 30.0)
    return _base("fe_parade_waves", "Three groups cross at the same spot one after another", waves)


def fe_parking_lot_exit():
    """Cars leave the event parking one after another from the right shoulder."""
    exits = [car(20 + i, 150.0 + 60.0 * i, KERB, 0.0,
                 speed_changes=[(6.0 + 7.0 * i, 0.0), (7.0 + 7.0 * i, 6.0)],
                 lane_changes=[(6.0 + 7.0 * i, KERB), (9.0 + 7.0 * i, RIGHT_LANE)]) for i in range(4)]
    left = [car(100 + i, -40.0 + 25.0 * i, LEFT_LANE, 9.5) for i in range(5)]
    return _base("fe_parking_lot_exit", "Cars pull out of the event parking ahead", exits + left)


def fe_shuttle_bus():
    """A shuttle bus ahead stops at every stop; the left lane is busy at first."""
    bus = truck(1, 70.0, RIGHT_LANE, 7.0, speed_changes=[
        (5.0, 7.0), (7.0, 0.0), (12.0, 0.0), (14.0, 7.0), (22.0, 7.0), (24.0, 0.0), (29.0, 0.0), (31.0, 7.0)])
    left = [car(100 + i, -30.0 + 16.0 * i, LEFT_LANE, 9.0) for i in range(6)]
    return _base("fe_shuttle_bus", "Shuttle bus stopping repeatedly ahead", [bus] + left, goal=420.0, t_max=140.0)


def fe_bike_group():
    """A group of cyclists rides in our lane; oncoming traffic thins out later."""
    bikes = [bicycle(80 + i, 80.0 + 4.0 * i, RIGHT_LANE + (0.6 if i % 2 else -0.4), 5.0) for i in range(4)]
    left = [car(100 + i, 20.0 + 22.0 * i, LEFT_LANE, 7.5) for i in range(4)]
    return _base("fe_bike_group", "Group of cyclists ahead in our lane", bikes + left, goal=420.0, t_max=140.0)


def fe_far_side_runner():
    """A runner crosses from the far (oncoming) side, starting well outside the road."""
    runner = pedestrian(200, 300.0, -25.0, "right", 0.0, speed_changes=[(14.0, 0.0), (14.3, 2.8)])
    return _base("fe_far_side_runner", "Runner crossing from far across the road", [runner], goal=330.0)


def fe_late_corner_cutter():
    """An oncoming car drifts into our lane near the goal, timed to just miss a
    car that drives at the desired speed; a late car meets it."""
    cutter = car(300, 660.0, ONCOMING_LANE, 10.0, oncoming=True,
                 lane_changes=[(33.2, ONCOMING_LANE), (34.7, RIGHT_LANE - 1.0), (36.5, RIGHT_LANE - 1.0),
                               (38.0, ONCOMING_LANE)])
    crowd = _crowd(200, 150.0, 4, 6.0)
    return _base("fe_late_corner_cutter", "Oncoming car cuts into our lane late in the scene", [cutter] + crowd,
                 goal=330.0)


def fe_rush_hour_merge():
    """Our lane is closed by road works near the goal; merge into heavy left traffic."""
    works = [truck(1, 330.0, RIGHT_LANE, 0.0), truck(2, 342.0, RIGHT_LANE, 0.0)]
    left = [car(100 + i, 140.0 - 14.0 * i - (6.0 if i > 4 else 0.0) - (14.0 if i > 7 else 0.0), LEFT_LANE, 8.0)
            for i in range(11)]
    return _base("fe_rush_hour_merge", "Lane closed near the goal, merge into rush hour traffic", works + left,
                 goal=380.0, t_max=140.0)


FESTIVAL_SCENARIOS = {f.__name__: f for f in (
    fe_hidden_crowd, fe_hidden_crowd_late, fe_downtown_rush_hour, fe_youth_tournament, fe_school_sports_day,
    fe_county_fair, fe_parade_waves, fe_parking_lot_exit, fe_shuttle_bus, fe_bike_group, fe_far_side_runner,
    fe_late_corner_cutter, fe_rush_hour_merge)}
