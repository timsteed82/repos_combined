import random
from dataclasses import dataclass
from typing import List
import time


import numpy as np
import pandas as pd
from dash import Dash, html, dcc, Input, Output, State, dash_table
import plotly.graph_objects as go

# =========================
# Hardcoded standings
# =========================

STANDINGS_BY_YEAR = {
    2008: [
        {"team": "Steed", "rank": 1},
        {"team": "Jimmy", "rank": 2},
        {"team": "Cheeto", "rank": 3},
        {"team": "Meatman", "rank": 4},
        {"team": "Towne", "rank": 5},
        {"team": "Hargrave", "rank": 6},
        {"team": "Smith", "rank": 7},
        {"team": "Candyman", "rank": 8},
        {"team": "Spins", "rank": 9},
        {"team": "Party Dave", "rank": 10},
        {"team": "Fishback", "rank": 11},
        {"team": "Berger", "rank": 12},
    ],

    2009: [
        {"team": "Steed", "rank": 1},
        {"team": "Towne", "rank": 2},
        {"team": "Party Dave", "rank": 3},
        {"team": "Candyman", "rank": 4},
        {"team": "Hargrave", "rank": 5},
        {"team": "Meatman", "rank": 6},
        {"team": "Jimmy", "rank": 7},
        {"team": "Berger", "rank": 8},
        {"team": "Cheeto", "rank": 9},
        {"team": "T-Bone", "rank": 10},
        {"team": "Smith", "rank": 11},
        {"team": "Fishback", "rank": 12},
    ],

    2010: [
        {"team": "Hargrave", "rank": 1},
        {"team": "Candyman", "rank": 2},
        {"team": "Steed", "rank": 3},
        {"team": "Towne", "rank": 4},
        {"team": "Smith", "rank": 5},
        {"team": "Party Dave", "rank": 6},
        {"team": "T-Bone", "rank": 7},
        {"team": "Meatman", "rank": 8},
        {"team": "Cheeto", "rank": 9},
        {"team": "Fishback", "rank": 10},
        {"team": "Berger", "rank": 11},
        {"team": "Jimmy", "rank": 12},
    ],

    2011: [
        {"team": "Smith", "rank": 1},
        {"team": "Cheeto", "rank": 2},
        {"team": "Hargrave", "rank": 3},
        {"team": "T-Bone", "rank": 4},
        {"team": "Steed", "rank": 5},
        {"team": "Candyman", "rank": 6},
        {"team": "Jimmy", "rank": 7},
        {"team": "Meatman", "rank": 8},
        {"team": "Party Dave", "rank": 9},
        {"team": "Fishback", "rank": 10},
        {"team": "Towne", "rank": 11},
        {"team": "Berger", "rank": 12},
    ],

    2012: [
        {"team": "Party Dave", "rank": 1},
        {"team": "T-Bone", "rank": 2},
        {"team": "Hargrave", "rank": 3},
        {"team": "Jimmy", "rank": 4},
        {"team": "Steed", "rank": 5},
        {"team": "Candyman", "rank": 6},
        {"team": "Meatman", "rank": 7},
        {"team": "Smith", "rank": 8},
        {"team": "Cheeto", "rank": 9},
        {"team": "Towne", "rank": 10},
        {"team": "Berger", "rank": 11},
        {"team": "Fishback", "rank": 12},
    ],

    2013: [
        {"team": "Party Dave", "rank": 1},
        {"team": "Jimmy", "rank": 2},
        {"team": "Fishback", "rank": 3},
        {"team": "Smith", "rank": 4},
        {"team": "Berger", "rank": 5},
        {"team": "Steed", "rank": 6},
        {"team": "Cheeto", "rank": 7},
        {"team": "Hargrave", "rank": 8},
        {"team": "Candyman", "rank": 9},
        {"team": "Meatman", "rank": 10},
        {"team": "Chras", "rank": 11},
        {"team": "T-Bone", "rank": 12},
        {"team": "Towne", "rank": 13},  # 13 teams this year
    ],

    2014: [
        {"team": "T-Bone", "rank": 1},
        {"team": "Hargrave", "rank": 2},
        {"team": "Jimmy", "rank": 3},
        {"team": "Fishback", "rank": 4},
        {"team": "Party Dave", "rank": 5},
        {"team": "Chras", "rank": 6},
        {"team": "Meatman", "rank": 7},
        {"team": "Cheeto", "rank": 8},
        {"team": "Smith", "rank": 9},
        {"team": "Candyman", "rank": 10},
        {"team": "Berger", "rank": 11},
        {"team": "Steed", "rank": 12},
    ],

    2015: [
        {"team": "Cheeto", "rank": 1},
        {"team": "Berger", "rank": 2},
        {"team": "Steed", "rank": 3},
        {"team": "Candyman", "rank": 4},
        {"team": "Jimmy", "rank": 5},
        {"team": "T-Bone", "rank": 6},
        {"team": "Smith", "rank": 7},
        {"team": "Chras", "rank": 8},
        {"team": "Fishback", "rank": 9},
        {"team": "Hargrave", "rank": 10},
        {"team": "Party Dave", "rank": 11},
        {"team": "Meatman", "rank": 12},
    ],

    2016: [
        {"team": "Hargrave", "rank": 1},
        {"team": "Chras", "rank": 2},
        {"team": "Candyman", "rank": 3},
        {"team": "Meatman", "rank": 4},
        {"team": "T-Bone", "rank": 5},
        {"team": "Jimmy", "rank": 6},
        {"team": "Fishback", "rank": 7},
        {"team": "Cheeto", "rank": 8},
        {"team": "Party Dave", "rank": 9},
        {"team": "Smith", "rank": 10},
        {"team": "Berger", "rank": 11},
        {"team": "Steed", "rank": 12},
    ],

    2017: [
        {"team": "Smith", "rank": 1},
        {"team": "Candyman", "rank": 2},
        {"team": "Cheeto", "rank": 3},
        {"team": "Meatman", "rank": 4},
        {"team": "Berger", "rank": 5},
        {"team": "Steed", "rank": 6},
        {"team": "T-Bone", "rank": 7},
        {"team": "Fishback", "rank": 8},
        {"team": "Hargrave", "rank": 9},
        {"team": "Party Dave", "rank": 10},
        {"team": "Chras", "rank": 11},
        {"team": "Jimmy", "rank": 12},
    ],

    2018: [
        {"team": "Hargrave", "rank": 1},
        {"team": "Smith", "rank": 2},
        {"team": "Steed", "rank": 3},
        {"team": "T-Bone", "rank": 4},
        {"team": "Cheeto", "rank": 5},
        {"team": "Meatman", "rank": 6},
        {"team": "Party Dave", "rank": 7},
        {"team": "Chras", "rank": 8},
        {"team": "Jimmy", "rank": 9},
        {"team": "Candyman", "rank": 10},
        {"team": "Fishback", "rank": 11},
        {"team": "Berger", "rank": 12},
    ],

    2019: [
        {"team": "Cheeto", "rank": 1},
        {"team": "Party Dave", "rank": 2},
        {"team": "Candyman", "rank": 3},
        {"team": "Jimmy", "rank": 4},
        {"team": "Steed", "rank": 5},
        {"team": "Meatman", "rank": 6},
        {"team": "Berger", "rank": 7},
        {"team": "Fishback", "rank": 8},
        {"team": "Chras", "rank": 9},
        {"team": "T-Bone", "rank": 10},
        {"team": "Hargrave", "rank": 11},
        {"team": "Smith", "rank": 12},
    ],

    2020: [
        {"team": "Jimmy", "rank": 1},
        {"team": "Berger", "rank": 2},
        {"team": "Candyman", "rank": 3},
        {"team": "Fishback", "rank": 4},
        {"team": "Smith", "rank": 5},
        {"team": "Party Dave", "rank": 6},
        {"team": "Hargrave", "rank": 7},
        {"team": "T-Bone", "rank": 8},
        {"team": "Meatman", "rank": 9},
        {"team": "Cheeto", "rank": 10},
        {"team": "Steed", "rank": 11},
        {"team": "Chras", "rank": 12},
    ],

    2021: [
        {"team": "Fishback", "rank": 1},
        {"team": "Steed", "rank": 2},
        {"team": "Jimmy", "rank": 3},
        {"team": "Smith", "rank": 4},
        {"team": "Cheeto", "rank": 5},
        {"team": "Party Dave", "rank": 6},
        {"team": "Candyman", "rank": 7},
        {"team": "Meatman", "rank": 8},
        {"team": "T-Bone", "rank": 9},
        {"team": "Chras", "rank": 10},
        {"team": "Berger", "rank": 11},
        {"team": "Hargrave", "rank": 12},
    ],

    2022: [
        {"team": "Jimmy", "rank": 1},
        {"team": "T-Bone", "rank": 2},
        {"team": "Steed", "rank": 3},
        {"team": "Berger", "rank": 4},
        {"team": "Chras", "rank": 5},
        {"team": "Hargrave", "rank": 6},
        {"team": "Fishback", "rank": 7},
        {"team": "Meatman", "rank": 8},
        {"team": "Party Dave", "rank": 9},
        {"team": "Candyman", "rank": 10},
        {"team": "Cheeto", "rank": 11},
        {"team": "Smith", "rank": 12},
    ],

    2023: [
        {"team": "Jimmy", "rank": 1},
        {"team": "Fishback", "rank": 2},
        {"team": "Cheeto", "rank": 3},
        {"team": "Party Dave", "rank": 4},
        {"team": "Chras", "rank": 5},
        {"team": "Candyman", "rank": 6},
        {"team": "Steed", "rank": 7},
        {"team": "Hargrave", "rank": 8},
        {"team": "Smith", "rank": 9},
        {"team": "T-Bone", "rank": 10},
        {"team": "Meatman", "rank": 11},
        {"team": "Berger", "rank": 12},
    ],

    2024: [
        {"team": "T-Bone", "rank": 1},
        {"team": "Chras", "rank": 2},
        {"team": "Steed", "rank": 3},
        {"team": "Cheeto", "rank": 4},
        {"team": "Party Dave", "rank": 5},
        {"team": "Meatman", "rank": 6},
        {"team": "Fishback", "rank": 7},
        {"team": "Candyman", "rank": 8},
        {"team": "Smith", "rank": 9},
        {"team": "Berger", "rank": 10},
        {"team": "Jimmy", "rank": 11},
        {"team": "Hargrave", "rank": 12},
    ],

    2025: [
        {"team": "Hargrave", "rank": 1},
        {"team": "Jimmy", "rank": 2},
        {"team": "Berger", "rank": 3},
        {"team": "Fishback", "rank": 4},
        {"team": "T-Bone", "rank": 5},
        {"team": "Steed", "rank": 6},
        {"team": "Smith", "rank": 7},
        {"team": "Cheeto", "rank": 8},
        {"team": "Meatman", "rank": 9},
        {"team": "Candyman", "rank": 10},
        {"team": "Chras", "rank": 11},
        {"team": "Party Dave", "rank": 12},
    ],
}

