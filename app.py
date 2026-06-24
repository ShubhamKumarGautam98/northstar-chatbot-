import streamlit as st
import re

st.set_page_config(
    page_title="North Star Support Bot",
    page_icon="⭐",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ── Data ───────────────────────────────────────────────────────
ORDERS = {
    "111": ("✈️", "Shipped",    "Your order is on its way and arriving **tomorrow**!"),
    "222": ("⏳", "Processing", "Your order is being prepared and will **ship within 24 hours**."),
    "333": ("✅", "Delivered",  "Your order has been delivered!"),
}

MAIN_MENU = (
    "Here's what I can help you with:\n\n"
    "1. 📦 **Track an order**\n"
    "2. 🔄 **Returns & exchanges**\n"
    "3. 🏕️ **Product recommendations**\n"
    "4. 👤 **Talk to a live agent**\n\n"
    "Just type a number or tell me what you need!"
)

WELCOME = (
    "Hey there, adventurer! 🏕️ Welcome to **North Star Outdoor** support!\n\n"
    "I'm your **North Star Support Bot** — here to help you navigate any questions.\n\n"
    + MAIN_MENU
)

# ── Theme ──────────────────────────────────────────────────────
def apply_theme(dark: bool):
    if dark:
        bg       = "#0d1117"
        card     = "#161b22"
        border   = "#30363d"
        txt      = "#e6edf3"
        sub      = "#8b949e"
        accent   = "#58a6ff"
        usr_bg   = "#1f6feb"
        usr_txt  = "#ffffff"
        bot_bg   = "#1c2333"
        bot_txt  = "#e6edf3"
        bot_bdr  = "#30363d"
        hdr      = "linear-gradient(135deg,#0d2137,#0f3d2b)"  # dark green — dark mode
        inp_bg   = "#1c2333"
        inp_txt  = "#e6edf3"
        btn_bg   = "#21262d"
        btn_bdr  = "#30363d"
        btn_txt  = "#c9d1d9"
        btn_hov  = "#388bfd20"
        code_bg  = "#161b22"
        grn      = "#3fb950"
    else:
        bg       = "#f6f8fa"
        card     = "#ffffff"
        border   = "#d0d7de"
        txt      = "#24292f"
        sub      = "#57606a"
        accent   = "#0969da"
        usr_bg   = "#0969da"
        usr_txt  = "#ffffff"
        bot_bg   = "#ffffff"
        bot_txt  = "#24292f"
        bot_bdr  = "#d0d7de"
        hdr      = "linear-gradient(135deg,#0369a1,#0ea5e9)"  # sky blue — light mode
        inp_bg   = "#ffffff"
        inp_txt  = "#24292f"
        btn_bg   = "#f6f8fa"
        btn_bdr  = "#d0d7de"
        btn_txt  = "#24292f"
        btn_hov  = "#0969da15"
        code_bg  = "#f6f8fa"
        grn      = "#1a7f37"

    st.markdown(f"""
<style>
/* ── Reset & base ── */
.stApp, .stApp > div {{
    background-color: {bg} !important;
}}

/* Hide Streamlit default header/footer */
header[data-testid="stHeader"] {{ display: none !important; }}
footer {{ display: none !important; }}
#MainMenu {{ display: none !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] > div {{
    background-color: {card} !important;
    border-right: 1px solid {border};
    padding-top: 16px;
}}
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div {{
    color: {txt} !important;
}}

/* ── Sidebar buttons ── */
section[data-testid="stSidebar"] button {{
    background: {btn_bg} !important;
    color: {btn_txt} !important;
    border: 1px solid {btn_bdr} !important;
    border-radius: 8px !important;
    text-align: left !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    transition: all 0.15s !important;
    margin-bottom: 2px !important;
}}
section[data-testid="stSidebar"] button:hover {{
    background: {btn_hov} !important;
    border-color: {accent} !important;
    color: {accent} !important;
}}

/* ── Code block in sidebar ── */
.stCode, code {{
    background: {code_bg} !important;
    color: {txt} !important;
    border: 1px solid {border} !important;
    border-radius: 8px !important;
}}

/* ── Theme toggle button (top right) ── */
.stMainBlockContainer button {{
    background: {card} !important;
    color: {txt} !important;
    border: 1px solid {border} !important;
    border-radius: 10px !important;
    font-size: 18px !important;
    font-weight: 600 !important;
}}

/* ── Header card ── */
.ns-header {{
    background: {hdr};
    padding: 24px 28px 20px 28px;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.2);
}}
.ns-header h2 {{
    color: #ffffff;
    margin: 0 0 6px 0;
    font-size: 22px;
    font-weight: 700;
    font-family: sans-serif;
}}
.ns-header p {{
    color: #a8d5b5;
    margin: 0 0 10px 0;
    font-size: 13px;
    font-family: sans-serif;
}}
.ns-online {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255,255,255,0.12);
    color: #ffffff;
    font-size: 12px;
    font-weight: 600;
    padding: 4px 12px;
    border-radius: 20px;
    font-family: sans-serif;
}}
.ns-dot {{
    width: 8px; height: 8px;
    background: {grn};
    border-radius: 50%;
    display: inline-block;
    animation: blink 2s infinite;
}}
@keyframes blink {{
    0%,100% {{ opacity:1; }} 50% {{ opacity:0.3; }}
}}

/* ── Chat messages — force text visible ── */
[data-testid="stChatMessage"] {{
    background: transparent !important;
    border: none !important;
    padding: 6px 0 !important;
}}

/* Bot message */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) .stMarkdown p,
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) .stMarkdown li,
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) .stMarkdown {{
    color: {bot_txt} !important;
    background: transparent !important;
}}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) > div > div {{
    background: {bot_bg} !important;
    border: 1px solid {bot_bdr} !important;
    border-radius: 4px 16px 16px 16px !important;
    padding: 12px 16px !important;
    max-width: 88% !important;
}}

/* User message */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) .stMarkdown p,
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) .stMarkdown {{
    color: {usr_txt} !important;
    background: transparent !important;
}}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) > div > div {{
    background: {usr_bg} !important;
    border-radius: 16px 4px 16px 16px !important;
    padding: 12px 16px !important;
    max-width: 80% !important;
}}

/* ── Chat input — all layers ── */
html body [data-testid="stBottom"],
html body [data-testid="stBottom"] > div,
html body [data-testid="stBottom"] > div > div,
html body [data-testid="stBottom"] > div > div > div,
html body [data-testid="stBottom"] > div > div > div > div,
html body [data-testid="stChatInput"],
html body [data-testid="stChatInput"] > div,
html body [data-testid="stChatInput"] > div > div,
html body div[class*="bottom"],
html body div[class*="Bottom"] {{
    background-color: {bg} !important;
    background: {bg} !important;
}}
html body [data-testid="stBottom"] {{
    border-top: 1px solid {border} !important;
    padding: 10px 0 14px 0 !important;
}}

[data-testid="stChatInput"] textarea {{
    background: {inp_bg} !important;
    color: {inp_txt} !important;
    border: 1.5px solid {border} !important;
    border-radius: 24px !important;
    font-size: 14px !important;
    padding: 10px 16px !important;
}}
[data-testid="stChatInput"] textarea:focus {{
    border-color: {accent} !important;
    box-shadow: 0 0 0 3px {accent}22 !important;
    outline: none !important;
}}
[data-testid="stChatInput"] textarea::placeholder {{
    color: {sub} !important;
}}
[data-testid="stChatInput"] button {{
    background: {accent} !important;
    border-radius: 50% !important;
    border: none !important;
    color: #ffffff !important;
}}

/* ── General text ── */
.stMarkdown p, .stMarkdown li {{ color: {txt} !important; }}
h1,h2,h3,h4 {{ color: {txt} !important; }}
.stCaption {{ color: {sub} !important; font-size: 11px !important; }}

/* ── Section labels ── */
.sec-label {{
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: {sub};
    margin: 14px 0 6px 0;
}}

/* ── Sidebar brand ── */
.sb-brand {{
    text-align: center;
    padding: 4px 0 8px 0;
}}
.sb-brand .sb-icon {{ font-size: 30px; display: block; margin-bottom: 4px; }}
.sb-brand .sb-name {{ font-size: 14px; font-weight: 700; color: {txt}; }}
.sb-brand .sb-sub  {{ font-size: 11px; color: {sub}; }}

hr {{ border-color: {border} !important; margin: 10px 0 !important; }}
</style>
""", unsafe_allow_html=True)

# ── Intent detection ───────────────────────────────────────────
def detect_intent(text):
    t = text.lower().strip()
    if t == "1": return "order"
    if t == "2": return "returns"
    if t == "3": return "product"
    if t == "4": return "handoff"
    if any(w in t for w in ["track","order","package","shipment","where is","shipped","delivery","deliver","parcel"]): return "order"
    if any(w in t for w in ["return","exchange","refund","send back","replace","wrong item"]): return "returns"
    if any(w in t for w in ["recommend","suggest","product","buy","purchase","looking for","need a","help me choose","what should","shopping","gear"]): return "product"
    if any(w in t for w in ["human","agent","person","live","real person","talk to someone","representative"]): return "handoff"
    if t in ["yes","yeah","yep","sure","ok","okay","yup","y"]: return "yes"
    if t in ["no","nope","nah","n"]: return "no"
    if any(w in t for w in ["bye","goodbye","thank","thanks","that's all","done","nothing else","all good"]): return "bye"
    return "unknown"

def extract_order(text):
    m = re.search(r'#?(\d{3,})', text)
    return m.group(1) if m else None

def order_msg(num):
    if num in ORDERS:
        icon, status, msg = ORDERS[num]
        return f"{icon} **Order #{num} — {status}**\n\n{msg}"
    return None

# ── Bot logic ──────────────────────────────────────────────────
def get_response(user_input):
    state  = st.session_state.bot_state
    intent = detect_intent(user_input)

    if state == "live_agent":
        return "🧑‍💼 You're connected with a **Live Agent**. Our team will respond shortly.\n\n*Click **Reset Chat** in the sidebar to start a new conversation.*"

    if state == "await_order":
        num = extract_order(user_input)
        if num and num in ORDERS:
            resp = order_msg(num)
            if num == "333":
                st.session_state.bot_state = "await_delivered_followup"
                return resp + "\n\nDid everything arrive in good condition? Need to start a return? 😊"
            st.session_state.bot_state = "main"
            return resp + "\n\n---\n*Is there anything else I can help you with?*"
        elif num:
            st.session_state.bot_state = "main"
            return f"❌ I couldn't find **Order #{num}**. Please double-check and try again.\n\n---\n{MAIN_MENU}"
        return "I need your **order number** to look that up — e.g. **#111**."

    if state == "await_delivered_followup":
        st.session_state.bot_state = "main"
        if any(w in user_input.lower() for w in ["return","issue","problem","wrong","damage","broken","yes","yeah"]):
            return ("No worries! Here's how to start a return:\n\n"
                "🔄 **Return Policy**\n"
                "- **30-day** return window from delivery\n"
                "- Items must be **unused** in **original packaging**\n\n"
                "👉 Start here: **www.northstaroutdoor.com/returns**\n\n---\n*Anything else I can help with?*")
        return "Glad to hear it! 🎉 Let me know if you need anything.\n\n---\n" + MAIN_MENU

    if state == "product_q1":
        t = user_input.lower()
        if any(w in t for w in ["hik","trek","trail","mountain","walk"]):
            st.session_state.bot_state = "product_q2_hiking"
            return "Great choice! 🥾\n\nAre you hiking in **warm & dry** or **cold & wet** conditions?"
        if any(w in t for w in ["camp","tent","backpack","overnight","wilderness"]):
            st.session_state.bot_state = "product_q2_camping"
            return "Love it! 🏕️\n\nWill you be camping in **cold weather** or **mild/warm** conditions?"
        if any(w in t for w in ["cold","winter","snow","freez"]):
            st.session_state.bot_state = "main"
            return "🧥 **Cold Weather Picks:**\n\n- Insulated jackets\n- Thermal base layers\n- Fleece mid-layers\n- Waterproof gloves\n\n---\n*Anything else I can help with?*"
        if any(w in t for w in ["water","rain","kayak","fish","swim"]):
            st.session_state.bot_state = "main"
            return "🌊 **Water & Rain Picks:**\n\n- Quick-dry shorts\n- Water shoes\n- Dry bags\n- Rain jackets\n\n---\n*Anything else I can help with?*"
        st.session_state.bot_state = "main"
        return "🏕️ **General Outdoor Picks:**\n\n- Hydration packs\n- Multi-tools\n- First aid kits\n- Sun protection\n\n---\n*Anything else I can help with?*"

    if state == "product_q2_hiking":
        st.session_state.bot_state = "main"
        if any(w in user_input.lower() for w in ["cold","wet","rain","snow"]):
            return "🥾 **Hiking — Cold/Wet:**\n\n- Waterproof hiking boots\n- Moisture-wicking layers\n- Waterproof trail pack\n- Trekking poles\n\n---\n*Anything else I can help with?*"
        return "🥾 **Hiking — Warm/Dry:**\n\n- Lightweight trail shoes\n- Breathable layers\n- Lightweight trail pack\n- Trekking poles\n\n---\n*Anything else I can help with?*"

    if state == "product_q2_camping":
        st.session_state.bot_state = "main"
        if any(w in user_input.lower() for w in ["cold","winter","freez","snow"]):
            return "🏕️ **Camping — Cold Weather:**\n\n- 4-season tent\n- Sleeping bag rated -10°C\n- Insulated cookware\n- Headlamp\n\n---\n*Anything else I can help with?*"
        return "🏕️ **Camping — Mild/Warm:**\n\n- 2-season tent\n- Lightweight sleeping bag\n- Camp cookware\n- Headlamp & camp chair\n\n---\n*Anything else I can help with?*"

    # Main routing
    if intent == "order":
        num = extract_order(user_input)
        if num and num in ORDERS:
            resp = order_msg(num)
            if num == "333":
                st.session_state.bot_state = "await_delivered_followup"
                return resp + "\n\nDid everything arrive okay? Need a return? 😊"
            return resp + "\n\n---\n*Is there anything else I can help you with?*"
        elif num:
            return f"❌ I couldn't find **Order #{num}**. Please double-check.\n\n---\n{MAIN_MENU}"
        st.session_state.bot_state = "await_order"
        return "Sure! 📦 Please share your **order number** (e.g. **#111**)."

    if intent == "returns":
        return ("🔄 **Return & Exchange Policy:**\n\n"
            "- **30-day** return window from delivery\n"
            "- Items must be **unused** in **original packaging**\n"
            "- Exchanges follow the same policy\n\n"
            "📦 **Shipping:** Standard 3–5 days · Expedited 1–2 days\n\n"
            "👉 **www.northstaroutdoor.com/returns**\n\n"
            "---\n*Is there anything else I can help you with?*")

    if intent == "product":
        st.session_state.bot_state = "product_q1"
        return "I'd love to help you find the perfect gear! 🏕️\n\n**What activity are you shopping for?**\n*(e.g. hiking, camping, cold weather, water activities)*"

    if intent == "handoff":
        st.session_state.bot_state = "live_agent"
        return ("Connecting you to a **Live Agent** now! 🧡\n\n"
            "Please hold — someone from our team will be with you shortly. "
            "Your conversation history will be shared with them.\n\n---\n"
            "🧑‍💼 **You are now connected to a Live Agent.** Our support team will respond shortly.")

    if intent == "bye":
        return "Happy trails! ⭐ Don't hesitate to reach out anytime. Enjoy the great outdoors! 🏕️"

    if intent in ["yes","no"]:
        st.session_state.bot_state = "main"
        return "Got it! Here's how I can help:\n\n" + MAIN_MENU

    return "Hmm, I didn't quite catch that! 🤔\n\n" + MAIN_MENU

# ── Session init ───────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [{"role":"assistant","content":WELCOME}]
    st.session_state.bot_state    = "main"
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

apply_theme(st.session_state.dark_mode)

# ── Layout: header + theme toggle ─────────────────────────────
col1, col2 = st.columns([6, 1])
with col1:
    st.markdown(
        '<div class="ns-header">'
        '<h2>⭐ North Star Support Bot</h2>'
        '<p>North Star Outdoor · Outdoor Apparel & Camping Gear</p>'
        '<span class="ns-online"><span class="ns-dot"></span>Online — Ready to Help</span>'
        '</div>',
        unsafe_allow_html=True,
    )
with col2:
    st.markdown("<br><br>", unsafe_allow_html=True)
    icon = "☀️" if st.session_state.dark_mode else "🌙"
    if st.button(icon, help="Toggle theme", use_container_width=True):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

# ── Chat messages ──────────────────────────────────────────────
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"], avatar="⭐" if msg["role"]=="assistant" else "🧑"):
        st.markdown(msg["content"])

# ── Input ──────────────────────────────────────────────────────
if prompt := st.chat_input("Message North Star Support…"):
    st.session_state.chat_history.append({"role":"user","content":prompt})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)
    reply = get_response(prompt)
    st.session_state.chat_history.append({"role":"assistant","content":reply})
    with st.chat_message("assistant", avatar="⭐"):
        st.markdown(reply)

