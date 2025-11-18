# team_attack_points_app.py
import streamlit as st
import pandas as pd

# Attack points table
ATTACK_POINTS = {
    "COMIC HAND":        [100,110,120,130,145,160,175,195,215,235,260,285,315,345,380,420,460,505,555,610],
    "SHRINK RAY":        [300,330,365,400,440,485,535,590,650,715,785,865,950,1045,1150,1265,1390,1530,1685,1855],
    "ROCK MONSTER":      [200,220,240,265,290,320,350,385,425,470,515,565,620,680,750,825,910,1000,1100,1210],
    "NOT IN KANSAS":     [300,330,365,400,440,485,535,590,650,715,785,865,950,1045,1150,1265,1390,1530,1685,1855],
    "MAGNETISM":         [300,330,365,400,440,485,535,590,650,715,785,865,950,1045,1150,1265,1390,1530,1685,1855],
    "TENTACLE VORTEX":   [200,220,240,265,290,320,350,385,425,470,515,565,620,680,750,825,910,1000,1100,1210],
    "VU ROBOT":          [400,440,485,535,590,650,715,785,865,950,1045,1150,1265,1390,1530,1685,1855,2040,2245,2470],
    "DISCO TWISTER":     [600,660,725,800,880,970,1065,1170,1285,1415,1555,1710,1880,2070,2275,2505,2755,3030,3335,3670],
    "PLANT MONSTER":     [400,440,485,535,590,650,715,785,865,950,1045,1150,1265,1390,1530,1685,1855,2040,2245,2470],
    "BLITZASTER":        [600,660,725,800,880,970,1065,1170,1285,1415,1555,1710,1880,2070,2275,2505,2755,3030,3335,3670],
    "FISHASTER":         [700,770,845,930,1025,1130,1245,1415,1560,1655,1820,2000,2200,2420,2660,2925,3220,3540,3895,4285],
    "ANCIENT CURSE":     [800,880,970,1065,1170,1285,1415,1555,1710,1880,2070,2275,2505,2755,3030,3335,3670,4035,4440,4885],
    "HANDS OF DOOM":     [800,880,970,1065,1170,1285,1415,1555,1710,1880,2070,2275,2505,2755,3030,3335,3670,4035,4440,4885],
    "16 TONS":           [600,660,725,800,880,970,1065,1170,1285,1415,1555,1710,1880,2070,2275,2505,2755,3030,3335,3670],
    "SPIDERS":           [900,990,1090,1200,1320,1455,1595,1755,1930,2125,2340,2575,2835,3120,3430,3775,4155,4570,5025,5530],
    "DANCING SHOES":     [1000,1100,1210,1330,1465,1610,1770,1945,2140,2355,2590,2850,3135,3450,3795,4175,4595,5055,5560,6115],
    "BUILDING PORTAL":   [800,880,970,1065,1170,1285,1415,1555,1710,1880,2070,2275,2505,2755,3030,3335,3670,4035,4440,4885],
    "MOVIE MONSTER":     [1000,1100,1210,1330,1465,1610,1770,1945,2140,2355,2590,2850,3135,3450,3795,4175,4595,5055,5560,6115],
    "HISSY FIT":         [800,880,970,1065,1170,1285,1415,1555,1710,1880,2070,2275,2505,2755,3030,3335,3670,4035,4440,4885],
    "MELLOW BELLOW":     [1100,1210,1330,1465,1610,1770,1945,2140,2355,2590,2850,3135,3450,3795,4175,4595,5055,5560,6115,6725],
    "DOOMSDAY QUACK":    [100,110,120,130,145,160,175,195,215,235,260,285,315,345,380,420,460,505,555,610],
    "ELECTRIC DIETY":    [300,330,365,400,440,485,535,590,650,715,785,865,950,1045,1150,1265,1390,1530,1685,1855],
    "SHIELD BUSTER":     [700,850,1000,1150,1300,1450,1600,1750,1900,2050,2200,2300,2500,2650,2800,2950,3100,3250,3400,3550],
    "ZEST FROM ABOVE":   [700,770,847,932,1025,1127,1240,1364,1501,1651,1816,1997,2197,2417,2660,2925,3220,3540,3895,4285],
}