# =========================
# Colors per owner (for bars)
# =========================

TEAM_COLORS = {
    "Steed": "#1f77b4",
    "Jimmy": "#ff7f0e",
    "Cheeto": "#2ca02c",
    "Meatman": "#d62728",
    "Towne": "#9467bd",
    "Hargrave": "#8c564b",
    "Smith": "#e377c2",
    "Candyman": "#7f7f7f",
    "Spins": "#bcbd22",
    "Party Dave": "#17becf",
    "Fishback": "#aec7e8",
    "Berger": "#ffbb78",
    "T-Bone": "#98df8a",
    "Chras": "#ff9896",
}

# =========================
# Lottery weighting
# =========================

def balls_for_rank(rank: int, n_teams: int, lottery_type: str = "heavy") -> int:
    """
    rank: 1 = BEST record, n_teams = WORST record

    lottery_type:
      - "equal": every team gets 1 ball
      - "medium": moderate weighting (worse finish gets more balls, but compressed)
      - "heavy": exponential weighting: 1,2,4,8,...
    """
    if lottery_type == "equal":
        # Everyone has the same odds
        return 1
    elif lottery_type == "medium":
        # Mild disadvantage to good finishers
        # Example: ranks 1..12 -> balls roughly 1..6
        return 1 + (rank - 1) // 2
    else:  # "heavy"
        # Dramatic advantage for worse finishers:
        # Rank 1 -> 1, Rank 2 -> 2, Rank 3 -> 4, Rank 4 -> 8 ...
        return 2 ** (rank - 1)

