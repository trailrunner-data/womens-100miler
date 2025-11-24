import streamlit as st
import json
from datetime import date

st.set_page_config(page_title="100 Miler Training Tracker", layout="centered")
st.title("100 Miler Training Daily Workout Tracker")

# -------------------------
# Workouts dictionary: Full Phases x Week Types x Days
# -------------------------
workouts = {

    # -------------------------
    # Phase 1
    # -------------------------
    "Phase 1": {
        "Regular": {
            0: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges - 2 sets per side, 5-8 reps",
                              "Clam Shells - 2 sets per side, 8-12 reps",
                              "Swimmers - 2 sets per side, 3-5 reps",
                              "One Foot Balance"],
                "run": ["Rest from running or 2-3 EASY miles"]},
            1: {"strength": ["6 Minute Legs",
                              "Knee to Each Elbow Core Exercise - 10 per side",
                              "Stomach Vacuums x5"],
                "run": ["Speed Intervals: 15 min warm-up, 1 min hard / 1.5 min walk x8-12, 10 min cool down",
                        "Or 30-60 min jog / 3-5 miles"]},
            2: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges - 2 sets per side, 5-8 reps",
                              "Foot Contact Time Hop - 10 per side",
                              "Single Leg Dead Lift - 2 sets per side, 6 reps"],
                "run": ["Optional easy run"]},
            3: {"strength": ["6 Minute Legs",
                              "Heel Slides - 2 sets of 10",
                              "Foot Curls - 1 minute per side",
                              "Knee to Elbow Core - 10 per side"],
                "run": ["Easy slow run 30-60 min"]},
            4: {"strength": ["Flat Step-Ups - 2 sets per side, 15 reps",
                              "One Foot Hop Contact Drill - 2 sets of 10",
                              "Single Leg Dead Lift - 2 sets per side, 6 reps"],
                "run": ["Rest"]},
            5: {"strength": [],
                "run": ["1-1.5 Hours Hill Repeats (Speed Focus)"]},
            6: {"strength": [],
                "run": ["3-3:15 Hours Trail Run, maintain even effort"]}
        },
        "Hard": {
            0: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges - 2x5-8",
                              "Clam Shells - 2x8-12",
                              "Swimmers - 2x3-5",
                              "One Foot Balance"],
                "run": ["3-5 Miles slow & easy"]},
            1: {"strength": ["6 Minute Legs",
                              "Knee to Each Elbow - 10 per side",
                              "Stomach Vacuums x5"],
                "run": ["6 x [10 min warm-up, 5 min sustainable hard pace, 5 min jog] + 5 min cool down",
                        "Or 4-7 miles slow"]},
            2: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges - 2x5-8",
                              "Foot Contact Time Hop - 10 per side",
                              "Single Leg Dead Lift - 2x6"],
                "run": ["Same as above"]},
            3: {"strength": ["6 Minute Legs",
                              "Heel Slides - 2x10",
                              "Foot Curls - 1 min per side",
                              "Knee to Elbow Core - 10 per side"],
                "run": ["7-10 Miles slow"]},
            4: {"strength": ["Flat Step-Ups - 2x15",
                              "One Foot Hop Contact Drill - 2x10",
                              "Single Leg Dead Lift - 2x6"],
                "run": ["REST YER BUTT!!"]},
            5: {"strength": [],
                "run": ["Run 3 hours - record pace and distance"]},
            6: {"strength": [],
                "run": ["Run 4-4.5 hours - record pace and distance"]}
        },
        "Recovery": {
            0: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges - 2x5-8",
                              "Clam Shells - 2x8-12",
                              "Swimmers - 2x3-5",
                              "One Foot Balance"],
                "run": ["REST!!"]},
            1: {"strength": ["6 Minute Legs",
                              "Knee to Each Elbow - 10 per side",
                              "Stomach Vacuums x5"],
                "run": ["Intervals from Phase 1 but only 6 reps"]},
            2: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges - 2x5-8",
                              "Foot Contact Time Hop - 10 per side",
                              "Single Leg Dead Lift - 2x6"],
                "run": ["3-4 Miles slow & easy"]},
            3: {"strength": ["6 Minute Legs",
                              "Heel Slides - 2x10",
                              "Foot Curls - 1 min per side",
                              "Knee to Elbow Core - 10 per side"],
                "run": ["3-5 Miles slow & easy"]},
            4: {"strength": ["Flat Step-Ups - 2x15",
                              "One Foot Hop Contact Drill - 2x10",
                              "Single Leg Dead Lift - 2x6"],
                "run": ["REST"]},
            5: {"strength": [],
                "run": ["Speed Repeat Hills - max 1 hour"]},
            6: {"strength": [],
                "run": ["1-2 hours easy run or hike"]}
        }
    },

    # -------------------------
    # Phase 2
    # -------------------------
    "Phase 2": {
        "Regular": {
            0: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges w/Theraband - 2x5-8",
                              "Clam Shells - 2x8-12",
                              "Swimmers - 2x3-5",
                              "One Foot Tilts on Wobbleboard - 1 min per side"],
                "run": ["Rest or 2-3 EASY miles"]},
            1: {"strength": ["Proprioception 6 Minute Legs - eyes closed",
                              "Alternating Arm/Leg Extensions - 1x10",
                              "Knee to Each Elbow - 10 per side",
                              "Stomach Vacuums x5"],
                "run": ["Speed Intervals: 15 min warm-up, 2 min hard / 2 min walk x8-12, 10 min cool down",
                        "Or 30-60 min jog / 3-5 miles"]},
            2: {"strength": ["Hip Hikes - 10 per side",
                              "Single Leg Glute Bridges w/Theraband - 2x5-8",
                              "Foot Contact Time Hop - 10 per side",
                              "Single Leg Dead Lift w/small dumbbell - 2x6"],
                "run": ["Optional easy run"]},
            3: {"strength": ["Proprioception 6 Minute Legs - eyes closed",
                              "Heel Slides - 2x10",
                              "Foot Curls - 1 min per side",
                              "Knee to Elbow Core - 10 per side"],
                "run": ["Easy slow run 30-60 min"]},
            4: {"strength": ["Flat Step-Ups - 2x15",
                              "Foot Contact Time Hop Drill - 2x10",
                              "Single Leg Dead Lift w/small dumbbell - 2x6",
                              "Alternating Arm/Leg Extensions - 1x10"],
                "run": ["Rest"]},
            5: {"strength": ["Lateral Skater Jumps - 1 min"],
                "run": ["1-2 hrs Speed/Endurance Hills or 2-2.5 hr run once per month"]},
            6: {"strength": [],
                "run": ["~4 Hours long trail run"]}
        },
        "Hard": {
            0: {"strength": ["Same as Regular phase exercises"],
                "run": ["3-5 Miles slow & easy"]},
            1: {"strength": ["Same as Regular phase exercises"],
                "run": ["6 x [10 min warm-up, 5 min sustainable hard pace, 5 min jog] + 5 min cool down",
                        "Or 4-7 miles slow"]},
            2: {"strength": ["Same as Regular phase exercises"],
                "run": ["Same as above"]},
            3: {"strength": ["Same as Regular phase exercises"],
                "run": ["7-10 Miles slow"]},
            4: {"strength": ["Same as Regular phase exercises"],
                "run": ["REST YER BUTT!!"]},
            5: {"strength": [],
                "run": ["Run 3 hours"]},
            6: {"strength": [],
                "run": ["Run 4-4.5 hours"]}
        },
        "Recovery": {
            0: {"strength": ["Same as Regular phase exercises"],
                "run": ["REST!!"]},
            1: {"strength": ["Same as Regular phase exercises"],
                "run": ["Intervals from Phase 2 but only 6 reps"]},
            2: {"strength": ["Same as Regular phase exercises"],
                "run": ["3-4 miles slow & easy"]},
            3: {"strength": ["Same as Regular phase exercises"],
                "run": ["3-5 miles slow & easy"]},
            4: {"strength": ["Same as Regular phase exercises"],
                "run": ["REST"]},
            5: {"strength": [],
                "run": ["Speed Repeat Hills - max 1 hour"]},
            6: {"strength": [],
                "run": ["1-2 hours easy run or hike"]}
        }
    },

    # -------------------------
    # Phase 3
    # -------------------------
    "Phase 3": {
        "Regular": {
            0: {"strength": ["Alternating Arm/Leg Extension - 3x4-6",
                              "Clamshells - 2x8-12",
                              "Single Leg Glute Bridge - 3x8",
                              "One Foot Tilts on Wobbleboard - 2x10"],
                "run": ["Rest or 2-3 EASY miles"]},
            1: {"strength": ["Proprioception 6 Minute Legs - eyes closed",
                              "Knee to Each Elbow Core - 20 per side",
                              "One Arm Dumbbell Snatch - 2x8"],
                "run": ["Speed intervals: 3 min hard / 2 min shuffle x 10-12 reps; or 2 min x8"]},
            2: {"strength": ["Single Leg Dead Lifts - 3x6",
                              "Single Leg Glute Bridges - 3x6-8",
                              "Optional: One Arm Dumbbell Snatch - 2x8"],
                "run": ["Optional easy run"]},
            3: {"strength": ["Hip Hikes - 2x10",
                              "Foot Curls - 1 min per side"],
                "run": ["Easy Slow Run 30-60 min"]},
            4: {"strength": ["Single Leg Dead Lift - 3x6",
                              "Optional Wobbleboard progressions"],
                "run": ["Rest"]},
            5: {"strength": ["Lateral Skater Jumps - 1 min",
                              "Knee to Elbow Core post-hills"],
                "run": ["1-1.5 hrs Speed/Endurance Hills or 2-2.5 hr run once per month"]},
            6: {"strength": [],
                "run": ["Approximately 4-5 Hours Long Trail Run"]}
        },
        "Hard": {
            0: {"strength": ["Same as Regular phase exercises"],
                "run": ["3-5 Miles slow & easy"]},
            1: {"strength": ["Same as Regular phase exercises"],
                "run": ["6 x [10 min warm-up, 5 min sustainable hard pace, 5 min jog] + 5 min cool down",
                        "Or 4-7 miles slow"]},
            2: {"strength": ["Same as Regular phase exercises"],
                "run": ["Same as above"]},
            3: {"strength": ["Same as Regular phase exercises"],
                "run": ["7-10 Miles slow"]},
            4: {"strength": ["Same as Regular phase exercises"],
                "run": ["REST YER BUTT!!"]},
            5: {"strength": [],
                "run": ["Run 3 hours"]},
            6: {"strength": [],
                "run": ["Run 4-4.5 hours"]}
        },
        "Recovery": {
            0: {"strength": ["Same as Regular phase exercises"],
                "run": ["REST!!"]},
            1: {"strength": ["Same as Regular phase exercises"],
                "run": ["Intervals from Phase 3 but only 6 reps"]},
            2: {"strength": ["Same as Regular phase exercises"],
                "run": ["3-4 miles slow & easy"]},
            3: {"strength": ["Same as Regular phase exercises"],
                "run": ["3-5 miles slow & easy"]},
            4: {"strength": ["Same as Regular phase exercises"],
                "run": ["REST"]},
            5: {"strength": [],
                "run": ["Speed Repeat Hills - max 1 hour"]},
            6: {"strength": [],
                "run": ["1-2 hours easy run or hike"]}
        }
    }
}

