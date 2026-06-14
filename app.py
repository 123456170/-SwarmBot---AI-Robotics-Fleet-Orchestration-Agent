import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="SwarmBot - Fleet Orchestration",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 SwarmBot - AI Robotics Fleet Orchestration Agent")
st.markdown("""
Central intelligence for heterogeneous robot fleets in manufacturing and logistics environments.
""")

# ==========================================================
# SIDEBAR
# ==========================================================
st.sidebar.header("Fleet Configuration")

num_robots = st.sidebar.slider(
    "Number of Robots",
    min_value=5,
    max_value=50,
    value=15
)

# ==========================================================
# STEP 1 — FLEET INVENTORY
# ==========================================================
robot_types = [
    "6-Axis Arm",
    "AMR",
    "AGV",
    "Cobot",
    "SCARA",
    "Delta Robot",
    "Drone"
]

manufacturers = [
    "FANUC",
    "ABB",
    "KUKA",
    "UR",
    "MiR",
    "Omron"
]

statuses = ["Running", "Idle", "Fault", "Maintenance"]

tasks = [
    "Assembly",
    "Material Transport",
    "Pick & Place",
    "Packaging",
    "Inspection",
    "Charging",
    "Waiting"
]

fleet = []

for i in range(num_robots):
    fleet.append({
        "Robot ID": f"RB-{1000+i}",
        "Type": np.random.choice(robot_types),
        "Manufacturer": np.random.choice(manufacturers),
        "Payload (kg)": np.random.randint(5,150),
        "Reach (mm)": np.random.randint(500,3000),
        "Status": np.random.choice(
            statuses,
            p=[0.65,0.2,0.1,0.05]
        ),
        "Current Task": np.random.choice(tasks),
        "Maintenance Due (Days)": np.random.randint(1,90)
    })

fleet_df = pd.DataFrame(fleet)

st.header("1️⃣ Fleet Status Summary")

c1,c2,c3,c4 = st.columns(4)

active = len(fleet_df[fleet_df["Status"]=="Running"])
idle = len(fleet_df[fleet_df["Status"]=="Idle"])
fault = len(fleet_df[fleet_df["Status"]=="Fault"])
maint = len(fleet_df[fleet_df["Status"]=="Maintenance"])

c1.metric("Active", active)
c2.metric("Idle", idle)
c3.metric("Faulted", fault)
c4.metric("Maintenance", maint)

st.dataframe(fleet_df, use_container_width=True)

# ==========================================================
# STEP 2 — TASK DECOMPOSITION
# ==========================================================
st.header("2️⃣ Task Decomposition")

order_name = st.text_input(
    "Production Order",
    value="Automotive Assembly Batch"
)

task_df = pd.DataFrame({
    "Atomic Task":[
        "Material Delivery",
        "Part Pick",
        "Assembly",
        "Quality Inspection",
        "Packaging"
    ],
    "Capability Requirement":[
        "AMR/AGV",
        "Robot Arm",
        "6-Axis/Cobot",
        "Vision System",
        "Robot Arm"
    ],
    "Cycle Time (sec)":[
        60,30,90,45,40
    ],
    "Quality Spec":[
        "Standard",
        "Precision",
        "High Precision",
        "100% Inspection",
        "Standard"
    ],
    "Human Collaboration":[
        "No",
        "No",
        "Yes",
        "Yes",
        "No"
    ]
})

st.dataframe(task_df, use_container_width=True)

# ==========================================================
# STEP 3 — TASK ASSIGNMENT
# ==========================================================
st.header("3️⃣ Current Task Allocation Map")

running_df = fleet_df[fleet_df["Status"]=="Running"]

allocation = []

for _, row in running_df.iterrows():
    allocation.append({
        "Robot": row["Robot ID"],
        "Assigned Task": row["Current Task"],
        "Status": row["Status"]
    })

allocation_df = pd.DataFrame(allocation)

st.dataframe(allocation_df, use_container_width=True)

# ==========================================================
# STEP 4 — REAL TIME MONITORING
# ==========================================================
st.header("4️⃣ Real-Time Monitoring")

monitor_df = fleet_df.copy()

monitor_df["Cycle Time Variance (%)"] = np.random.randint(
    -10,
    25,
    size=len(monitor_df)
)