# =========================
# Standings loader
# =========================

def load_standings(year: int) -> pd.DataFrame:
    """
    Load hardcoded standings for the given year.
    Returns DataFrame with columns ['team', 'rank'].
    """
    if year not in STANDINGS_BY_YEAR:
        raise ValueError(f"No standings defined for year {year}")
    df = pd.DataFrame(STANDINGS_BY_YEAR[year])
    df["team"] = df["team"].astype(str)
    df["rank"] = df["rank"].astype(int)
    return df

# =========================
# Lottery logic
# =========================

@dataclass
class TeamEntry:
    team: str
    rank: int
    balls: int

def build_pool(df: pd.DataFrame, lottery_type: str) -> List[TeamEntry]:
    n = len(df)
    out = []
    for _, row in df.iterrows():
        out.append(
            TeamEntry(
                team=row["team"],
                rank=int(row["rank"]),
                balls=balls_for_rank(int(row["rank"]), n, lottery_type),
            )
        )
    return out

def draw_next(remaining: List[TeamEntry], rng: random.Random) -> TeamEntry:
    weights = np.array([t.balls for t in remaining], dtype=float)
    probs = weights / weights.sum()
    idx = rng.choices(range(len(remaining)), weights=probs, k=1)[0]
    return remaining[idx]