ATTACK_LIST = list(ATTACK_POINTS.keys())
MAX_LEVEL = 20

def level_to_points(attack_name: str, level) -> int:
    if attack_name not in ATTACK_POINTS:
        return 0
    if level in (None, ""):
        return 0
    try:
        level = int(level)
    except Exception:
        return 0
    if level <= 0:
        return 0
    if level > MAX_LEVEL:
        level = MAX_LEVEL
    return ATTACK_POINTS[attack_name][level - 1]

st.set_page_config(page_title="Attack Points – Team Tool", layout="wide")
st.title("⚔️ Attack Level Points – Team Tool")

st.markdown(
    "Choose roster size and attacks, then enter levels. "
    "Summary uses **only rows where Player is filled**, "
    "so averages are based on the actual number of players, not 13/19/25."
)

roster_size = st.sidebar.radio("Roster size", [13, 19, 25], index=1)
num_attacks = st.sidebar.number_input("Number of attacks", 1, 24, 3)

st.subheader("Pick attacks")
attacks = []
columns = st.columns(3)
for i in range(num_attacks):
    with columns[i % 3]:
        atk = st.selectbox(f"Attack {i+1}", ["(none)"] + ATTACK_LIST, key=f"atk_{i+1}")
    attacks.append(atk if atk != "(none)" else None)

st.subheader("Enter player names + levels")
level_cols = [f"A{i+1}" for i in range(num_attacks)]
base_cols = ["Player"] + level_cols
default_data = [[""] + [0]*num_attacks for _ in range(roster_size)]

df_input = st.data_editor(
    pd.DataFrame(default_data, columns=base_cols),
    num_rows="fixed",
    use_container_width=True,
    key="levels_editor",
    column_config={
        "Player": st.column_config.TextColumn("Player"),
        **{
            col: st.column_config.NumberColumn(
                col,
                min_value=0,
                max_value=MAX_LEVEL,
                step=1,
                help="Level 0–20",
            )
            for col in level_cols
        },
    },
)

# Mask: only rows where Player name is non-empty
player_mask = df_input["Player"].astype(str).str.strip() != ""

st.subheader("Points per player")

points_df = pd.DataFrame()
points_df["Player"] = df_input["Player"]

summary_rows = []

for i, atk in enumerate(attacks):
    lvl_col = f"A{i+1}"
    if atk:
        pts_col_name = atk
        points_df[pts_col_name] = df_input[lvl_col].apply(lambda lvl: level_to_points(atk, lvl))
    else:
        pts_col_name = f"Attack {i+1}"
        points_df[pts_col_name] = 0

    # Total points: sum only over rows with a real player
    col_points = points_df.loc[player_mask, pts_col_name]
    total_points = int(col_points.sum())

    # Level averages use level column, filtered to real players
    levels = df_input.loc[player_mask, lvl_col].astype(float)

    if len(levels) > 0:
        level_avg_all = float(levels.mean())
    else:
        level_avg_all = 0.0

    non_zero_levels = levels[levels > 0]
    if len(non_zero_levels) > 0:
        level_avg_nonzero = float(non_zero_levels.mean())
    else:
        level_avg_nonzero = 0.0

    summary_rows.append(
        {
            "Attack": pts_col_name,
            "Total points": total_points,
            "Level average (all players)": round(level_avg_all, 2),
            "Level average (non-zero only)": round(level_avg_nonzero, 2),
        }
    )

st.dataframe(points_df, use_container_width=True)

st.subheader("Totals & level averages per attack")
summary_df = pd.DataFrame(summary_rows)
st.dataframe(summary_df, use_container_width=True)

st.subheader("Export results")

points_csv = points_df.to_csv(index=False).encode("utf-8")
summary_csv = summary_df.to_csv(index=False).encode("utf-8")

col1, col2 = st.columns(2)
with col1:
    st.download_button(
        "Download player points CSV",
        data=points_csv,
        file_name="attack_points_players.csv",
        mime="text/csv",
    )
with col2:
    st.download_button(
        "Download attack summary CSV",
        data=summary_csv,
        file_name="attack_points_summary.csv",
        mime="text/csv",
    )
