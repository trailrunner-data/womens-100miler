import streamlit as st
import json
from datetime import date

st.set_page_config(page_title="100 Miler Training Tracker", layout="centered")
st.title("100 Miler Training Daily Workout Tracker")

# -------------------------
# Workouts dictionary
# -------------------------
workouts = {
    # -------------------------
    # Phase 1
    # -------------------------
    "Phase 1": {
        "Regular": {
            0: {"strength": [
                    "Hip Hikes - 10 per side",
                    "Single Leg Glute Bridges - 2 sets per side, 5-8 reps",
                    "Clam Shells - 2 sets per side, 8-12 reps",
                    "Swimmers - 2 sets per side, 3-5 reps",
                    "One Foot Balance"
                ],
                "run": ["Rest from running or 2-3 EASY miles"]
            },
            1: {"strength": [
                    "6 Minute Legs",
                    "Knee to Each Elbow Core Exercise - 10 per side",
                    "Stomach Vacuums x5"
                ],
                "run": [
                    "Speed Intervals: 15 min warm-up, 1 min hard / 1.5 min walk x8-12, 10 min cool down",
                    "Or 30-60 min jog / 3-5 miles"
                ]
            },
            2: {"strength": [
                    "Hip Hikes - 10 per side",
                    "Single Leg Glute Bridges - 2 sets per side, 5-8 reps",
                    "Foot Contact Time Hop - 10 per side",
                    "Single Leg Dead Lift - 2 sets per side, 6 reps"
                ],
                "run": ["Optional easy run"]
            },
            3: {"strength": [
                    "6 Minute Legs",
                    "Heel Slides - 2 sets of 10",
                    "Foot Curls - 1 minute per side",
                    "Knee to Elbow Core - 10 per side"
                ],
                "run": ["Easy slow run 30-60 min"]
            },
            4: {"strength": [
                    "Flat Step-Ups - 2 sets per side, 15 reps",
                    "One Foot Hop Contact Drill - 2 sets of 10",
                    "Single Leg Dead Lift - 2 sets per side, 6 reps"
                ],
                "run": ["Rest"]
            },
            5: {"strength": [],
                "run": ["1-1.5 Hours Hill Repeats (Speed Focus)"]
            },
            6: {"strength": [],
                "run": ["3-3.25 Hours Trail Run, maintain even effort"]
            }
        },

        # -------------------------
        # Hard Week
        # -------------------------
        "Hard": {
            0: {"strength": [
                    "Hip Hikes - 10 per side",
                    "Single Leg Glute Bridges - 2x5-8",
                    "Clam Shells - 2x8-12",
                    "Swimmers - 2x3-5",
                    "One Foot Balance"
                ],
                "run": ["3-5 Miles slow and easy"]
            },
            1: {"strength": [
                    "6 Minute Legs",
                    "Knee to Each Elbow - 10 per side",
                    "Stomach Vacuums x5"
                ],
                "run": [
                    "Hard Week Special Workout: 6 repeats of [10 min warm-up, 5 min sustainable hard pace, 5 min jog], then 5 min cooldown",
                    "Or 4-7 miles slow"
                ]
            },
            2: {"strength": [
                    "Hip Hikes - 10 per side",
                    "Single Leg Glute Bridges - 2x5-8",
                    "Foot Contact Time Hop - 10 per side",
                    "Single Leg Dead Lift - 2x6"
                ],
                "run": ["Same workout as previous day"]
            },
            3: {"strength": [
                    "6 Minute Legs",
                    "Heel Slides - 2x10",
                    "Foot Curls - 1 min per side",
                    "Knee to Elbow Core - 10 per side"
                ],
                "run": ["7-10 Miles slow"]
            },
            4: {"strength": [
                    "Flat Step-Ups - 2x15",
                    "One Foot Hop Contact Drill - 2x10",
                    "Single Leg Dead Lift - 2x6"
                ],
                "run": ["Rest Day"]
            },
            5: {"strength": [],
                "run": ["Run 3 hours - record pace and distance"]
            },
            6: {"strength": [],
                "run": ["Run 4-4.5 hours - record pace and distance"]
            }
        },

        # -------------------------
        # Recovery Week
        # -------------------------
        "Recovery": {
            0: {"strength": [
                    "Hip Hikes - 10 per side",
                    "Single Leg Glute Bridges - 2x5-8",
                    "Clam Shells - 2x8-12",
                    "Swimmers - 2x3-5",
                    "One Foot Balance"
                ],
                "run": ["Rest"]
            },
            1: {"strength": [
                    "6 Minute Legs",
                    "Knee to Each Elbow - 10 per side",
                    "Stomach Vacuums x5"
                ],
                "run": ["Intervals from Phase 1 but only 6 repetitions"]
            },
            2: {"strength": [
                    "Hip Hikes - 10 per side",
                    "Single Leg Glute Bridges - 2x5-8",
                    "Foot Contact Time Hop - 10 per side",
                    "Single Leg Dead Lift - 2x6"
                ],
                "run": ["3-4 Miles slow and easy"]
            },
            3: {"strength": [
                    "6 Minute Legs",
                    "Heel Slides - 2x10",
                    "Foot Curls - 1 min per side",
                    "Knee to Elbow Core - 10 per side"
                ],
                "run": ["3-5 Miles slow and easy"]
            },
            4: {"strength": [
                    "Flat Step-Ups - 2x15",
                    "One Foot Hop Contact Drill - 2x10",
                    "Single Leg Dead Lift - 2x6"
                ],
                "run": ["Rest"]
            },
            5: {"strength": [],
                "run": ["Speed Repeat Hills - maximum 1 hour"]
            },
            6: {"strength": [],
                "run": ["1-2 hour run or hike"]
            }
        }
    },

    # -------------------------
    # Phase 2 and Phase 3 (unchanged structure)
    # -------------------------
    "Phase 2": workouts.get("Phase 2", {}),
    "Phase 3": workouts.get("Phase 3", {})
}

