import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ATM · SecureBank",
    page_icon="💳",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── ATM class (unchanged logic) ───────────────────────────────────────────────
class ATM:
    def __init__(self, balance, pin):
        self.balance = balance
        self.pin = pin
        self.movement_history = []

    def check_pin(self, entered_pin):
        return entered_pin == self.pin

    def add(self, cash):
        self.balance += cash
        log = f"➕  Depósito  +${cash:,}  →  Saldo: ${self.balance:,}"
        self.movement_history.append(log)
        return log

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            log = f"➖  Retiro  -${amount:,}  →  Saldo: ${self.balance:,}"
            self.movement_history.append(log)
            return log
        else:
            return None  # signals insufficient funds

    def show_history(self):
        return self.movement_history


# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&display=swap');

/* ── global reset ── */
html, body, [class*="css"] {
    font-family: 'Share Tech Mono', monospace;
    background-color: #0a0a0f;
    color: #c8ffc8;
}

/* scanline overlay */
body::before {
    content: "";
    position: fixed;
    inset: 0;
    background: repeating-linear-gradient(
        0deg,
        transparent,
        transparent 2px,
        rgba(0,255,80,0.03) 2px,
        rgba(0,255,80,0.03) 4px
    );
    pointer-events: none;
    z-index: 9999;
}

/* ── main container ── */
section.main > div {
    max-width: 480px;
    margin: 0 auto;
    padding: 2rem 1.5rem 4rem;
}

/* ── ATM bezel card ── */
.atm-bezel {
    background: linear-gradient(160deg, #12121a 0%, #0d1a0d 100%);
    border: 1px solid #1aff6a33;
    border-radius: 16px;
    padding: 2rem;
    box-shadow:
        0 0 0 1px #0aff5a18,
        0 0 40px #0aff5a14,
        inset 0 0 60px #000a;
}

/* ── header ── */
.atm-header {
    text-align: center;
    margin-bottom: 1.8rem;
}
.atm-logo {
    font-family: 'Orbitron', monospace;
    font-weight: 900;
    font-size: 1.5rem;
    letter-spacing: .25em;
    color: #0dff6e;
    text-shadow: 0 0 20px #0dff6e88;
}
.atm-sub {
    font-size: .7rem;
    letter-spacing: .3em;
    color: #3aff7a55;
    margin-top: .2rem;
}

/* ── screen panel ── */
.screen {
    background: #020f05;
    border: 1px solid #1aff6a22;
    border-radius: 8px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1.4rem;
    font-size: .85rem;
    line-height: 1.7;
    box-shadow: inset 0 0 30px #000a;
}
.screen-balance {
    font-family: 'Orbitron', monospace;
    font-size: 2rem;
    color: #0dff6e;
    text-shadow: 0 0 16px #0dff6e66;
    letter-spacing: .05em;
}
.screen-label {
    font-size: .65rem;
    letter-spacing: .3em;
    color: #3aff7a55;
    text-transform: uppercase;
    margin-bottom: .2rem;
}
.screen-msg-ok {
    color: #0dff6e;
    background: #0dff6e11;
    border-left: 3px solid #0dff6e;
    padding: .5rem .8rem;
    border-radius: 4px;
    margin-top: .8rem;
    font-size: .8rem;
}
.screen-msg-err {
    color: #ff4d4d;
    background: #ff4d4d11;
    border-left: 3px solid #ff4d4d;
    padding: .5rem .8rem;
    border-radius: 4px;
    margin-top: .8rem;
    font-size: .8rem;
}

/* ── history list ── */
.hist-item {
    border-bottom: 1px solid #1aff6a11;
    padding: .45rem 0;
    font-size: .78rem;
    color: #7affaa;
}
.hist-empty {
    color: #3aff7a44;
    font-size: .78rem;
    font-style: italic;
}

/* ── Streamlit widget overrides ── */
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input {
    background: #020f05 !important;
    color: #0dff6e !important;
    border: 1px solid #1aff6a44 !important;
    border-radius: 6px !important;
    font-family: 'Share Tech Mono', monospace !important;
    caret-color: #0dff6e;
}
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stTextInput"] input:focus {
    border-color: #0dff6e88 !important;
    box-shadow: 0 0 12px #0dff6e22 !important;
}

/* labels */
label, .stTextInput label, .stNumberInput label {
    color: #3aff7a88 !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: .72rem !important;
    letter-spacing: .15em !important;
}

/* buttons */
.stButton > button {
    width: 100%;
    background: transparent !important;
    border: 1px solid #1aff6a55 !important;
    color: #0dff6e !important;
    font-family: 'Orbitron', monospace !important;
    font-size: .7rem !important;
    letter-spacing: .2em !important;
    border-radius: 6px !important;
    padding: .65rem !important;
    transition: all .2s ease !important;
}
.stButton > button:hover {
    background: #0dff6e14 !important;
    border-color: #0dff6e !important;
    box-shadow: 0 0 16px #0dff6e22 !important;
}
.stButton > button:active {
    background: #0dff6e28 !important;
}

/* divider */
hr {
    border-color: #1aff6a18 !important;
}

