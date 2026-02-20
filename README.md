# AegisNet-Real-Time-Fraud-Anomaly-Engine

AegisNet is a Python-based interactive app that demonstrates real-time fraud detection using anomaly detection techniques. The app simulates incoming transaction data and flags potentially fraudulent activity via a live 3D visualization dashboard.

It’s built with Streamlit for the UI and uses Isolation Forest for unsupervised anomaly detection — making it ideal for experimenting with real-time risk scoring and visualization of unusual transaction behavior

🚀 Project Overview

Modern digital systems process massive transaction streams every second, and even a small amount of fraud can cause significant financial loss. This project showcases how you can:

Simulate live transaction flows

Detect anomalies that may indicate fraud

Visualize risk in real time

Get instant alerts for abnormal activity

This is a lightweight prototype meant for experimentation, learning, and further expansion.


🛠️ Features

✔ Simulated Real-Time Data Stream
Generates new transactions each second with synthetic features like amount, distance, and time gap.

✔ Anomaly Detection Engine
Uses Isolation Forest, an unsupervised model, to separate normal behavior from outliers (possible fraud).

✔ Live 3D Visual Dashboard
Interactive scatter plot showing transactions with anomaly labels to help analysts visually spot suspicious cases.

✔ Immediate Alerts
If a transaction is flagged as an anomaly, the interface shows an alert message.


🧠 How It Works

Simulate Transactions
Each session generates synthetic transaction data points that represent a stream of activity.

Detect Anomalies
The Isolation Forest model identifies unusual patterns among recent transactions.

Visualize & Alert
A 3D plot displays the data, color-coded by anomaly score, and alerts appear when a suspicious activity is detected.

📈 Use Cases

Learning how anomaly detection can be applied to transaction monitoring

Visualizing real-time risk scoring for operational dashboards

Rapid prototyping of fraud detection features before moving to production

📜 License

This project is released under the MIT License — see the LICENSE file for details
