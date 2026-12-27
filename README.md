<div align="center">

# 📩 LLM Customer Email Responder

**Offline, privacy-first AI customer support assistant powered by Ollama (`gemma3:4b`) and Streamlit.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-gemma3%3A4b-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Inference](https://img.shields.io/badge/Inference-100%25%20Local-2EA043?style=for-the-badge)

</div>

---

## 📌 Overview

**LLM Customer Email Responder** automates first-line customer support triage using a **2-step local LLM pipeline** with zero external cloud API dependencies. Given a raw customer email, it extracts structured metadata in JSON format and drafts a polite, empathetic, business-aligned response.

```text
Customer Email
      │
      ▼
[ Step 1: Email Triage ]       →  Extracts JSON (intent, order_number, product, sentiment, urgency, summary)
      │
      ▼
[ Safe JSON Parser ]           →  Strips markdown code fences & validates JSON for UI rendering
      │
      ▼
[ Step 2: Reply Drafting ]     →  Generates an empathetic, context-aware support email reply
```

---

## 📸 Demo

| Customer Email Input | Extracted JSON & AI Drafted Reply |
| :---: | :---: |
| ![Input UI](demo_input.png) | ![AI Output](demo_output.png) |

---

## ✨ Key Features

- **Structured Intent & Entity Extraction:** Classifies customer intent (e.g., delivery status, refund request, product inquiry, complaint) and extracts `order_number`, `product`, `sentiment`, `urgency`, and `summary`.
- **Context-Aware Reply Generation:** Drafts professional, empathetic email responses aligned with customer support guidelines.
- **100% Offline & Privacy-First:** Runs completely locally via **Ollama (`gemma3:4b`)**—no customer data leaves the machine and no API costs apply.
- **Resilient JSON Handling:** Includes regex-based markdown fence stripping (` ```json `) with a fallback code display if malformed output occurs.
- **Stable CPU Fallback:** Uses `options={"num_gpu": 0}` to prevent CUDA stack-buffer crashes on low-VRAM GPUs.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.12 |
| **Web Interface** | Streamlit |
| **Local LLM Runtime** | Ollama (`gemma3:4b`) |
| **Parsing & Validation** | Python `json`, `re` |

---

## 📂 Project Structure

```text
llm-customer-email-responder/
├── support_ai_app.py   # Main Streamlit application & 2-step Ollama pipeline
├── requirements.txt    # Python dependencies (streamlit, ollama)
├── demo_input.png      # Streamlit input UI screenshot
├── demo_output.png     # Extracted JSON & drafted reply screenshot
├── .gitignore          # Excludes virtual environment and cache files
└── README.md           # Project documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites
- Install [Ollama](https://ollama.com/) on your machine.
- Pull the local LLM model:
  ```bash
  ollama pull gemma3:4b
  ```

### 2. Clone & Configure Environment
```bash
git clone https://github.com/tharusha0010/llm-customer-email-responder.git
cd llm-customer-email-responder

# Create and activate virtual environment
python -m venv venv
# Windows (PowerShell)
venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Application
```bash
streamlit run support_ai_app.py
```

---

## 🧪 Sample Output

**Input Email:**
> Hi Support,  
> I ordered a Bluetooth speaker last week (Order #12345), but it still hasn’t arrived.  
> Can you please tell me when it will be delivered? I needed it for a birthday gift.

**Extracted JSON:**
```json
{
  "intent": "delivery status",
  "order_number": "12345",
  "product": "Bluetooth speaker",
  "sentiment": "neutral",
  "urgency": "low",
  "summary": "Customer is inquiring about the delivery status of order #12345 for a Bluetooth speaker, mentioning it was needed as a birthday gift."
}
```

---

## ⚙️ Configuration & Notes

- **GPU Acceleration:** CPU inference (`options={"num_gpu": 0}`) is enabled by default in `support_ai_app.py` to avoid CUDA initialization errors. Remove this option if your GPU drivers and VRAM support `gemma3:4b` directly.
- **Model Switching:** Update the `MODEL_NAME` constant in `support_ai_app.py` to use another local Ollama model (e.g., `phi3:mini`).

---

## 👤 Author

**Tharusha Ariyarathna**  
GitHub: [@tharusha0010](https://github.com/tharusha0010)