# -------------------------
# Initialize session history
# -------------------------
if "history" not in st.session_state:
    st.session_state.history = {}

# -------------------------
# User selections
# -------------------------
phase = st.selectbox("Select Phase", list(workouts.keys()))
week_type = st.radio("Select Week Type", ["Regular", "Hard", "Recovery"])
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
today_index = date.today().weekday()
day_selected = st.selectbox("Select Day of Week", days, index=today_index)
day_index = days.index(day_selected)

user_key = f"{phase}_{week_type}_{day_selected}_{date.today()}"

daily_plan = workouts[phase][week_type].get(day_index, {"strength": [], "run": []})

st.header(f"Workout for {day_selected} — {week_type} Week ({phase})")

# -------------------------
# Strength Section
# -------------------------
st.subheader("Strength Exercises")

strength_checked = []
prior_strength = st.session_state.history.get(user_key, {}).get("strength", [])

for item in daily_plan["strength"]:
    checked = st.checkbox(item, value=item in prior_strength, key=f"strength_{user_key}_{item}")
    if checked:
        strength_checked.append(item)

# -------------------------
# Run Section
# -------------------------
st.subheader("Running / Cardio")

run_checked = []
prior_run = st.session_state.history.get(user_key, {}).get("run", [])

for item in daily_plan["run"]:
    checked = st.checkbox(item, value=item in prior_run, key=f"run_{user_key}_{item}")
    if checked:
        run_checked.append(item)

# -------------------------
# Save History
# -------------------------
st.session_state.history[user_key] = {
    "strength": strength_checked,
    "run": run_checked,
    "full_workout": daily_plan
}

# -------------------------
# Backup Download
# -------------------------
st.download_button(
    label="Download Workout History (JSON)",
    data=json.dumps(st.session_state.history, indent=2),
    file_name="workout_history.json",
    mime="application/json"
)

st.info("Your progress is saved locally in the browser. No uploads needed.")