/* tab bar */
div[data-baseweb="tab-list"] {
    background: #020f05 !important;
    border-radius: 8px !important;
    border: 1px solid #1aff6a22 !important;
    gap: 0 !important;
}
button[data-baseweb="tab"] {
    font-family: 'Orbitron', monospace !important;
    font-size: .65rem !important;
    letter-spacing: .15em !important;
    color: #3aff7a66 !important;
    background: transparent !important;
    flex: 1 !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: #0dff6e !important;
    background: #0dff6e14 !important;
    border-bottom: 2px solid #0dff6e !important;
}

/* hide streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
for key, default in {
    "atm": None,
    "authenticated": False,
    "setup_done": False,
    "msg": None,
    "msg_type": "ok",
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


# ═══════════════════════════════════════════════════════════════════════════════
# SCREEN 1 – Setup
# ═══════════════════════════════════════════════════════════════════════════════
if not st.session_state.setup_done:
    st.markdown("""
    <div class="atm-bezel">
        <div class="atm-header">
            <div class="atm-logo">SECUREBANK</div>
            <div class="atm-sub">AUTOMATED TELLER MACHINE</div>
        </div>
        <div class="screen" style="text-align:center;color:#3aff7a77;font-size:.75rem;letter-spacing:.15em;">
            ── FIRST TIME SETUP ──
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.container():
        balance = st.number_input("INITIAL BALANCE ($)", min_value=0, step=100, value=1000)
        pin = st.text_input("SET 4-DIGIT PIN", type="password", max_chars=4)
        pin2 = st.text_input("CONFIRM PIN", type="password", max_chars=4)

        if st.button("INITIALIZE ACCOUNT"):
            if not pin.isdigit() or len(pin) != 4:
                st.error("PIN must be exactly 4 digits.")
            elif pin != pin2:
                st.error("PINs do not match.")
            else:
                st.session_state.atm = ATM(balance, pin)
                st.session_state.setup_done = True
                st.rerun()


# ═══════════════════════════════════════════════════════════════════════════════
# SCREEN 2 – PIN entry
# ═══════════════════════════════════════════════════════════════════════════════
elif not st.session_state.authenticated:
    st.markdown("""
    <div class="atm-bezel">
        <div class="atm-header">
            <div class="atm-logo">SECUREBANK</div>
            <div class="atm-sub">INSERT CARD · ENTER PIN</div>
        </div>
        <div class="screen" style="text-align:center;">
            <div style="font-size:2.5rem;margin-bottom:.5rem;">💳</div>
            <div style="color:#3aff7a77;font-size:.72rem;letter-spacing:.2em;">PLEASE ENTER YOUR PIN</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    pin_input = st.text_input("PIN", type="password", max_chars=4, label_visibility="collapsed",
                              placeholder="● ● ● ●")

    if st.button("CONFIRM  →"):
        if st.session_state.atm.check_pin(pin_input):
            st.session_state.authenticated = True
            st.session_state.msg = None
            st.rerun()
        else:
            st.markdown('<p class="screen-msg-err">✖ INCORRECT PIN. TRY AGAIN.</p>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SCREEN 3 – Main ATM dashboard
# ═══════════════════════════════════════════════════════════════════════════════
else:
    atm: ATM = st.session_state.atm

    # ── Header ──
    st.markdown(f"""
    <div class="atm-bezel">
        <div class="atm-header">
            <div class="atm-logo">SECUREBANK</div>
            <div class="atm-sub">WELCOME, CUSTOMER</div>
        </div>
        <div class="screen">
            <div class="screen-label">available balance</div>
            <div class="screen-balance">${atm.balance:,.2f}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Feedback message ──
    if st.session_state.msg:
        css_cls = "screen-msg-ok" if st.session_state.msg_type == "ok" else "screen-msg-err"
        st.markdown(f'<div class="{css_cls}">{st.session_state.msg}</div>', unsafe_allow_html=True)

    st.write("")

    # ── Tabs ──
    tab_dep, tab_ret, tab_hist = st.tabs(["  DEPOSIT  ", "  WITHDRAW  ", "  HISTORY  "])

    # ─ Deposit ─
    with tab_dep:
        amount_dep = st.number_input("AMOUNT TO DEPOSIT ($)", min_value=1, step=50, key="dep",
                                     label_visibility="visible")
        if st.button("DEPOSIT  ➕"):
            log = atm.add(int(amount_dep))
            st.session_state.msg = log
            st.session_state.msg_type = "ok"
            st.rerun()

    # ─ Withdraw ─
    with tab_ret:
        amount_ret = st.number_input("AMOUNT TO WITHDRAW ($)", min_value=1, step=50, key="ret",
                                     label_visibility="visible")
        if st.button("WITHDRAW  ➖"):
            result = atm.withdraw(int(amount_ret))
            if result is None:
                st.session_state.msg = "✖ INSUFFICIENT FUNDS."
                st.session_state.msg_type = "err"
            else:
                st.session_state.msg = result
                st.session_state.msg_type = "ok"
            st.rerun()

    # ─ History ─
    with tab_hist:
        history = atm.show_history()
        if not history:
            st.markdown('<div class="hist-empty">No transactions yet.</div>', unsafe_allow_html=True)
        else:
            for item in reversed(history):
                st.markdown(f'<div class="hist-item">{item}</div>', unsafe_allow_html=True)

    # ── Logout ──
    st.write("")
    st.write("")
    if st.button("⏻  END SESSION"):
        st.session_state.authenticated = False
        st.session_state.msg = None
        st.rerun()