def remaining_probs(remaining: List[TeamEntry]) -> pd.DataFrame:
    weights = np.array([t.balls for t in remaining], dtype=float)
    probs = weights / weights.sum()
    return (
        pd.DataFrame(
            {
                "team": [t.team for t in remaining],
                "balls": [t.balls for t in remaining],
                "prob_next_pick": probs,
            }
        )
        .sort_values("prob_next_pick", ascending=False)
        .reset_index(drop=True)
    )

# =========================
# Dash app
# =========================

app = Dash(__name__)
app.title = "Rosko Rule 2.0 Template"
server = app.server  # for gunicorn

app.layout = html.Div(
    style={
        "maxWidth": 900,
        "margin": "0 auto",
        "fontFamily": "system-ui, -apple-system, Segoe UI, Roboto",
    },
    children=[
        html.H1("Rosko Rule 2.0 Template", style={"marginTop": 24}),
        html.Div(
            [
                html.Div(
                    [
                        html.Label("Season Year"),
                        dcc.Dropdown(
                            id="year-dd",
                            options=[
                                {"label": y, "value": y}
                                for y in range(2008, 2026)
                            ],
                            value=2025,  # default
                            clearable=False,
                            style={"width": 200},
                        ),
                    ],
                    style={"marginRight": 16},
                ),
                html.Div(
                    [
                        html.Label("Lottery Type"),
                        dcc.RadioItems(
                            id="lottery-type",
                            options=[
                                {
                                    "label": "Equal odds (1 ball each)",
                                    "value": "equal",
                                },
                                {
                                    "label": "Moderate weighting",
                                    "value": "medium",
                                },
                                {
                                    "label": "Heavy weighting (exponential)",
                                    "value": "heavy",
                                },
                            ],
                            value="heavy",
                            labelStyle={"display": "block"},
                            style={"marginTop": 4},
                        ),
                    ],
                    style={"marginRight": 16},
                ),
                html.Div(
                    [
                        html.Button(
                            "Start Lottery",
                            id="start-btn",
                            n_clicks=0,
                            style={"marginBottom": 8, "display": "block"},
                        ),
                        html.Button(
                            "Reset",
                            id="reset-btn",
                            n_clicks=0,
                            style={"display": "block"},
                        ),
                    ]
                ),
            ],
            style={
                "display": "flex",
                "alignItems": "flex-start",
                "gap": 8,
                "marginTop": 8,
                "marginBottom": 8,
            },
        ),
        html.Div(
            id="status-line", style={"marginBottom": 8, "fontWeight": 600}
        ),
        html.Div(
            id="countdown-line",
            style={"marginBottom": 16, "fontSize": 18},
        ),

        # Picks go here (lottery results)
        html.H3("Picks"),
        html.Ol(
            id="picks-list",
            style={"paddingLeft": 24, "lineHeight": "1.8"},
        ),

        # Chart and table below picks
        dcc.Graph(
            id="prob-chart",
            config={"displayModeBar": False},
            style={"height": 360},
        ),
        html.H3("Remaining Teams & Next Pick Probabilities"),
        dash_table.DataTable(
            id="prob-table",
            columns=[
                {"name": "Team", "id": "team"},
                {"name": "Balls", "id": "balls"},
                {
                    "name": "Prob Next Pick",
                    "id": "prob_next_pick",
                    "type": "numeric",
                    "format": {"specifier": ".2%"},
                },
            ],
            data=[],
            style_cell={"textAlign": "left", "padding": "8px"},
            style_table={"overflowX": "auto"},
            sort_action="native",
        ),

        # Interval timer
        dcc.Interval(id="tick", interval=1000, n_intervals=0),  # 1 sec

        # App state
        dcc.Store(
            id="state",
            data={
                "year": 2025,
                "remaining": [],
                "picks": [],
                "countdown": 5,  # 5-second delay between picks
                "running": False,
                "seed": 12345,
                "lottery_type": "heavy",
            },
        ),
    ],
)

# =========================
# Callbacks
# =========================

