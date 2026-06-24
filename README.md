# ⭐ North Star Support Bot

A customer support chatbot for **North Star Outdoor** — a fictional e-commerce business selling outdoor apparel and camping gear. Built with Python, Streamlit, and the OpenAI API.

---

## 📋 Project Overview

This chatbot was built as part of the **Upwork Talent Accelerator: AI Chatbot Developer** simulated project.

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
- An OpenAI API key ([get one here](https://platform.openai.com/api-keys))

### Step 1 — Clone or Download
```bash
git clone https://github.com/your-username/northstar-chatbot.git
cd northstar-chatbot
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Add Your OpenAI API Key

Create a file at `.streamlit/secrets.toml`:
```toml
OPENAI_API_KEY = "sk-your-openai-api-key-here"
```

Or set it as an environment variable:
```bash
export OPENAI_API_KEY="sk-your-openai-api-key-here"
```

### Step 4 — Run the App
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🧪 Testing All Scenarios

Use these test cases to verify all required flows:

### Scenario 1 — Order Tracking
```
User: "Where is my order?"
Bot: (asks for order number)
User: "Order #111"
Bot: "Your order #111 has shipped and is arriving tomorrow! ✈️"

User: "#222"
Bot: "Order #222 is processing and ships within 24 hours."

User: "#333"
Bot: "Order #333 has been delivered! Did everything arrive in good condition?"

User: "#999" (invalid)
Bot: "I wasn't able to find that order number..."
```

### Scenario 2 — Returns & Exchanges
```
User: "I want to return something"
Bot: Explains 30-day policy, unused condition, original packaging
Bot: Provides returns link → www.northstaroutdoor.com/returns
```

### Scenario 3 — Product Recommendations
```
User: "I need help picking a product"
Bot: "What activity are you shopping for?"
User: "I'm going camping next month"
Bot: "What kind of climate will you be in?"
User: "Cold mountains"
Bot: Recommends Cold Weather category → insulated jackets, thermal layers, etc.
```

### Scenario 4 — Human Handoff
```
User: "I want to talk to a real person"
Bot: "Connecting you to a Live Agent now! 🧡 Please hold..."
(Next message) Bot: "You're now connected with a Live Agent..."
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
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── .streamlit/
    └── secrets.toml.example  # API key template (rename to secrets.toml)
```

### How It Works
1. **Streamlit** provides the chat UI and session state management
2. **OpenAI API** (`gpt-4o-mini`) powers the natural language understanding and response generation
3. A detailed **system prompt** encodes all business logic: order data, policies, conversation flows, and fallback handling
4. **Full conversation history** is maintained in session state so the bot has context across the entire chat

---

## 💡 Design Decisions

- **Model choice:** `gpt-4o-mini` — fast, cost-effective, and highly capable for customer support flows
- **System prompt architecture:** All business rules, order data, and flow logic are encoded in the system prompt, keeping the code clean and the AI's behavior controllable
- **Sidebar quick-action buttons** allow evaluators to test all use cases quickly without typing
- **Reset button** allows starting fresh conversations to test individual flows in isolation
- **Session state** maintains the full conversation context for accurate, coherent multi-turn dialogue

---

## 📹 Video Demo

The 2–3 minute demo video demonstrates:
1. Order tracking (all 4 order numbers including invalid)
2. Returns & exchanges explanation
3. Product recommendation flow (2 clarifying questions)
4. Human handoff trigger
5. Fallback handling for unrecognized input

---

## 👨‍💻 Built By

**Shubham Kumar** — AI Automation Developer  
React.js · Python · n8n · OpenAI API · Streamlit  
[GitHub](https://github.com/ShubhamKumarGautam98) · [LinkedIn](https://linkedin.com/in/shubham-kumar-395b89386)
