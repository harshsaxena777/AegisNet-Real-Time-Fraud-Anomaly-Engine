import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest
import plotly.express as px
import numpy as np

st.title("🛡️ AegisNet: Real-Time Fraud Shield")

# 1. Simulate Live Stream
if 'data' not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=['Amount', 'Distance_from_Home', 'Time_Delta'])

# Generate synthetic transaction
new_tx = pd.DataFrame({
    'Amount': [np.random.exponential(50)], 
    'Distance_from_Home': [np.random.normal(5, 2)],
    'Time_Delta': [np.random.randint(1, 60)]
})

# 2. Anomaly Detection
model = IsolationForest(contamination=0.05)
# (In production, load a pre-trained model)
st.session_state.data = pd.concat([st.session_state.data, new_tx]).tail(50)

if len(st.session_state.data) > 10:
    preds = model.fit_predict(st.session_state.data)
    st.session_state.data['Is_Anomaly'] = preds
    
    # 3. High-End Visualization
    fig = px.scatter_3d(st.session_state.data, x='Amount', y='Distance_from_Home', z='Time_Delta',
                        color='Is_Anomaly', color_continuous_scale=['red', 'blue'])
    st.plotly_chart(fig, use_container_width=True)

    latest = st.session_state.data.iloc[-1]
    if latest['Is_Anomaly'] == -1:
        st.error(f"🚨 CRITICAL ALERT: High Anomaly Score detected in Transaction! Amount: ${latest['Amount']:.2f}")
    else:
        st.success("✅ Transaction Secure")