# 🌪️ Climate–Conflict–AI Collapse Simulator

![Status](https://img.shields.io/badge/Status-Experimental_Model-red?style=for-the-badge)
![Focus](https://img.shields.io/badge/Focus-System_Dynamics_%26_Chaos_Theory-blue?style=for-the-badge)
![Tech](https://img.shields.io/badge/Stack-SciPy_(ODE)_%7C_Plotly_3D-4CAF50?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-gray?style=for-the-badge)

## 📉 Abstract: The "Poly-Crisis" Engine

**Can a modern state survive the convergence of Climate Stress and AI-driven Misinformation?**

This project is a **System Dynamics Simulation** that models the nonlinear interactions between three critical global variables:
1.  **Climate Stress ($C$):** Resource scarcity, temperature anomalies, and disaster frequency.
2.  **AI Misinformation ($M$):** Algorithmic radicalization, deepfakes, and trust decay.
3.  **Governance Capacity ($G$):** The state's ability to maintain order and provide services.

Using coupled **Ordinary Differential Equations (ODEs)**, the simulator generates a **Phase Space Trajectory** to visualize whether a civilization remains in a "Stable Basin" or spirals into a "Collapse Attractor."

---

## 📸 Phase Space Visualization

> *The "Collapse Spiral": A 3D trajectory showing a civilization starting with high stability (Green) and spiraling into governance failure (Red) due to unchecked AI proliferation and climate stress.*

![Phase Space Trajectory](trajectory_demo.png)

*(Ensure you have an image named `trajectory_demo.png` in your repository)*

---

## ⚡ Key Features

* **🧮 Differential Equation Modeling:** Uses `scipy.integrate.odeint` to solve the continuous change of state variables over 50 years.
* **🌌 3D Phase Space Plot:** Visualizes the "Butterfly Effect" of policy decisions. A small increase in AI deregulation can shift the entire trajectory from stability to collapse.
* **⚠️ Risk Stack Curves:** Area charts showing how stressors stack up to overwhelm governance capacity.
* **🗺️ Dark-Mode Vector Mapping:** High-contrast geospatial projection of refugee flows triggered by the simulated collapse scenarios.

---

## 🧠 The Mathematical Model

The system is defined by the following coupled equations:

$$\frac{dC}{dt} = E_{rate} - \alpha G$$
*(Climate worsens by emissions, slightly mitigated by strong Governance)*

$$\frac{dM}{dt} = (\beta M) + (\gamma C) - (\delta G)$$
*(Misinformation grows exponentially, fueled by Climate despair, checked by Governance)*

$$\frac{dG}{dt} = (\epsilon G(1 - G/K)) - (\zeta C \times M)$$
*(Governance recovers logistically but is eroded by the synergy of Climate and Misinformation)*

---

## 🛠️ Usage

### 1. Clone & Install
```bash
git clone https://github.com/yourusername/global_collapse_simulator.git
cd global_collapse_simulator
pip install -r requirements.txt
```

### 2. Run Simulation
```bash
python -m streamlit run app.py
```

## 📂 Repository Structure
```text
📁 global_collapse_simulator
│
├── 📄 app.py              # Main System Dynamics Engine
├── 📄 requirements.txt    # SciPy, Plotly, Streamlit
├── 📄 README.md           # Documentation
└── 🖼️ trajectory_demo.png # Visualization Evidence
```

> **Note:** This is a computational toy model for policy research and does not predict specific real-world events. 

Kshirja Mehra | 2026