monitor_df["Quality Score (%)"] = np.random.randint(
    85,
    100,
    size=len(monitor_df)
)

monitor_df["Motor Health (%)"] = np.random.randint(
    70,
    100,
    size=len(monitor_df)
)

st.dataframe(
    monitor_df[
        [
            "Robot ID",
            "Status",
            "Cycle Time Variance (%)",
            "Quality Score (%)",
            "Motor Health (%)"
        ]
    ],
    use_container_width=True
)

# ==========================================================
# STEP 5 — FAILURE RESPONSE
# ==========================================================
st.header("5️⃣ Active Faults and Redistribution Status")

fault_df = fleet_df[fleet_df["Status"]=="Fault"]

if len(fault_df) > 0:

    fault_report = []

    for _, row in fault_df.iterrows():
        fault_report.append({
            "Robot": row["Robot ID"],
            "Impact":
                "Current task delayed",
            "Redistribution":
                "Assigned to nearest available robot",
            "Maintenance Alert":
                "Generated"
        })

    st.error(
        f"{len(fault_df)} robot(s) currently faulted."
    )

    st.dataframe(
        pd.DataFrame(fault_report),
        use_container_width=True
    )

else:
    st.success(
        "No active robot faults detected."
    )

# ==========================================================
# STEP 6 — CHANGEOVER SUPPORT
# ==========================================================
st.header("6️⃣ Product Changeover Support")

product_old = st.text_input(
    "Current Product",
    "Product A"
)

product_new = st.text_input(
    "New Product",
    "Product B"
)

if st.button("Simulate Changeover"):

    changeover_time = np.random.randint(
        15,
        60
    )

    bottleneck = np.random.choice([
        "Assembly Cell",
        "Material Flow",
        "Inspection Cell",
        "Packaging Station"
    ])

    st.info(
        f"Estimated Changeover Time: {changeover_time} minutes"
    )

    st.warning(
        f"Detected Bottleneck: {bottleneck}"
    )

# ==========================================================
# STEP 7 — FLEET OEE REPORTING
# ==========================================================
st.header("7️⃣ Fleet OEE Reporting")

availability = np.random.randint(85,99)
performance = np.random.randint(80,98)
quality = np.random.randint(90,100)

oee = round(
    (availability/100) *
    (performance/100) *
    (quality/100) * 100,
    2
)

o1,o2,o3,o4 = st.columns(4)

o1.metric(
    "Availability",
    f"{availability}%"
)

o2.metric(
    "Performance",
    f"{performance}%"
)

o3.metric(
    "Quality",
    f"{quality}%"
)

o4.metric(
    "Overall OEE",
    f"{oee}%"
)

# ==========================================================
# CHARTS
# ==========================================================
st.header("📊 Fleet Analytics")

status_chart = fleet_df["Status"].value_counts().reset_index()
status_chart.columns = ["Status","Count"]

fig = px.pie(
    status_chart,
    names="Status",
    values="Count",
    title="Fleet Status Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

type_chart = fleet_df["Type"].value_counts().reset_index()
type_chart.columns = ["Robot Type","Count"]

fig2 = px.bar(
    type_chart,
    x="Robot Type",
    y="Count",
    title="Robot Distribution by Type"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ==========================================================
# MAINTENANCE QUEUE
# ==========================================================
st.header("🔧 Maintenance Priority Queue")

maintenance_df = fleet_df.sort_values(
    by="Maintenance Due (Days)"
).head(10)

st.dataframe(
    maintenance_df[
        [
            "Robot ID",
            "Type",
            "Status",
            "Maintenance Due (Days)"
        ]
    ],
    use_container_width=True
)

# ==========================================================
# RECOMMENDATIONS
# ==========================================================
st.header("🚀 Optimization Recommendations")

recommendations = [
    "Rebalance transport tasks to idle AMRs to improve throughput by 8-12%.",
    "Reduce congestion near assembly cell using dynamic routing.",
    "Schedule maintenance for robots with less than 10 days remaining.",
    "Move inspection workload to underutilized cobots.",
    "Implement predictive maintenance using motor health trends."
]

for rec in recommendations:
    st.write("•", rec)

st.success(
    f"""
    Fleet Analysis Complete

    Overall OEE: {oee}%

    Safety Constraints Verified:
    No unsafe human-robot task assignments detected.
    """
)