# -------------------------
# Initialize session state for local history
# -------------------------
if "history" not in st.session_state:
    st.session_state.history = {}

# -------------------------
# User selections
# -------------------------
phase = st.selectbox("Select Phase:", list(workouts.keys()))
week_type = st.radio("Select Week Type:", ["Regular", "Hard", "Recovery"])
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
today_index = date.today().weekday()
day_selected = st.selectbox("Select Day of Week:", days, index=today_index)
day_index = days.index(day_selected)

user_day_key = f"{phase}_{week_type}_{day_selected}_{str(date.today())}"

# -------------------------
# Display exercises with checkboxes
# -------------------------
daily_workout = workouts[phase][week_type].get(day_index, {"strength": [], "run": []})

st.subheader(f"Workout for {day_selected} ({week_type} Week, {phase})")

st.markdown("**Strength Exercises:**")
strength_completed = []
for exercise in daily_workout["strength"]:
    checked = exercise in st.session_state.history.get(user_day_key, {}).get("strength", [])
    if st.checkbox(exercise, value=checked):
        strength_completed.append(exercise)

st.markdown("**Running / Cardio:**")
run_completed = []
for run_item in daily_workout["run"]:
    checked = run_item in st.session_state.history.get(user_day_key, {}).get("run", [])
    if st.checkbox(run_item, value=checked):
        run_completed.append(run_item)

# -------------------------
# Save progress automatically in session_state
# -------------------------
st.session_state.history[user_day_key] = {
    "strength": strength_completed,
    "run": run_completed,
    "full_workout": daily_workout
}

# -------------------------
# Optional download button for backup
# -------------------------
st.download_button(
    label="Download your workout history JSON",
    data=json.dumps(st.session_state.history, indent=2),
    file_name="workout_history.json",
    mime="application/json"
)

st.success("Progress is saved locally! You don’t need to re-upload.")

