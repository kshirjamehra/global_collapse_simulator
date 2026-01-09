import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy.integrate import odeint

# --- CONFIGURATION ---
st.set_page_config(page_title="Global Collapse Simulator", page_icon="📉", layout="wide")

st.markdown("""
<style>
    .metric-card {
        background-color: #0E1117;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #262730;
    }
</style>
""", unsafe_allow_html=True)

# --- MATHEMATICAL MODEL (SYSTEM DYNAMICS) ---
def system_dynamics(state, t, params):
    """
    Differential Equations modeling the interaction between:
    C: Climate Stress (Temperature/Resource Scarcity)
    M: Misinformation (AI-driven instability)
    G: Governance Capacity (Ability to maintain order)
    """
    C, M, G = state
    
    # Unpack parameters
    emission_rate = params['emission_rate']
    ai_proliferation = params['ai_proliferation']
    resilience = params['resilience']
    
    # 1. dC/dt: Climate worsens over time, slightly mitigated by high Governance
    dC = emission_rate - (0.05 * G)
    
    # 2. dM/dt: Misinformation grows exponentially if unchecked by Governance
    # But high Climate stress makes people more susceptible to Misinfo
    dM = (ai_proliferation * M) + (0.1 * C) - (0.2 * G)
    
    # 3. dG/dt: Governance collapses under high Climate Stress and High Misinfo
    # It recovers naturally if stress is low (logistic recovery)
    dG = (0.1 * G * (1 - G/100)) - (0.05 * C * M) - (0.02 * M)
    
    return [dC, dM, dG]

