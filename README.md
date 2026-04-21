# 🌾 CaneVision AI
### Real-Time NIR-Based Sugarcane Quality & Pricing System
**"Precision from sensor to payment — in seconds."**

---

## 🚀 Overview
CaneVision AI is an industrial-grade platform designed to revolutionize the sugar industry. By leveraging **NIR (Near-Infrared) Spectroscopy** and **Machine Learning**, the system predicts **Estimated Pol% (sugar content)** in under 1 second, replacing traditional laboratory methods that take 2–3 hours.

### Key Value Propositions
- 💰 **Fair Pricing**: Immediate, data-driven payments for farmers.
- ⚡ **Real-Time Analysis**: Direct integration with conveyor sensors.
- 📉 **Waste Reduction**: Non-destructive testing with zero chemicals.
- 🔗 **Full Integration**: Works with SCADA (OPC-UA), IoT (MQTT), and ERP (SAP B1).

---

## 🧠 System Architecture
The system is built on a **Decoupled Architecture** ensuring 24/7 industrial reliability:
1. **Edge Layer**: NIR Sensors (MicroNIR 1700) capture reflectance spectra.
2. **AI Core**: FastAPI backend running **PLS Regression (ISO 12099)**.
3. **Integration Layer**: Live data broadcast via WebSockets and Industrial Protocols.
4. **Insight UI**: A sleek, dark-mode dashboard for mill operators and management.

---

## 🛠️ Tech Stack
| Layer | technology |
| --- | --- |
| **Backend** | Python & FastAPI |
| **ML Model** | Scikit-Learn (PLS Regression) |
| **Database** | SQLite via SQLAlchemy |
| **Industrial** | OPC-UA (SCADA) & MQTT (IoT) |
| **Frontend** | Vanilla JS, Chart.js, HTML5/CSS3 |
| **Deployment** | Docker & Railway/Render |

---

## 📊 Scientific Basis
- **Standard**: ICUMSA Method GS7-15
- **Accuracy**: R² = 0.89 | MAE = 1.02%
- **Peaks**: Sucrose detection at 1180nm, 1440nm, and 1590nm.

---

## 🌍 Sustainable Development Goals (SDG)
CaneVision is committed to the UN 2030 Agenda:
- ✅ **SDG 2 (Zero Hunger)**: Increases farmer income by ₹570 Cr/year via transparent pricing.
- ✅ **SDG 8 (Decent Work)**: Eliminates quality-based payment disputes.
- ✅ **SDG 9 (Innovation)**: Modernizes sugar mills with AI-driven testing.
- ✅ **SDG 12 (Responsible Production)**: Chemical-free, non-destructive sample verification.

---

## 🔧 Installation & Setup
```bash
# Build the Docker container
docker build -t canevision-ai .

# Run the system
docker run -p 8000:8000 canevision-ai
```
*The platform will be available at http://localhost:8000*

---
**Team PM-Core | PCU Ideathon 3.0**