# Auto-load standings whenever year or lottery type changes
@app.callback(
    Output("state", "data"),
    Output("status-line", "children"),
    Input("year-dd", "value"),
    Input("lottery-type", "value"),
    State("state", "data"),
)
def load_standings_cb(year, lottery_type, state):
    df = load_standings(year)
    pool = build_pool(df, lottery_type)
    remaining = [{"team": t.team, "rank": t.rank, "balls": t.balls} for t in pool]
    state.update(
        {
            "year": year,
            "remaining": remaining,
            "picks": [],
            "countdown": 5,
            "running": False,
            "lottery_type": lottery_type,
        }
    )
    return (
        state,
        f"Loaded standings for {year}. {len(remaining)} teams. "
        f"Lottery type: {lottery_type}.",
    )

# Start lottery
@app.callback(
    Output("state", "data", allow_duplicate=True),
    Output("status-line", "children", allow_duplicate=True),
    Input("start-btn", "n_clicks"),
    State("state", "data"),
    prevent_initial_call=True,
)
def start_cb(n_clicks, state):
    if not state["remaining"]:
        return state, "Select a season (standings auto-load)."
    if len(state["picks"]) >= len(state["remaining"]):
        return state, "All picks completed."

    # New: reseed based on current time (nanoseconds)
    new_seed = int(time.time_ns() % (2**31 - 1))
    state["seed"] = new_seed

    state["running"] = True
    state["countdown"] = 5
    return state, "Lottery running…"

# Reset
@app.callback(
    Output("state", "data", allow_duplicate=True),
    Output("status-line", "children", allow_duplicate=True),
    Output("countdown-line", "children", allow_duplicate=True),
    Input("reset-btn", "n_clicks"),
    State("state", "data"),
    prevent_initial_call=True,
)
def reset_cb(n_clicks, state):
    state.update(
        {
            "remaining": [],
            "picks": [],
            "running": False,
            "countdown": 5,
        }
    )
    return state, "Reset. Change year or lottery type to reload standings.", ""

# Timer: countdown + drawing
@app.callback(
    Output("state", "data", allow_duplicate=True),
    Output("countdown-line", "children"),
    Output("status-line", "children", allow_duplicate=True),
    Input("tick", "n_intervals"),
    State("state", "data"),
    prevent_initial_call=True,
)
def tick_cb(_, state):
    if not state["running"] or not state["remaining"]:
        return state, "", (
            "Ready." if state["remaining"] else "Select a season."
        )

    # If already complete
    if len(state["picks"]) >= len(state["remaining"]):
        state["running"] = False
        return state, "", "All picks completed."

    c = state["countdown"]

    if c > 1:
        # Decrement countdown, no draw yet
        state["countdown"] = c - 1
        return state, f"Drawing next pick in {c-1}…", "Lottery running…"

    # c <= 1: time to draw
    rng = random.Random(state["seed"] + len(state["picks"]) + 1)
    remaining_entries = [
        TeamEntry(**t) for t in state["remaining"] if t["team"] not in state["picks"]
    ]
    if not remaining_entries:
        state["running"] = False
        return state, "", "All picks completed."

    winner = draw_next(remaining_entries, rng)
    state["picks"].append(winner.team)

    total_teams = len(state["remaining"])
    if len(state["picks"]) == total_teams:
        state["running"] = False
        countdown_text = ""
        status = "All picks completed."
    else:
        state["countdown"] = 5
        countdown_text = "Drawing next pick in 5…"
        status = "Lottery running…"

    return state, countdown_text, status

# Update probabilities chart + table
@app.callback(
    Output("prob-chart", "figure"),
    Output("prob-table", "data"),
    Input("state", "data"),
)
def update_probs(state):
    remaining_entries = [
        TeamEntry(**t) for t in state["remaining"] if t["team"] not in state["picks"]
    ]
    if not remaining_entries:
        fig = go.Figure()
        fig.update_layout(margin=dict(l=20, r=20, t=20, b=20))
        return fig, []

    dfp = remaining_probs(remaining_entries)

    colors = [TEAM_COLORS.get(team, "#636efa") for team in dfp["team"]]

    fig = go.Figure()
    fig.add_bar(
        x=dfp["team"],
        y=dfp["prob_next_pick"],
        marker_color=colors,
    )

    max_prob = dfp["prob_next_pick"].max()
    fig.update_yaxes(range=[0, max_prob * 1.25])

    fig.update_layout(
        yaxis=dict(title="Probability of Next Pick", tickformat=".0%"),
        xaxis=dict(title="Team"),
        margin=dict(l=20, r=20, t=20, b=60),
    )

    return fig, dfp.to_dict("records")

# Update picks list
@app.callback(
    Output("picks-list", "children"),
    Input("state", "data"),
)
def update_picks(state):
    items = []
    for i, team in enumerate(state["picks"], start=1):
        items.append(html.Li(f"Pick {i}: {team}"))
    return items

if __name__ == "__main__":
    app.run(debug=True)




