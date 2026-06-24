# ⭐ North Star Support Bot

A customer support chatbot for **North Star Outdoor** — a fictional e-commerce business selling outdoor apparel and camping gear. Built with Python and Streamlit. No API key required.

---

## 📋 Project Overview

Built as part of the **Upwork Talent Accelerator: AI Chatbot Developer** simulated project.

### Supported Use Cases
| # | Use Case | Description |
|---|---|---|
| 1 | 📦 Order Tracking | Looks up order status using mock order data |
| 2 | 🔄 Returns & Exchanges | Explains 30-day return policy and provides returns link |
| 3 | 🏕️ Product Recommendations | Asks 1–2 clarifying questions and recommends a product category |
| 4 | 👤 Human Handoff | Transfers the conversation to a simulated live agent |
| ✅ | Fallback Handling | Clear "I didn't understand" response with menu options |

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.9 or higher
- No API key needed — runs fully offline

### Step 1 — Clone or Download
```bash
git clone https://github.com/ShubhamKumarGautam98/northstar-chatbot-.git
cd northstar-chatbot-
```

### Step 2 — Install Dependencies
```bash
pip install streamlit
```

### Step 3 — Run the App
```bash
streamlit run app.py
```

Opens in your browser at `http://localhost:8501`

---

## 🧪 Testing All Scenarios

### Scenario 1 — Order Tracking
```
User: "Where is my order?"
Bot: (asks for order number)
User: "#111" → Shipped, arriving tomorrow
User: "#222" → Processing, ships in 24 hours
User: "#333" → Delivered (asks follow-up)
User: "#999" → Invalid order number
```

### Scenario 2 — Returns & Exchanges
```
User: "I want to return something"
Bot: Explains 30-day policy + provides returns link
```

### Scenario 3 — Product Recommendations
```
User: "I need help picking a product"
Bot: "What activity are you shopping for?"
User: "Hiking"
Bot: "Warm/dry or cold/wet conditions?"
User: "Cold and wet"
Bot: Recommends waterproof hiking gear
```

### Scenario 4 — Human Handoff
```
User: "I want to talk to a real person"
Bot: "Connecting you to a Live Agent now! 🧡"
Bot: "You are now connected to a Live Agent..."
```

### Scenario 5 — Fallback
```
User: "asdfghjkl"
Bot: "Hmm, I didn't quite catch that! Here's what I can help with: [menu]"
```

---

## 🏗️ Architecture

```
northstar-chatbot/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── .streamlit/
    └── config.toml     # Theme configuration
```

### How It Works
1. **Streamlit** provides the chat UI and session state management
2. **Rule-based intent engine** handles all conversation logic using keyword detection and a state machine
3. **State machine** tracks conversation context (e.g. waiting for order number, asking clarifying questions)
4. **Dark/Light theme toggle** switches the full UI theme including header, bubbles, sidebar, and input

### Design Decisions
- **No API key required** — fully self-contained, runs offline, zero cost
- **State machine architecture** — clean separation of conversation states ensures logical, guided flows
- **Intent detection** handles natural language variations (e.g. "Where's my package?" and "Track my order" both trigger order tracking)
- **Sidebar quick-action buttons** let evaluators test all use cases without typing
- **Dark/Light theme** — header color changes per theme (green for dark, blue for light)

---

## 📹 Video Demo

2–3 minute demo covering:
1. Order tracking (all 4 order numbers including invalid)
2. Returns & exchanges with policy and link
3. Product recommendation with 2 clarifying questions
4. Human handoff to live agent state
5. Fallback handling
6. Dark/Light theme toggle

---

## 👨‍💻 Built By

**Shubham Kumar** — AI Automation Developer  
React.js · Python · n8n · OpenAI API · Streamlit  
[GitHub](https://github.com/ShubhamKumarGautam98) · [LinkedIn](https://linkedin.com/in/shubham-kumar-395b89386)