# --- UI & VISUALIZATION ---
def main():
    st.sidebar.title("🎛️ World Parameters")
    
    with st.sidebar.form("sim_controls"):
        st.subheader("Initial Conditions")
        c_init = st.sidebar.slider("Initial Climate Stress", 0, 50, 10)
        m_init = st.sidebar.slider("Initial AI Misinformation", 0, 50, 5)
        g_init = st.sidebar.slider("Initial Governance Strength", 50, 100, 80)
        
        st.markdown("---")
        st.subheader("System Drivers")
        emission_rate = st.sidebar.slider("Global Emissions Rate", 0.1, 2.0, 0.5)
        ai_growth = st.sidebar.slider("AI Deregulation (Misinfo Growth)", 0.01, 0.5, 0.1)
        
        run = st.sidebar.button("Simulate 50 Years")

    st.title("🌪️ Climate–Conflict–AI Collapse Simulator")
    st.markdown("### Phase Space Analysis of Systemic Risk")
    st.markdown("Modeling the nonlinear tipping points where Climate Stress + AI Misuse > Governance Capacity.")

    if run or True: # Run by default so it's not empty
        # 1. Solve the Equations
        t = np.linspace(0, 50, 500) # 50 years time steps
        state0 = [c_init, m_init, g_init]
        params = {
            'emission_rate': emission_rate,
            'ai_proliferation': ai_growth,
            'resilience': 0.1
        }
        
        solution = odeint(system_dynamics, state0, t, args=(params,))
        df = pd.DataFrame(solution, columns=['Climate Stress', 'Misinformation', 'Governance'])
        df['Time'] = t
        df['Collapse_Risk'] = (df['Climate Stress'] * df['Misinformation']) / (df['Governance'] + 1)
        
        # 2. Metrics
        final_gov = df['Governance'].iloc[-1]
        # FIX: Ensure risk never goes below zero (prevent negative marker size error)
        final_risk = max(0, df['Collapse_Risk'].iloc[-1])
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Final Governance Status", f"{final_gov:.1f}", delta=f"{final_gov - g_init:.1f}")
        c2.metric("Peak Misinformation", f"{df['Misinformation'].max():.1f}")
        
        status = "STABLE"
        color = "green"
        if final_gov < 30 or final_risk > 50:
            status = "SYSTEM COLLAPSE"
            color = "red"
        elif final_gov < 60:
            status = "UNSTABLE"
            color = "orange"
            
        c3.markdown(f"**Outcome:** <span style='color:{color}; font-size:24px; font-weight:bold'>{status}</span>", unsafe_allow_html=True)

        st.markdown("---")
        
        # 3. Phase Space Plot (The "Strange Attractor")
        col_phase, col_stack = st.columns([2, 1])
        
        with col_phase:
            st.subheader("Interactive Phase Space Trajectory")
            st.caption("This 3D line represents the path of civilization. If it spirals downward (Low Governance, High Stress), collapse is inevitable.")
            
            fig_3d = px.line_3d(
                df, x='Climate Stress', y='Misinformation', z='Governance',
                color='Time',
                title='Trajectory of State Stability'
            )
            # Add start and end markers
            fig_3d.add_scatter3d(
                x=[df['Climate Stress'].iloc[0]], y=[df['Misinformation'].iloc[0]], z=[df['Governance'].iloc[0]],
                mode='markers', marker=dict(size=5, color='green'), name='Start (2026)'
            )
            fig_3d.add_scatter3d(
                x=[df['Climate Stress'].iloc[-1]], y=[df['Misinformation'].iloc[-1]], z=[df['Governance'].iloc[-1]],
                mode='markers', marker=dict(size=8, color='red'), name='End (2076)'
            )
            
            fig_3d.update_layout(scene=dict(zaxis=dict(range=[0, 100])), margin=dict(l=0,r=0,t=30,b=0), height=500)
            st.plotly_chart(fig_3d, use_container_width=True)

        with col_stack:
            st.subheader("Risk Stack Curve")
            st.caption("Cumulative stress factors over time.")
            
            fig_area = go.Figure()
            fig_area.add_trace(go.Scatter(x=df['Time'], y=df['Climate Stress'], mode='lines', stackgroup='one', name='Climate Stress'))
            fig_area.add_trace(go.Scatter(x=df['Time'], y=df['Misinformation'], mode='lines', stackgroup='one', name='AI Misuse'))
            fig_area.add_trace(go.Scatter(x=df['Time'], y=df['Governance'], mode='lines', name='Governance Capacity', line=dict(color='white', width=4, dash='dot')))
            
            fig_area.update_layout(title="Stress vs. Capacity", hovermode="x unified", height=500)
            st.plotly_chart(fig_area, use_container_width=True)

        # 4. Refugee Flow Map (Mock Simulation)
        st.markdown("---")
        st.subheader("🌍 Projected Refugee Flow Vector Map")
        st.caption("Based on 'System Collapse' outcome, predicting displacement from high-stress zones.")
        
        # Mock data representing flow from equator/conflict zones
        flows = pd.DataFrame({
            'start_lat': [15, 12, 33, -4],
            'start_lon': [19, 42, 44, 20],
            'end_lat': [45, 40, 50, -25],
            'end_lon': [10, 30, 10, 25],
            # Magnitude also clamped to be at least 1 to be visible but safe
            'magnitude': [max(1, final_risk * 1000), max(1, final_risk * 800), max(1, final_risk * 1200), max(1, final_risk * 500)],
            'Region': ['Sahel -> Europe', 'Horn of Africa -> MidEast', 'MidEast -> Europe', 'Congo -> South']
        })
        
        fig_map = go.Figure()
        
        # Add Lines (Neon Red Arcs)
        for i in range(len(flows)):
            # Safety check for size
            marker_size = max(2.0, float(flows['magnitude'][i])/500.0)
            
            fig_map.add_trace(go.Scattergeo(
                lon = [flows['start_lon'][i], flows['end_lon'][i]],
                lat = [flows['start_lat'][i], flows['end_lat'][i]],
                mode = 'lines+markers',
                line = dict(width=2, color='#FF4B4B'), # Neon Red
                marker = dict(
                    size=marker_size, 
                    color='#FF4B4B',
                    opacity=0.8,
                    line=dict(width=1, color='white') # White glow rim
                ),
                name = flows['Region'][i]
            ))
            
        fig_map.update_layout(
            title_text = "Displacement Vectors (High Contrast)",
            showlegend = True,
            font=dict(color="white"),
            paper_bgcolor="#0E1117", # Matches Streamlit dark background
            geo = dict(
                projection_type = 'orthographic',
                showland = True,
                showocean = True,
                landcolor = '#2c2c2c', # Dark Charcoal Land
                oceancolor = '#111111', # Deep Black Ocean
                countrycolor = '#444444', # Subtle borders
                coastlinecolor = '#444444',
                bgcolor = '#0E1117',
            ),
            height=600,
            margin=dict(l=0, r=0, t=50, b=0)
        )
        st.plotly_chart(fig_map, use_container_width=True)

if __name__ == "__main__":
    main()