# ── Sidebar ────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sb-brand"><span class="sb-icon">🏔️</span><div class="sb-name">North Star Outdoor</div><div class="sb-sub">Customer Support Portal</div></div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown('<div class="sec-label">⚡ Quick Actions</div>', unsafe_allow_html=True)

    def quick(msg):
        st.session_state.chat_history.append({"role":"user","content":msg})
        reply = get_response(msg)
        st.session_state.chat_history.append({"role":"assistant","content":reply})
        st.rerun()

    if st.button("📦  Track My Order",       use_container_width=True): quick("I want to track my order")
    if st.button("🔄  Returns & Exchanges",  use_container_width=True): quick("I want to return an item")
    if st.button("🏕️  Product Help",          use_container_width=True): quick("I need help choosing a product")
    if st.button("👤  Talk to Live Agent",   use_container_width=True): quick("I want to talk to a live agent")

    st.markdown("---")
    st.markdown('<div class="sec-label">🎨 Theme</div>', unsafe_allow_html=True)
    lbl = "☀️  Switch to Light Mode" if st.session_state.dark_mode else "🌙  Switch to Dark Mode"
    if st.button(lbl, use_container_width=True):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

    st.markdown("---")
    if st.button("🔄  Reset Chat", use_container_width=True):
        st.session_state.chat_history = [{"role":"assistant","content":WELCOME}]
        st.session_state.bot_state    = "main"
        st.rerun()

    st.markdown("---")
    st.markdown('<div class="sec-label">🧪 Demo Test Orders</div>', unsafe_allow_html=True)
    st.code("#111 → Shipped ✈️\n#222 → Processing ⏳\n#333 → Delivered ✅\n#999 → Invalid ❌")
    st.caption("Testing panel — remove in production")

    st.markdown("---")
    st.markdown('<div class="sec-label">✅ Covered Use Cases</div>', unsafe_allow_html=True)
    st.markdown("✅ Order tracking\n\n✅ Returns & exchanges\n\n✅ Product recommendations\n\n✅ Live agent handoff\n\n✅ Fallback handling")