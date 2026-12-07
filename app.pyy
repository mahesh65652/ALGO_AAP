import csv
import datetime
import hashlib
import io
import sqlite3
import urllib.parse
from docx import Document
from docx.shared import Inches
import streamlit as st

st.set_page_config(
    page_title="RAMAVAT HOME CARE & BAZAR",
    page_icon="🧾",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── GLOBAL DROPDOWN VISIBILITY + TOP APP SWITCHER CSS ──────────────
st.markdown(
    """
    <style>
    /* Ensure Dropdown Options are Always Crisp White BG + Dark Text */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[role="listbox"],
    ul[role="listbox"] li {
        background-color: #ffffff !important;
        color: #0f172a !important;
    }
    li[role="option"] {
        background-color: #ffffff !important;
        color: #0f172a !important;
        font-weight: 800 !important;
        font-size: 15px !important;
    }
    li[role="option"]:hover,
    li[role="option"][aria-selected="true"] {
        background-color: #fce7f3 !important;
        color: #831843 !important;
    }

    /* Top Dual-App Switcher Bar */
    .master-switch-bar {
        background: linear-gradient(90deg, #064e3b 0%, #1e1b4b 50%, #831843 100%);
        padding: 8px 12px;
        border-radius: 14px;
        margin-bottom: 8px;
        border: 1px solid rgba(255,255,255,0.2);
        text-align: center;
        font-size: 12.5px;
        font-weight: 900;
        color: #fde047 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── SESSION STATE FOR APP MODE ─────────────────────────────────────
if "active_app" not in st.session_state:
  st.session_state.active_app = "HOME_CARE"

st.markdown(
    '<div class="master-switch-bar">⚡ ONE-APP MASTER CONTROL • નીચેથી વિભાગ'
    " બદલો (બંને ફોર્મેટ અલગ & સુરક્ષિત)</div>",
    unsafe_allow_html=True,
)

sw1, sw2 = st.columns(2)
with sw1:
  if st.button(
      "🧾 RAMAVAT HOME CARE",
      key="sw_home_care",
      use_container_width=True,
  ):
    st.session_state.active_app = "HOME_CARE"
    st.rerun()
with sw2:
  if st.button(
      "🏛️ RAMAVAT_BAZAR",
      key="sw_bazar",
      use_container_width=True,
  ):
    st.session_state.active_app = "BAZAR"
    st.rerun()

# ── COMMON HELPERS ─────────────────────────────────────────────────
DB_FILE = "ramavat_master_all.db"


def get_conn():
  conn = sqlite3.connect(DB_FILE)
  conn.execute("PRAGMA foreign_keys = ON;")
  return conn


def hash_password(pw):
  return hashlib.sha256(str(pw or "").encode("utf-8")).hexdigest()


def normalize_url(url_str):
  u = str(url_str or "").strip()
  if not u:
    return ""
  if not u.startswith(("http://", "https://")):
    u = "https://" + u
  return u


GUJARATI_MONTHS = {
    1: "જાન્યુઆરી",
    2: "ફેબ્રુઆરી",
    3: "માર્ચ",
    4: "એપ્રિલ",
    5: "મે",
    6: "જૂન",
    7: "જુલાઈ",
    8: "ઓગસ્ટ",
    9: "સપ્ટેમ્બર",
    10: "ઓક્ટોબર",
    11: "નવેમ્બર",
    12: "ડિસેમ્બર",
}

ENGLISH_MONTHS = {
    1: "January",
    2: "February",
    3: "March",
    4: "April",
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November",
    12: "December",
}

GUJARATI_WEEKDAYS = {
    0: "સોમવાર",
    1: "મંગળવાર",
    2: "બુધવાર",
    3: "ગુરુવાર",
    4: "શુક્રવાર",
    5: "શનિવાર",
    6: "રવિવાર",
}


# ── MASTER DATABASE INIT (BOTH APPS SEPARATE TABLES) ───────────────
def init_master_db():
  with get_conn() as conn:
    c = conn.cursor()
    # --- HOME CARE TABLES ---
    c.execute("""
            CREATE TABLE IF NOT EXISTS tenants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tenant_name TEXT NOT NULL,
                phone TEXT NOT NULL DEFAULT '',
                unit_no TEXT NOT NULL,
                monthly_rent REAL NOT NULL DEFAULT 0,
                deposit_amount REAL NOT NULL DEFAULT 0,
                start_date TEXT NOT NULL DEFAULT '',
                notes TEXT NOT NULL DEFAULT ''
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS rent_ledger (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tenant_id INTEGER NOT NULL,
                ledger_year INTEGER NOT NULL,
                month_num INTEGER NOT NULL,
                rent_paid REAL NOT NULL DEFAULT 0,
                light_bill REAL NOT NULL DEFAULT 0,
                water_bill REAL NOT NULL DEFAULT 0,
                paid_date TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'બાકી',
                UNIQUE(tenant_id, ledger_year, month_num),
                FOREIGN KEY (tenant_id) REFERENCES tenants (id) ON DELETE CASCADE
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS payment_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tenant_id INTEGER NOT NULL,
                ledger_year INTEGER NOT NULL,
                month_num INTEGER NOT NULL,
                paid_date TEXT NOT NULL,
                rent_paid REAL NOT NULL DEFAULT 0,
                light_bill REAL NOT NULL DEFAULT 0,
                water_bill REAL NOT NULL DEFAULT 0,
                total_paid REAL NOT NULL DEFAULT 0,
                pending_after REAL NOT NULL DEFAULT 0,
                pay_mode TEXT NOT NULL DEFAULT 'રોકડ',
                status TEXT NOT NULL DEFAULT 'ભરેલ',
                remark TEXT NOT NULL DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (tenant_id) REFERENCES tenants (id) ON DELETE CASCADE
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS tenant_documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tenant_id INTEGER NOT NULL,
                doc_type TEXT NOT NULL,
                file_name TEXT NOT NULL,
                mime_type TEXT NOT NULL,
                file_blob BLOB NOT NULL,
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (tenant_id) REFERENCES tenants (id) ON DELETE CASCADE
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS tenant_links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tenant_id INTEGER NOT NULL,
                link_title TEXT NOT NULL,
                drive_url TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (tenant_id) REFERENCES tenants (id) ON DELETE CASCADE
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS interest_loans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                person_name TEXT NOT NULL,
                phone TEXT NOT NULL DEFAULT '',
                principal_amount REAL NOT NULL DEFAULT 0,
                monthly_rate_pct REAL NOT NULL DEFAULT 0,
                given_date TEXT NOT NULL DEFAULT '',
                security_item TEXT NOT NULL DEFAULT '',
                security_status TEXT NOT NULL DEFAULT 'સિક્યુરિટીમાં જમા',
                notes TEXT NOT NULL DEFAULT ''
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS interest_transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                loan_id INTEGER NOT NULL,
                tx_date TEXT NOT NULL,
                tx_type TEXT NOT NULL DEFAULT 'વ્યાજ જમા',
                interest_paid REAL NOT NULL DEFAULT 0,
                principal_repaid REAL NOT NULL DEFAULT 0,
                pay_mode TEXT NOT NULL DEFAULT 'રોકડ',
                remark TEXT NOT NULL DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (loan_id) REFERENCES interest_loans (id) ON DELETE CASCADE
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS interest_documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                loan_id INTEGER NOT NULL,
                doc_type TEXT NOT NULL,
                file_name TEXT NOT NULL,
                mime_type TEXT NOT NULL,
                file_blob BLOB NOT NULL,
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (loan_id) REFERENCES interest_loans (id) ON DELETE CASCADE
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS interest_links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                loan_id INTEGER NOT NULL,
                link_title TEXT NOT NULL,
                drive_url TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (loan_id) REFERENCES interest_loans (id) ON DELETE CASCADE
            )
        """)

    # --- RAMAVAT_BAZAR TABLES ---
    c.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                full_name TEXT NOT NULL,
                phone TEXT NOT NULL DEFAULT '',
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'user',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
    c.execute("""
            CREATE TABLE IF NOT EXISTS listings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                owner_id INTEGER NOT NULL,
                owner_name TEXT NOT NULL,
                phone TEXT NOT NULL DEFAULT '',
                category TEXT NOT NULL,
                title TEXT NOT NULL,
                price REAL NOT NULL DEFAULT 0,
                location TEXT NOT NULL DEFAULT '',
                deal_type TEXT NOT NULL DEFAULT 'વેચાણ (Sell)',
                status TEXT NOT NULL DEFAULT 'ઉપલબ્ધ',
                description TEXT NOT NULL DEFAULT '',
                photo_blob BLOB,
                photo_name TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT '',
                FOREIGN KEY (owner_id) REFERENCES users (id) ON DELETE CASCADE
            )
        """)
    c.execute(
        """
            INSERT OR IGNORE INTO users (username, full_name, phone, password_hash, role)
            VALUES (?, ?, ?, ?, ?)
        """,
        ("admin", "RAMAVAT ADMIN", "", hash_password("1234"), "admin"),
    )


init_master_db()
today = datetime.date.today()

# ══════════════════════════════════════════════════════════════════
# APP 1: RAMAVAT HOME CARE (EXACT DARK EMERALD BILL BOOK FORMAT)
# ══════════════════════════════════════════════════════════════════
if st.session_state.active_app == "HOME_CARE":
  st.markdown(
      """
        <style>
        html, body, .stApp {
            background-color: #0e1413 !important;
            color: #f8fafc !important;
            font-family: 'Segoe UI', Roboto, sans-serif;
            overflow-x: hidden !important;
        }
        h1, h2, h3, h4, h5, h6, p, span, label, div {
            color: #f8fafc;
        }
        .welcome-hero {
            display: flex;
            align-items: center;
            gap: 14px;
            padding: 16px 8px 10px 8px;
        }
        .welcome-badge-icon {
            width: 66px;
            height: 66px;
            border-radius: 18px;
            background: linear-gradient(135deg, #6ee7b7 0%, #10b981 100%);
            color: #06281e !important;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 34px;
            font-weight: 900;
            box-shadow: 0 6px 18px rgba(16, 185, 129, 0.25);
        }
        .welcome-title {
            font-size: 27px;
            font-weight: 900;
            color: #ffffff !important;
            line-height: 1.15;
        }
        .welcome-sub {
            font-size: 13px;
            color: #6ee7b7 !important;
            font-weight: 700;
            margin-top: 3px;
        }
        .currency-card {
            background-color: #1a1f1e;
            border: 1px solid #2b3432;
            border-radius: 16px;
            padding: 14px 16px;
            margin: 12px 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .currency-lbl {
            font-size: 13px;
            color: #9ca3af !important;
            font-weight: 700;
        }
        .currency-val {
            font-size: 18px;
            font-weight: 900;
            color: #ffffff !important;
            margin-top: 2px;
        }
        .drive-card {
            background-color: #131b19;
            border: 1px solid #263834;
            border-radius: 18px;
            padding: 16px;
            margin-top: 8px;
        }
        .drive-card-title {
            font-size: 18px;
            font-weight: 900;
            color: #ffffff !important;
            margin-bottom: 8px;
        }
        .drive-card-body {
            font-size: 14.5px;
            color: #cbd5e1 !important;
            line-height: 1.5;
        }
        .sticky-header-box {
            position: sticky;
            top: 0;
            z-index: 999;
            background-color: #0e1413;
            padding-top: 4px;
            padding-bottom: 4px;
            border-bottom: 1px solid #243632;
        }
        .billbook-top {
            background: linear-gradient(135deg, #16382e 0%, #1d2b3a 100%);
            padding: 12px 15px;
            border-radius: 12px 12px 0 0;
            border: 1px solid #2c4c43;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .bb-brand {
            font-size: 20px;
            font-weight: 900;
            color: #ffffff !important;
            letter-spacing: 0.3px;
        }
        .bb-tag {
            font-size: 12px;
            color: #6ee7b7 !important;
            font-weight: 700;
        }
        .drive-chip {
            background-color: rgba(16, 185, 129, 0.2);
            border: 1px solid #34d399;
            color: #a7f3d0 !important;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 800;
        }
        .stTabs [data-baseweb="tab-list"] {
            background-color: #151e1c;
            padding: 0 4px;
            border-radius: 0 0 12px 12px;
            border: 1px solid #253632;
            border-top: none;
            gap: 2px;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: transparent !important;
            color: #94a3b8 !important;
            font-size: 13.5px !important;
            font-weight: 800 !important;
            padding: 10px 8px !important;
            border: none !important;
            border-bottom: 3px solid transparent !important;
        }
        .stTabs [aria-selected="true"] {
            color: #34d399 !important;
            border-bottom: 3px solid #34d399 !important;
            background-color: transparent !important;
        }
        .bb-date-card {
            background: linear-gradient(135deg, #17493a 0%, #143642 100%);
            border: 1px solid #2e7862;
            border-radius: 12px;
            padding: 11px 14px;
            margin: 6px 0 10px 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
            min-height: 72px;
        }
        .day-sq {
            border: 2px solid #6ee7b7;
            background-color: rgba(255, 255, 255, 0.09);
            border-radius: 9px;
            padding: 4px 11px;
            font-size: 21px;
            font-weight: 900;
            color: #ffffff !important;
            margin-right: 10px;
            display: inline-block;
        }
        .bb-main-date {
            font-size: 17.5px;
            font-weight: 900;
            color: #ffffff !important;
        }
        .bb-sub-date {
            font-size: 13px;
            color: #a7f3d0 !important;
            font-weight: 600;
        }
        .bb-due-box {
            text-align: right;
        }
        .bb-due-lbl {
            font-size: 12.5px;
            color: #fde68a !important;
            font-weight: 800;
        }
        .bb-due-val {
            font-size: 19px;
            font-weight: 900;
            color: #ffffff !important;
        }
        .cf-strip {
            background-color: #162022;
            border: 1px solid #25363a;
            border-radius: 9px;
            display: flex;
            justify-content: space-between;
            padding: 9px 13px;
            font-size: 16.5px;
            font-weight: 900;
            color: #fde68a !important;
            margin-bottom: 8px;
        }
        .roster-box {
            background-color: #141c1b;
            border: 1px solid #243532;
            border-radius: 10px;
            padding: 10px 12px;
            margin-bottom: 10px;
        }
        .name-pill {
            display: inline-block;
            padding: 5px 11px;
            border-radius: 999px;
            font-size: 14px;
            font-weight: 900;
            margin: 3px 5px 3px 0;
            border: 1px solid rgba(255,255,255,0.22);
        }
        .bb-sec-income {
            background: linear-gradient(90deg, #163c2e 0%, #1b2826 100%);
            border-left: 5px solid #10b981;
            border-radius: 8px;
            padding: 11px 14px;
            margin-top: 8px;
            margin-bottom: 6px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .bb-sec-due {
            background: linear-gradient(90deg, #3f2b14 0%, #1f2226 100%);
            border-left: 5px solid #f59e0b;
            border-radius: 8px;
            padding: 11px 14px;
            margin-top: 8px;
            margin-bottom: 6px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .bb-sec-interest {
            background: linear-gradient(90deg, #1e3a8a 0%, #172536 100%);
            border-left: 5px solid #60a5fa;
            border-radius: 8px;
            padding: 11px 14px;
            margin-top: 8px;
            margin-bottom: 6px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .sec-title {
            font-size: 18px;
            font-weight: 900;
            color: #ffffff !important;
        }
        .sec-amt {
            font-size: 18px;
            font-weight: 900;
            color: #ffffff !important;
        }
        .muted-hint {
            color: #94a3b8 !important;
            font-size: 13.5px;
            padding: 4px 10px 10px 10px;
        }
        .voucher-card {
            background-color: #151f1d;
            border: 1px solid #263834;
            border-radius: 10px;
            padding: 11px 13px;
            margin-bottom: 8px;
            font-size: 14px;
        }
        .security-box {
            background-color: #1a242e;
            border: 1px solid #38bdf8;
            border-left: 5px solid #38bdf8;
            border-radius: 10px;
            padding: 10px 13px;
            margin-bottom: 9px;
            font-size: 14px;
        }
        .link-row-box {
            background-color: #12211e;
            border: 1px solid #2b594b;
            border-radius: 9px;
            padding: 8px 11px;
            margin: 5px 0;
            font-size: 13.5px;
        }
        .panel-box {
            border: 1px solid #253633;
            border-radius: 12px;
            padding: 14px;
            margin-top: 8px;
            background-color: #141c1a;
            min-height: 180px;
        }
        .set-row {
            padding: 11px 10px;
            border-bottom: 1px solid #22302d;
        }
        .set-title {
            font-size: 16.5px;
            font-weight: 800;
            color: #ffffff !important;
        }
        .set-sub {
            font-size: 13px;
            color: #94a3b8 !important;
            margin-top: 2px;
        }
        div[data-testid="stExpander"] summary p {
            font-size: 15px !important;
            font-weight: 800 !important;
            color: #ffffff !important;
        }
        div[data-testid="stExpander"] {
            background-color: #151e1c !important;
            border: 1px solid #263834 !important;
            border-radius: 10px !important;
            margin-bottom: 7px !important;
        }
        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
            background-color: #16201e !important;
            color: #ffffff !important;
            font-size: 15px !important;
            font-weight: 700 !important;
            border: 1px solid #2f6f5c !important;
            border-radius: 10px !important;
        }
        .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
            background: linear-gradient(135deg, #1b5e4a 0%, #174554 100%) !important;
            color: #ffffff !important;
            font-size: 14.5px !important;
            border: 1px solid #34d399 !important;
            border-radius: 12px !important;
            font-weight: 800 !important;
            min-height: 44px !important;
        }
        .wa-btn {
            background-color: #16a34a;
            color: #ffffff !important;
            padding: 12px 14px;
            border: none;
            border-radius: 10px;
            font-weight: 900;
            font-size: 15px;
            width: 100%;
            cursor: pointer;
        }
        </style>
        """,
      unsafe_allow_html=True,
  )

  NAME_COLORS = [
      ("#064e3b", "#6ee7b7"),
      ("#1e3a8a", "#93c5fd"),
      ("#78350f", "#fcd34d"),
      ("#581c87", "#e9d5ff"),
      ("#831843", "#fbcfe8"),
      ("#134e4a", "#5eead4"),
  ]

  def get_name_style(item_id):
    bg, fg = NAME_COLORS[int(item_id or 0) % len(NAME_COLORS)]
    return f"background-color:{bg}; color:{fg};"

  def seed_12_months(tenant_id, ledger_year):
    with get_conn() as conn:
      c = conn.cursor()
      for m in range(1, 13):
        c.execute(
            """
                INSERT OR IGNORE INTO rent_ledger
                (tenant_id, ledger_year, month_num, rent_paid, light_bill, water_bill, paid_date, status)
                VALUES (?, ?, ?, 0, 0, 0, '', 'બાકી')
            """,
            (int(tenant_id), int(ledger_year), int(m)),
        )

  def add_tenant_once(
      tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes
  ):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO tenants
              (tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes)
              VALUES (?, ?, ?, ?, ?, ?, ?)
          """,
          (
              str(tenant_name).strip(),
              str(phone or "").strip(),
              str(unit_no).strip(),
              float(monthly_rent or 0),
              float(deposit_amount or 0),
              str(start_date or "").strip(),
              str(notes or "").strip(),
          ),
      )
      tenant_id = c.lastrowid
    for yr in range(2024, 2036):
      seed_12_months(tenant_id, yr)

  def get_tenants():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
              SELECT id, tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes
              FROM tenants ORDER BY id ASC
          """)
      return c.fetchall()

  def get_12_month_ledger(tenant_id, ledger_year):
    seed_12_months(tenant_id, ledger_year)
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              SELECT id, month_num, rent_paid, light_bill, water_bill, paid_date, status
              FROM rent_ledger WHERE tenant_id = ? AND ledger_year = ?
              ORDER BY month_num ASC
          """,
          (int(tenant_id), int(ledger_year)),
      )
      return c.fetchall()

  def record_monthly_bill_and_rojmel(
      ledger_id,
      tenant_id,
      monthly_rent,
      ledger_year,
      month_num,
      rent_paid,
      light_bill,
      water_bill,
      paid_date,
      pay_mode,
      status,
      remark="",
  ):
    r_val = float(rent_paid or 0)
    l_val = float(light_bill or 0)
    w_val = float(water_bill or 0)
    tot_val = r_val + l_val + w_val
    pending_rem = max(0.0, float(monthly_rent or 0) - r_val)
    p_dt = str(paid_date or "").strip() or today.strftime("%d/%m/%Y")
    pm_val = str(pay_mode or "રોકડ")
    st_val = str(status or "બાકી")
    rm_val = str(remark or "").strip()

    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              UPDATE rent_ledger
              SET rent_paid = ?, light_bill = ?, water_bill = ?, paid_date = ?, status = ?
              WHERE id = ?
          """,
          (r_val, l_val, w_val, p_dt, st_val, int(ledger_id)),
      )
      if tot_val > 0 or st_val == "ભરેલ":
        c.execute(
            """
                  INSERT INTO payment_history
                  (tenant_id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark)
                  VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
              """,
            (
                int(tenant_id),
                int(ledger_year),
                int(month_num),
                p_dt,
                r_val,
                l_val,
                w_val,
                tot_val,
                pending_rem,
                pm_val,
                st_val,
                rm_val,
            ),
        )

  def get_rojmel_entries(tenant_id=None, year_filter=None):
    with get_conn() as conn:
      c = conn.cursor()
      if tenant_id and year_filter and year_filter != "બધા વર્ષો":
        c.execute(
            """
                  SELECT id, tenant_id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                  FROM payment_history WHERE tenant_id = ? AND ledger_year = ?
                  ORDER BY ledger_year ASC, month_num ASC, id ASC
              """,
            (int(tenant_id), int(year_filter)),
        )
      elif tenant_id:
        c.execute(
            """
                  SELECT id, tenant_id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                  FROM payment_history WHERE tenant_id = ?
                  ORDER BY ledger_year ASC, month_num ASC, id ASC
              """,
            (int(tenant_id),),
        )
      elif year_filter and year_filter != "બધા વર્ષો":
        c.execute(
            """
                  SELECT id, tenant_id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                  FROM payment_history WHERE ledger_year = ?
                  ORDER BY ledger_year ASC, month_num ASC, id ASC
              """,
            (int(year_filter),),
        )
      else:
        c.execute("""
                  SELECT id, tenant_id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                  FROM payment_history
                  ORDER BY ledger_year ASC, month_num ASC, id ASC
              """)
      return c.fetchall()

  def delete_tenant_permanent(tenant_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM tenant_links WHERE tenant_id = ?", (int(tenant_id),))
      c.execute(
          "DELETE FROM tenant_documents WHERE tenant_id = ?", (int(tenant_id),)
      )
      c.execute(
          "DELETE FROM payment_history WHERE tenant_id = ?", (int(tenant_id),)
      )
      c.execute("DELETE FROM rent_ledger WHERE tenant_id = ?", (int(tenant_id),))
      c.execute("DELETE FROM tenants WHERE id = ?", (int(tenant_id),))

  def add_tenant_document(tenant_id, doc_type, file_name, mime_type, file_blob):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO tenant_documents (tenant_id, doc_type, file_name, mime_type, file_blob)
              VALUES (?, ?, ?, ?, ?)
          """,
          (int(tenant_id), doc_type, file_name, mime_type, file_blob),
      )

  def get_tenant_documents(tenant_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              SELECT id, doc_type, file_name, mime_type, file_blob, uploaded_at
              FROM tenant_documents WHERE tenant_id = ? ORDER BY id DESC
          """,
          (int(tenant_id),),
      )
      return c.fetchall()

  def add_tenant_link(tenant_id, link_title, drive_url):
    clean_url = normalize_url(drive_url)
    title_txt = str(link_title or "").strip() or "Google Drive ફોલ્ડર"
    if not clean_url:
      return
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO tenant_links (tenant_id, link_title, drive_url)
              VALUES (?, ?, ?)
          """,
          (int(tenant_id), title_txt, clean_url),
      )

  def get_tenant_links(tenant_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              SELECT id, link_title, drive_url, created_at
              FROM tenant_links WHERE tenant_id = ? ORDER BY id DESC
          """,
          (int(tenant_id),),
      )
      return c.fetchall()

  def delete_tenant_link(link_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM tenant_links WHERE id = ?", (int(link_id),))

  def add_interest_loan(
      person_name,
      phone,
      principal_amount,
      monthly_rate_pct,
      given_date,
      security_item,
      security_status,
      notes,
  ):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO interest_loans
              (person_name, phone, principal_amount, monthly_rate_pct, given_date, security_item, security_status, notes)
              VALUES (?, ?, ?, ?, ?, ?, ?, ?)
          """,
          (
              str(person_name).strip(),
              str(phone or "").strip(),
              float(principal_amount or 0),
              float(monthly_rate_pct or 0),
              str(given_date or "").strip(),
              str(security_item or "").strip(),
              str(security_status or "સિક્યુરિટીમાં જમા").strip(),
              str(notes or "").strip(),
          ),
      )

  def update_interest_security(loan_id, security_item, security_status):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              UPDATE interest_loans
              SET security_item = ?, security_status = ?
              WHERE id = ?
          """,
          (
              str(security_item or "").strip(),
              str(security_status or "સિક્યુરિટીમાં જમા").strip(),
              int(loan_id),
          ),
      )

  def get_interest_loans():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
              SELECT id, person_name, phone, principal_amount, monthly_rate_pct, given_date, security_item, security_status, notes
              FROM interest_loans ORDER BY id ASC
          """)
      return c.fetchall()

  def add_interest_tx(
      loan_id, tx_date, tx_type, interest_paid, principal_repaid, pay_mode, remark
  ):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO interest_transactions
              (loan_id, tx_date, tx_type, interest_paid, principal_repaid, pay_mode, remark)
              VALUES (?, ?, ?, ?, ?, ?, ?)
          """,
          (
              int(loan_id),
              str(tx_date or "").strip(),
              str(tx_type or "વ્યાજ જમા"),
              float(interest_paid or 0),
              float(principal_repaid or 0),
              str(pay_mode or "રોકડ"),
              str(remark or "").strip(),
          ),
      )

  def get_interest_txs(loan_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              SELECT id, tx_date, tx_type, interest_paid, principal_repaid, pay_mode, remark
              FROM interest_transactions WHERE loan_id = ? ORDER BY id ASC
          """,
          (int(loan_id),),
      )
      return c.fetchall()

  def add_interest_document(loan_id, doc_type, file_name, mime_type, file_blob):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO interest_documents (loan_id, doc_type, file_name, mime_type, file_blob)
              VALUES (?, ?, ?, ?, ?)
          """,
          (int(loan_id), doc_type, file_name, mime_type, file_blob),
      )

  def get_interest_documents(loan_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              SELECT id, doc_type, file_name, mime_type, file_blob, uploaded_at
              FROM interest_documents WHERE loan_id = ? ORDER BY id DESC
          """,
          (int(loan_id),),
      )
      return c.fetchall()

  def add_interest_link(loan_id, link_title, drive_url):
    clean_url = normalize_url(drive_url)
    title_txt = str(link_title or "").strip() or "Google Drive ફોલ્ડર"
    if not clean_url:
      return
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO interest_links (loan_id, link_title, drive_url)
              VALUES (?, ?, ?)
          """,
          (int(loan_id), title_txt, clean_url),
      )

  def get_interest_links(loan_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              SELECT id, link_title, drive_url, created_at
              FROM interest_links WHERE loan_id = ? ORDER BY id DESC
          """,
          (int(loan_id),),
      )
      return c.fetchall()

  def delete_interest_link(link_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM interest_links WHERE id = ?", (int(link_id),))

  def delete_interest_loan_permanent(loan_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM interest_links WHERE loan_id = ?", (int(loan_id),))
      c.execute(
          "DELETE FROM interest_documents WHERE loan_id = ?", (int(loan_id),)
      )
      c.execute(
          "DELETE FROM interest_transactions WHERE loan_id = ?", (int(loan_id),)
      )
      c.execute("DELETE FROM interest_loans WHERE id = ?", (int(loan_id),))

  def restore_from_csv_bytes(csv_bytes):
    text = csv_bytes.decode("utf-8-sig", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    existing_tenants = {
        (t[1].strip(), t[3].strip()): t[0] for t in get_tenants()
    }
    restored_cnt = 0
    for row in reader:
      tname = (row.get("ભાડુઆત") or "").strip()
      tunit = (row.get("રૂમ") or "").strip()
      if not tname or not tunit:
        continue
      key = (tname, tunit)
      if key not in existing_tenants:
        add_tenant_once(tname, "", tunit, 0.0, 0.0, "", "CSV Backup Restored")
        existing_tenants = {
            (t[1].strip(), t[3].strip()): t[0] for t in get_tenants()
        }
      tid = existing_tenants[key]
      yr_v = int(float(row.get("વર્ષ") or today.year))
      m_txt = (row.get("મહિનો") or "").strip()
      m_v = next(
          (k for k, v in GUJARATI_MONTHS.items() if v == m_txt or str(k) == m_txt),
          1,
      )
      rp_v = float(row.get("ભાડું") or 0)
      lb_v = float(row.get("લાઈટ") or 0)
      wb_v = float(row.get("પાણી") or 0)
      p_dt = (row.get("તારીખ") or "").strip()
      mode_v = (row.get("માધ્યમ") or "રોકડ").strip()
      st_v = (row.get("સ્થિતિ") or "ભરેલ").strip()
      rm_v = (row.get("નોંધ") or "").strip()
      ledger_rows = get_12_month_ledger(tid, yr_v)
      m_rec = [r for r in ledger_rows if r[1] == m_v][0]
      record_monthly_bill_and_rojmel(
          m_rec[0], tid, rp_v, yr_v, m_v, rp_v, lb_v, wb_v, p_dt, mode_v, st_v, rm_v
      )
      restored_cnt += 1
    return restored_cnt

  def build_whatsapp_url(phone, message):
    clean_phone = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(clean_phone) == 10:
      clean_phone = "91" + clean_phone
    encoded_msg = urllib.parse.quote(message)
    if clean_phone:
      return f"https://api.whatsapp.com/send?phone={clean_phone}&text={encoded_msg}"
    return f"https://api.whatsapp.com/send?text={encoded_msg}"

  def _build_pdf_bytes(lines):
    def esc(s):
      return (
          str(s)
          .encode("latin-1", errors="replace")
          .decode("latin-1")
          .replace("\\", "\\\\")
          .replace("(", "\\(")
          .replace(")", "\\)")
      )

    stream_parts = ["BT", "/F1 10.5 Tf", "42 800 Td"]
    for idx, line in enumerate(lines):
      if idx == 0:
        stream_parts.append(f"({esc(line)}) Tj")
      else:
        stream_parts.append("0 -17 Td")
        stream_parts.append(f"({esc(line)}) Tj")
    stream_parts.append("ET")
    stream_str = "\n".join(stream_parts).encode("latin-1")
    objs = [
        b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
        (
            b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842]"
            b" /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>"
            b" endobj\n"
        ),
        (
            b"4 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"
            b" endobj\n"
        ),
        (
            f"5 0 obj << /Length {len(stream_str)} >>\nstream\n".encode("latin-1")
            + stream_str
            + b"\nendstream\nendobj\n"
        ),
    ]
    pdf_out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for obj in objs:
      offsets.append(len(pdf_out))
      pdf_out.extend(obj)
    xref_pos = len(pdf_out)
    pdf_out.extend(f"xref\n0 {len(objs)+1}\n".encode("latin-1"))
    pdf_out.extend(b"0000000000 65535 f \n")
    for off in offsets[1:]:
      pdf_out.extend(f"{off:010d} 00000 n \n".encode("latin-1"))
    pdf_out.extend(
        f"trailer << /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF".encode(
            "latin-1"
        )
    )
    return bytes(pdf_out)

  def generate_receipt_pdf(
      tenant_name,
      phone,
      unit_no,
      yr_v,
      m_v,
      p_dt,
      rp_v,
      lb_v,
      wb_v,
      tot_v,
      pend_v,
      st_v,
      dep_v,
  ):
    m_lbl = ENGLISH_MONTHS.get(m_v, str(m_v))
    lines = [
        "RAMAVAT HOME CARE - BILL BOOK RECEIPT (A4)",
        "--------------------------------------------------",
        f"Tenant Name : {tenant_name}",
        f"Unit / Room : {unit_no}    |    Phone : {phone or '-'}",
        f"Month / Year: {m_lbl} {yr_v}    |    Paid Date : {p_dt or '-'}",
        f"Status      : {st_v}",
        "--------------------------------------------------",
        f"Monthly Rent Paid : Rs. {rp_v:,.2f}",
        f"Light Bill        : Rs. {lb_v:,.2f}",
        f"Water Bill        : Rs. {wb_v:,.2f}",
        f"Total Paid        : Rs. {tot_v:,.2f}",
        f"Pending Balance   : Rs. {pend_v:,.2f}",
        f"Deposit on File   : Rs. {dep_v:,.2f}",
        "--------------------------------------------------",
        "Thank you - RAMAVAT HOME CARE",
    ]
    return _build_pdf_bytes(lines)

  def generate_12month_final_settlement_pdf(
      tenant_name,
      phone,
      unit_no,
      yr_v,
      monthly_rent,
      deposit_amount,
      ledger_12,
      deduction_amt=0.0,
      deduction_note="",
  ):
    lines = [
        "RAMAVAT HOME CARE - 12 MONTH FINAL SETTLEMENT (A4)",
        f"Tenant: {tenant_name}  |  Unit: {unit_no}  |  Year: {yr_v}",
        (
            f"Phone: {phone or '-'}  |  Monthly Rent: Rs.{monthly_rent:,.0f}  |"
            f"  Deposit: Rs.{deposit_amount:,.0f}"
        ),
        "----------------------------------------------------------------------",
        "No. Month        Rent(Rs)   Light(Rs)   Water(Rs)   Total(Rs)   Status",
        "----------------------------------------------------------------------",
    ]
    tot_rent = tot_light = tot_water = tot_all = 0.0
    for _, m_num, r_p, l_b, w_b, p_dt, st_v in ledger_12:
      tot_rent += r_p
      tot_light += l_b
      tot_water += w_b
      row_sum = r_p + l_b + w_b
      tot_all += row_sum
      m_eng = ENGLISH_MONTHS.get(m_num, str(m_num))
      st_eng = "PAID" if st_v == "ભરેલ" else "DUE"
      lines.append(
          f"{m_num:02d}. {m_eng:<11} {r_p:>8,.0f}   {l_b:>9,.0f}   {w_b:>9,.0f}"
          f"   {row_sum:>9,.0f}   {st_eng}"
      )
    net_refund = max(0.0, float(deposit_amount) - float(deduction_amt))
    lines.extend([
        "----------------------------------------------------------------------",
        (
            f"TOTAL 12 MONTHS  {tot_rent:>8,.0f}   {tot_light:>9,.0f}"
            f"   {tot_water:>9,.0f}   {tot_all:>9,.0f}"
        ),
        "----------------------------------------------------------------------",
        f"Security Deposit Held   : Rs. {deposit_amount:,.2f}",
        (
            f"Less: Deduction / Dues  : Rs. {deduction_amt:,.2f}"
            f" ({deduction_note or 'None'})"
        ),
        f"NET REFUNDABLE DEPOSIT  : Rs. {net_refund:,.2f}",
        "----------------------------------------------------------------------",
        "Tenant Signature: ______________     Owner Signature: ______________",
    ])
    return _build_pdf_bytes(lines)

  def generate_12month_final_settlement_docx(
      tenant_name,
      phone,
      unit_no,
      yr_v,
      monthly_rent,
      deposit_amount,
      ledger_12,
      deduction_amt=0.0,
      deduction_note="",
  ):
    doc = Document()
    for sec in doc.sections:
      sec.page_width = Inches(8.27)
      sec.page_height = Inches(11.69)
    doc.add_heading("RAMAVAT HOME CARE - 12 MONTH FINAL SETTLEMENT (A4)", level=1)
    doc.add_paragraph(
        f"ભાડુઆત / Tenant: {tenant_name}  |  મકાન/રૂમ / Unit: {unit_no}  |  વર્ષ"
        f" / Year: {yr_v}"
    )
    doc.add_paragraph(
        f"મોબાઈલ / Phone: {phone or '-'}  |  માસિક ભાડું: ₹{monthly_rent:,.0f}"
        f"  |  ડિપોઝીટ: ₹{deposit_amount:,.0f}"
    )
    tbl = doc.add_table(rows=1, cols=6)
    tbl.style = "Table Grid"
    headers = [
        "મહિનો (Month)",
        "ભાડું (₹)",
        "લાઈટ (₹)",
        "પાણી (₹)",
        "કુલ જમા (₹)",
        "સ્થિતિ",
    ]
    for i, h in enumerate(headers):
      tbl.rows[0].cells[i].text = h
    tot_r = tot_l = tot_w = tot_a = 0.0
    for _, m_num, r_p, l_b, w_b, p_dt, st_v in ledger_12:
      tot_r += r_p
      tot_l += l_b
      tot_w += w_b
      row_s = r_p + l_b + w_b
      tot_a += row_s
      cells = tbl.add_row().cells
      cells[0].text = f"{m_num}. {GUJARATI_MONTHS.get(m_num, '')}"
      cells[1].text = f"{r_p:,.0f}"
      cells[2].text = f"{l_b:,.0f}"
      cells[3].text = f"{w_b:,.0f}"
      cells[4].text = f"{row_s:,.0f}"
      cells[5].text = f"{st_v} ({p_dt})" if p_dt else st_v
    tot_cells = tbl.add_row().cells
    tot_cells[0].text = "કુલ સરવાળો (Total)"
    tot_cells[1].text = f"₹{tot_r:,.0f}"
    tot_cells[2].text = f"₹{tot_l:,.0f}"
    tot_cells[3].text = f"₹{tot_w:,.0f}"
    tot_cells[4].text = f"₹{tot_a:,.0f}"
    tot_cells[5].text = "-"
    net_refund = max(0.0, float(deposit_amount) - float(deduction_amt))
    doc.add_paragraph("")
    doc.add_paragraph(
        f"જમા ડિપોઝીટ (Deposit Held): ₹{deposit_amount:,.2f}\n"
        f"બાદ: કપાત / બાકી રકમ (Deduction): ₹{deduction_amt:,.2f}"
        f" ({deduction_note or 'કંઈ નહીં'})\n"
        f"ચોખ્ખી પરત આપવાની ડિપોઝીટ (Net Refundable): ₹{net_refund:,.2f}"
    )
    doc.add_paragraph(
        "ભાડુઆતની સહી: _____________________      મકાન માલિકની સહી:"
        " _____________________"
    )
    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()

  def generate_interest_a4_pdf(loan_row, tx_rows, months_elapsed):
    _, p_name, p_phone, principal, rate_pct, given_dt, sec_item, sec_status, notes = loan_row
    monthly_int = principal * (rate_pct / 100.0)
    total_expected_int = monthly_int * months_elapsed
    tot_int_paid = sum(x[3] for x in tx_rows)
    tot_prin_repaid = sum(x[4] for x in tx_rows)
    rem_principal = max(0.0, principal - tot_prin_repaid)
    rem_interest = max(0.0, total_expected_int - tot_int_paid)
    grand_due = rem_principal + rem_interest
    lines = [
        "RAMAVAT HOME CARE - INTEREST ACCOUNT TOTAL HISAB (A4)",
        "======================================================================",
        f"Party Name    : {p_name}   |   Phone : {p_phone or '-'}",
        f"Given Date    : {given_dt or '-'}   |   Interest Rate : {rate_pct:.2f}% / Month",
        f"Original Loan : Rs. {principal:,.2f}   |   Monthly Interest : Rs. {monthly_int:,.2f}",
        f"Months Counted: {months_elapsed} Months   |   Notes : {notes or '-'}",
        "----------------------------------------------------------------------",
        f"SECURITY HELD : {sec_item or 'None'}",
        f"SEC. STATUS   : {sec_status or 'Held'}",
        "----------------------------------------------------------------------",
        "Date         Type               Int.Paid(Rs)  Prin.Repaid(Rs)  Mode",
        "----------------------------------------------------------------------",
    ]
    if not tx_rows:
      lines.append("No repayments recorded yet.")
    else:
      for _, t_dt, t_tp, i_pd, p_rep, p_md, _ in tx_rows:
        lines.append(
            f"{t_dt:<12} {t_tp:<18} {i_pd:>12,.2f}  {p_rep:>15,.2f}  {p_md}"
        )
    lines.extend([
        "======================================================================",
        f"1. Total Expected Interest ({months_elapsed} Mo) : Rs. {total_expected_int:,.2f}",
        f"2. Total Interest Received           : Rs. {tot_int_paid:,.2f}",
        f"3. Pending Interest Due              : Rs. {rem_interest:,.2f}",
        f"4. Principal Repaid                  : Rs. {tot_prin_repaid:,.2f}",
        f"5. Remaining Principal Balance       : Rs. {rem_principal:,.2f}",
        "----------------------------------------------------------------------",
        f"TOTAL FINAL BALANCE DUE (A4 HISAB)   : Rs. {grand_due:,.2f}",
        "======================================================================",
        "Party Signature: _______________       Owner Signature: _______________",
    ])
    return _build_pdf_bytes(lines)

  def generate_interest_a4_docx(loan_row, tx_rows, months_elapsed):
    _, p_name, p_phone, principal, rate_pct, given_dt, sec_item, sec_status, notes = loan_row
    monthly_int = principal * (rate_pct / 100.0)
    total_expected_int = monthly_int * months_elapsed
    tot_int_paid = sum(x[3] for x in tx_rows)
    tot_prin_repaid = sum(x[4] for x in tx_rows)
    rem_principal = max(0.0, principal - tot_prin_repaid)
    rem_interest = max(0.0, total_expected_int - tot_int_paid)
    grand_due = rem_principal + rem_interest
    doc = Document()
    for sec in doc.sections:
      sec.page_width = Inches(8.27)
      sec.page_height = Inches(11.69)
    doc.add_heading("RAMAVAT HOME CARE - વ્યાજ (%) ખાતું ટોટલ હિસાબ (A4)", level=1)
    doc.add_paragraph(
        f"વ્યક્તિનું નામ: {p_name}  |  મોબાઈલ: {p_phone or '-'}  |  તારીખ: {given_dt or '-'}"
    )
    doc.add_paragraph(
        f"આપેલ મુદ્દલ રકમ: ₹{principal:,.2f}  |  વ્યાજ દર: {rate_pct:.2f}% માસિક"
        f" (₹{monthly_int:,.2f} / મહિનો)"
    )
    doc.add_paragraph(
        f"સિક્યુરિટી / ગીરો વિગત: {sec_item or 'કંઈ નહીં'}  |  સ્થિતિ: {sec_status}"
    )
    if notes:
      doc.add_paragraph(f"નોંધ: {notes}")
    tbl = doc.add_table(rows=1, cols=6)
    tbl.style = "Table Grid"
    headers = [
        "તારીખ",
        "વિગત",
        "વ્યાજ જમા (₹)",
        "મુદ્દલ પરત (₹)",
        "માધ્યમ",
        "નોંધ",
    ]
    for i, h in enumerate(headers):
      tbl.rows[0].cells[i].text = h
    for _, t_dt, t_tp, i_pd, p_rep, p_md, rm in tx_rows:
      cells = tbl.add_row().cells
      cells[0].text = t_dt
      cells[1].text = t_tp
      cells[2].text = f"₹{i_pd:,.2f}"
      cells[3].text = f"₹{p_rep:,.2f}"
      cells[4].text = p_md
      cells[5].text = rm or "-"
    doc.add_paragraph("")
    doc.add_paragraph(
        f"• કુલ મહિના ({months_elapsed} મહિના) નું વ્યાજ: ₹{total_expected_int:,.2f}\n"
        f"• કુલ મળેલ વ્યાજ જમા: ₹{tot_int_paid:,.2f}\n"
        f"• બાકી લેવાનું વ્યાજ: ₹{rem_interest:,.2f}\n"
        f"• પરત મળેલ મુદ્દલ: ₹{tot_prin_repaid:,.2f}\n"
        f"• બાકી રહેતી મુદ્દલ રકમ: ₹{rem_principal:,.2f}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"કુલ બાકી લેણું (TOTAL BALANCE DUE): ₹{grand_due:,.2f}"
    )
    doc.add_paragraph(
        "પાર્ટીની સહી: _____________________      મકાન માલિકની સહી:"
        " _____________________"
    )
    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()

  def generate_csv_backup(tenants_list, rojmel_all):
    out = io.StringIO()
    writer = csv.writer(out)
    t_lookup = {t[0]: (t[1], t[3]) for t in tenants_list}
    writer.writerow([
        "તારીખ",
        "ભાડુઆત",
        "રૂમ",
        "વર્ષ",
        "મહિનો",
        "ભાડું",
        "લાઈટ",
        "પાણી",
        "કુલ જમા",
        "બાકી",
        "માધ્યમ",
        "સ્થિતિ",
        "નોંધ",
    ])
    for (
        _,
        tid,
        yr_v,
        m_v,
        p_dt,
        rp_v,
        lb_v,
        wb_v,
        tot_v,
        pend_v,
        mode_v,
        st_v,
        rm_v,
    ) in rojmel_all:
      tname, tunit = t_lookup.get(tid, ("", ""))
      writer.writerow([
          p_dt,
          tname,
          tunit,
          yr_v,
          GUJARATI_MONTHS.get(m_v, m_v),
          rp_v,
          lb_v,
          wb_v,
          tot_v,
          pend_v,
          mode_v,
          st_v,
          rm_v,
      ])
    return out.getvalue().encode("utf-8-sig")

  if "cur_month" not in st.session_state:
    st.session_state.cur_month = today.month
  if "cur_year" not in st.session_state:
    st.session_state.cur_year = today.year
  if "show_add_box" not in st.session_state:
    st.session_state.show_add_box = False
  if "entered_app" not in st.session_state:
    st.session_state.entered_app = True
  if "show_restore_box" not in st.session_state:
    st.session_state.show_restore_box = False

  if not st.session_state.entered_app:
    st.markdown(
        """
            <div class="welcome-hero">
                <div class="welcome-badge-icon">₹</div>
                <div>
                    <div class="welcome-title">RAMAVAT<br>HOME CARE</div>
                    <div class="welcome-sub">કલરફુલ બીલ બુક • ભાડું/લાઈટ/પાણી • વ્યાજ (%) A4</div>
                </div>
            </div>
            <div class="currency-card">
                <div>
                    <div class="currency-lbl">Currency / ચલણ</div>
                    <div class="currency-val">INR - Indian Rupee (₹)</div>
                </div>
                <div style="font-size:20px;">✎</div>
            </div>
            <div class="drive-card">
                <div class="drive-card-title">Already a user? / Google Drive Backup</div>
                <div class="drive-card-body">
                    If you have already used this app before, and have backed up your
                    data to your Google Drive, click on <b>Find Backup</b> to restore
                    your data and continue working on it.
                </div>
            </div>
            """,
        unsafe_allow_html=True,
    )
    st.write("")
    if st.button("☁️ Find Backup (Google Drive CSV)", use_container_width=True):
      st.session_state.show_restore_box = not st.session_state.show_restore_box
    if st.session_state.show_restore_box:
      up_csv = st.file_uploader("બેકઅપ CSV ફાઈલ પસંદ કરો:", type=["csv"])
      if up_csv and st.button("✅ ડેટા રિસ્ટોર કરો", use_container_width=True):
        cnt = restore_from_csv_bytes(up_csv.read())
        st.session_state.entered_app = True
        st.success(f"{cnt} એન્ટ્રી રિસ્ટોર થઈ ગઈ!")
        st.rerun()
    if st.button("🚀 Start Bill Book", use_container_width=True):
      st.session_state.entered_app = True
      st.rerun()
    st.stop()

  st.markdown(
      """
        <div class="sticky-header-box">
            <div class="billbook-top">
                <div>
                    <div class="bb-brand">🧾 RAMAVAT HOME CARE</div>
                    <div class="bb-tag">કલરફુલ બીલ બુક • ભાડું/લાઈટ/પાણી • સિક્યુરિટી & વ્યાજ (%) A4</div>
                </div>
                <div style="display:flex; align-items:center; gap:10px;">
                    <span class="drive-chip">☁️ Google Drive</span>
                </div>
            </div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  if st.button("☁️ Backup / Restore Screen", key="btn_back_welcome"):
    st.session_state.entered_app = False
    st.rerun()

  tab_ledger, tab_interest, tab_charts, tab_settings = st.tabs([
      "દૈનિક / માસિક / વાર્ષિક",
      "💰 વ્યાજ (%) હિસાબ",
      "📊 ચાર્ટ્સ",
      "⚙️ સેટિંગ્સ & A4 PDF",
  ])

  all_tenants = get_tenants()

  with tab_ledger:
    mode_view = st.radio(
        "દૃશ્ય પસંદ કરો:",
        ["માસિક", "દૈનિક", "વાર્ષિક / રોજમેળ"],
        horizontal=True,
        label_visibility="collapsed",
    )

    nav1, nav2, nav3 = st.columns([1.1, 5.8, 1.1])
    with nav1:
      if st.button("◀", key="prev_m", use_container_width=True):
        if st.session_state.cur_month == 1:
          st.session_state.cur_month = 12
          st.session_state.cur_year -= 1
        else:
          st.session_state.cur_month -= 1
        st.rerun()

    with nav3:
      if st.button("▶", key="next_m", use_container_width=True):
        if st.session_state.cur_month == 12:
          st.session_state.cur_month = 1
          st.session_state.cur_year += 1
        else:
          st.session_state.cur_month += 1
        st.rerun()

    sel_m = st.session_state.cur_month
    sel_y = st.session_state.cur_year
    month_guj_name = GUJARATI_MONTHS[sel_m]
    weekday_guj = GUJARATI_WEEKDAYS[today.weekday()]

    total_income_month = 0.0
    total_expected_month = 0.0
    total_deposit_cf = sum(t[5] for t in all_tenants)

    paid_entries = []
    pending_entries = []

    for t in all_tenants:
      t_id, t_name, t_phone, t_unit, t_rent, t_dep, t_start, t_notes = t
      ledger = get_12_month_ledger(t_id, sel_y)
      m_rec = [r for r in ledger if r[1] == sel_m][0]
      l_id, _, r_paid, l_bill, w_bill, p_date, status = m_rec
      row_total = r_paid + l_bill + w_bill
      total_income_month += row_total
      total_expected_month += t_rent

      entry_obj = (t, m_rec, row_total)
      if status == "ભરેલ":
        paid_entries.append(entry_obj)
      else:
        pending_entries.append(entry_obj)

    pending_amount_month = max(
        0.0, total_expected_month - sum(x[1][2] for x in paid_entries)
    )

    with nav2:
      st.markdown(
          f"""
                <div class="bb-date-card">
                    <div style="display:flex; align-items:center;">
                        <div class="day-sq">{today.day:02d}</div>
                        <div>
                            <div class="bb-main-date">{month_guj_name}, {sel_y}</div>
                            <div class="bb-sub-date">{weekday_guj} • ભાડુઆત: {len(all_tenants)}</div>
                        </div>
                    </div>
                    <div class="bb-due-box">
                        <div class="bb-due-lbl">બાકી</div>
                        <div class="bb-due-val">₹{pending_amount_month:,.2f}</div>
                    </div>
                </div>
                """,
          unsafe_allow_html=True,
      )

    st.markdown(
        f"""
            <div class="cf-strip">
                <span>C/F (કુલ ડિપોઝીટ)</span>
                <span>₹{total_deposit_cf:,.2f}</span>
            </div>
            """,
        unsafe_allow_html=True,
    )

    if all_tenants:
      pills_html = "".join([
          f'<span class="name-pill" style="{get_name_style(t[0])}">'
          f"● {t[1]} ({t[3]}) • ₹{t[4]:,.0f}</span>"
          for t in all_tenants
      ])
      st.markdown(
          f'<div class="roster-box"><div style="font-size:13px; color:#cbd5e1;'
          f' margin-bottom:5px;"><b>કાયમી ભાડુઆત (એક જ વાર એડ):</b></div>{pills_html}</div>',
          unsafe_allow_html=True,
      )

    if mode_view == "વાર્ષિક / રોજમેળ":
      if not all_tenants:
        st.markdown(
            '<div class="muted-hint">પ્રથમવાર ભાડુઆત ઉમેરવા નીચે \'+\' દબાવો.</div>',
            unsafe_allow_html=True,
        )
      else:
        rt_map = {f"{t[1]} — રૂમ: {t[3]}": t for t in all_tenants}
        rt_lbl = st.selectbox(
            "ભાડુઆત રોજમેળ:", list(rt_map.keys()), key="view_roj_t"
        )
        ry_opt = st.selectbox(
            "વર્ષ:", ["બધા વર્ષો", 2024, 2025, 2026, 2027, 2028], key="view_roj_y"
        )
        rt_row = rt_map[rt_lbl]
        r_rows = get_rojmel_entries(rt_row[0], ry_opt)
        st.markdown(
            f'<div class="bb-sec-income"><span class="sec-title">રોજમેળ કુલ જમા</span><span class="sec-amt">₹{sum(x[8] for x in r_rows):,.2f}</span></div>',
            unsafe_allow_html=True,
        )
        for (
            _,
            _,
            yr_v,
            m_v,
            p_dt,
            rp_v,
            lb_v,
            wb_v,
            tot_v,
            pend_v,
            mode_v,
            _,
            rm_v,
        ) in r_rows:
          st.markdown(
              f"""
                        <div class="voucher-card">
                            <div style="display:flex; justify-content:space-between; align-items:center;">
                                <span class="name-pill" style="{get_name_style(rt_row[0])}">{rt_row[1]}</span>
                                <b style="font-size:16px;">₹{tot_v:,.2f}</b>
                            </div>
                            <div style="font-size:13.5px; color:#e2e8f0; margin-top:6px;">
                                📅 {p_dt} • {GUJARATI_MONTHS.get(m_v,'')} {yr_v} ({mode_v})<br>
                                <b>ભાડું: ₹{rp_v:,.0f} • લાઈટ: ₹{lb_v:,.0f} • પાણી: ₹{wb_v:,.0f}</b> • બાકી: ₹{pend_v:,.0f} {('• ' + rm_v) if rm_v else ''}
                            </div>
                        </div>
                        """,
              unsafe_allow_html=True,
          )
    else:
      st.markdown(
          f"""
                <div class="bb-sec-income">
                    <span class="sec-title">આવક</span>
                    <span class="sec-amt">₹{total_income_month:,.2f}</span>
                </div>
                """,
          unsafe_allow_html=True,
      )

      if not paid_entries:
        st.markdown(
            '<div class="muted-hint">નવી આઈટમ ઉમેરવા માટે \'+\' પર ટેપ કરો અને સંપાદિત કરવા માટે એન્ટ્રી ખોલો.</div>',
            unsafe_allow_html=True,
        )
      else:
        for t, m_rec, row_total in paid_entries:
          t_id, t_name, t_phone, t_unit, t_rent, t_dep, _, _ = t
          l_id, _, r_paid, l_bill, w_bill, p_date, status = m_rec
          with st.expander(
              f"🟢 {t_name} ({t_unit}) — ₹{row_total:,.2f} (ભાડું ₹{r_paid:,.0f} +"
              f" લાઈટ ₹{l_bill:,.0f} + પાણી ₹{w_bill:,.0f})"
          ):
            st.markdown(
                f'<span class="name-pill" style="{get_name_style(t_id)}">બીલ'
                f" વાઉચર: {t_name} • રૂમ {t_unit}</span>",
                unsafe_allow_html=True,
            )
            with st.form(f"paid_frm_{l_id}"):
              c1, c2, c3 = st.columns(3)
              in_r = c1.number_input(
                  "ભાડું (₹):", value=float(r_paid), step=100.0, key=f"r1_{l_id}"
              )
              in_l = c2.number_input(
                  "લાઈટ બિલ (₹):", value=float(l_bill), step=50.0, key=f"l1_{l_id}"
              )
              in_w = c3.number_input(
                  "પાણી બિલ (₹):", value=float(w_bill), step=50.0, key=f"w1_{l_id}"
              )
              c4, c5 = st.columns(2)
              in_d = c4.text_input(
                  "તારીખ:",
                  value=p_date or today.strftime("%d/%m/%Y"),
                  key=f"d1_{l_id}",
              )
              in_m = c5.selectbox(
                  "માધ્યમ:", ["રોકડ", "UPI / GPay", "બેંક / ચેક"], key=f"m1_{l_id}"
              )
              in_rm = st.text_input("નોંધ / મીટર રીડિંગ:", key=f"rm1_{l_id}")
              b_yes, b_no = st.columns(2)
              sub_yes = b_yes.form_submit_button(
                  "હા ✅ સાચવો", use_container_width=True
              )
              b_no.form_submit_button("ના ❌ રદ કરો", use_container_width=True)
              if sub_yes:
                record_monthly_bill_and_rojmel(
                    l_id,
                    t_id,
                    t_rent,
                    sel_y,
                    sel_m,
                    in_r,
                    in_l,
                    in_w,
                    in_d,
                    in_m,
                    "ભરેલ",
                    in_rm,
                )
                st.success("સાચવાઈ ગયું!")
                st.rerun()

            with st.expander("📷 ફોટો / ડોક્યુમેન્ટ / Google ફોલ્ડર લિંક"):
              with st.form(f"doc_p_{l_id}", clear_on_submit=True):
                dtp = st.selectbox(
                    "પ્રકાર:",
                    ["ફોટો", "આધાર કાર્ડ", "PAN / ચૂંટણી", "ભાડા કરાર", "બિલ ફોટો"],
                    key=f"dtp1_{l_id}",
                )
                dfl = st.file_uploader(
                    "ફોટો / PDF પસંદ કરો:",
                    type=["jpg", "jpeg", "png", "pdf"],
                    key=f"dfl1_{l_id}",
                )
                if (
                    st.form_submit_button(
                        "હા ✅ ફોટો/ડોક્યુમેન્ટ સેવ કરો", use_container_width=True
                    )
                    and dfl
                ):
                  add_tenant_document(
                      t_id,
                      dtp,
                      dfl.name,
                      dfl.type or "application/octet-stream",
                      dfl.read(),
                  )
                  st.success("ફોટો / ડોક્યુમેન્ટ સેવ થઈ ગયું!")
                  st.rerun()

              with st.form(f"lnk_p_{l_id}", clear_on_submit=True):
                st.markdown("**🔗 Google Drive ફોલ્ડર / ફાઈલ લિંક એડ કરો**")
                ln_title = st.text_input(
                    "ફોલ્ડર / ડોક્યુમેન્ટનું નામ:",
                    placeholder="દા.ત. આધાર & કરાર ફોલ્ડર",
                    key=f"lnt1_{l_id}",
                )
                ln_url = st.text_input(
                    "Google Drive લિંક:",
                    placeholder="https://drive.google.com/...",
                    key=f"lnu1_{l_id}",
                )
                if st.form_submit_button(
                    "🔗 Google લિંક સેવ કરો", use_container_width=True
                ):
                  if ln_url.strip():
                    add_tenant_link(t_id, ln_title, ln_url)
                    st.success("Google Drive લિંક સેવ થઈ ગઈ!")
                    st.rerun()

              for lk_id, lk_t, lk_u, lk_dt in get_tenant_links(t_id):
                st.markdown(
                    f'<div class="link-row-box">🔗 <b>{lk_t}</b> ({lk_dt})<br><a'
                    f' href="{lk_u}" target="_blank" style="color:#6ee7b7;'
                    f' font-weight:800;">{lk_u}</a></div>',
                    unsafe_allow_html=True,
                )
                if st.button("🗑️ લિંક દૂર કરો", key=f"del_tl1_{l_id}_{lk_id}"):
                  delete_tenant_link(lk_id)
                  st.rerun()

              for d_id, tp_v, nm_v, mime_v, bl_v, dt_v in get_tenant_documents(
                  t_id
              ):
                st.write(f"📎 **{tp_v}** — {nm_v} ({dt_v})")
                if "image" in (mime_v or "") or nm_v.lower().endswith(
                    (".jpg", ".jpeg", ".png")
                ):
                  st.image(
                      bl_v, caption=f"{t_name} — {tp_v}", use_container_width=True
                  )
                st.download_button(
                    "📥 ડાઉનલોડ", data=bl_v, file_name=nm_v, key=f"dp1_{d_id}"
                )

      st.markdown(
          f"""
                <div class="bb-sec-due">
                    <span class="sec-title">બાકી / ખર્ચ</span>
                    <span class="sec-amt">₹{pending_amount_month:,.2f}</span>
                </div>
                """,
          unsafe_allow_html=True,
      )

      if not pending_entries:
        st.markdown(
            '<div class="muted-hint">નવી આઈટમ ઉમેરવા માટે \'+\' પર ટેપ કરો અને સંપાદિત કરવા માટે એન્ટ્રી ખોલો.</div>',
            unsafe_allow_html=True,
        )
      else:
        for t, m_rec, row_total in pending_entries:
          t_id, t_name, t_phone, t_unit, t_rent, t_dep, _, _ = t
          l_id, _, r_paid, l_bill, w_bill, p_date, status = m_rec
          with st.expander(
              f"🟡 {t_name} ({t_unit}) — {month_guj_name} ભાડું/બિલ ભરો (ભાડું:"
              f" ₹{t_rent:,.0f})"
          ):
            st.markdown(
                f'<span class="name-pill" style="{get_name_style(t_id)}">બીલ'
                f" બુક એન્ટ્રી: {t_name} • રૂમ {t_unit}</span>",
                unsafe_allow_html=True,
            )
            with st.form(f"pend_frm_{l_id}"):
              c1, c2, c3 = st.columns(3)
              in_r = c1.number_input(
                  "ભાડું (₹):",
                  value=float(r_paid if r_paid > 0 else t_rent),
                  step=100.0,
                  key=f"r2_{l_id}",
              )
              in_l = c2.number_input(
                  "લાઈટ બિલ (₹):", value=float(l_bill), step=50.0, key=f"l2_{l_id}"
              )
              in_w = c3.number_input(
                  "પાણી બિલ (₹):", value=float(w_bill), step=50.0, key=f"w2_{l_id}"
              )
              c4, c5 = st.columns(2)
              in_d = c4.text_input(
                  "તારીખ:",
                  value=p_date or today.strftime("%d/%m/%Y"),
                  key=f"d2_{l_id}",
              )
              in_m = c5.selectbox(
                  "માધ્યમ:", ["રોકડ", "UPI / GPay", "બેંક / ચેક"], key=f"m2_{l_id}"
              )
              in_rm = st.text_input("નોંધ / મીટર રીડિંગ:", key=f"rm2_{l_id}")
              b_yes2, b_no2 = st.columns(2)
              sub_yes2 = b_yes2.form_submit_button(
                  "હા ✅ જમા કરો", use_container_width=True
              )
              b_no2.form_submit_button("ના ❌ રદ કરો", use_container_width=True)
              if sub_yes2:
                record_monthly_bill_and_rojmel(
                    l_id,
                    t_id,
                    t_rent,
                    sel_y,
                    sel_m,
                    in_r,
                    in_l,
                    in_w,
                    in_d,
                    in_m,
                    "ભરેલ",
                    in_rm,
                )
                st.success(f"{t_name} નો {month_guj_name} નો હિસાબ જમા થઈ ગયો!")
                st.rerun()

            with st.expander("📷 ફોટો / ડોક્યુમેન્ટ / Google ફોલ્ડર લિંક"):
              with st.form(f"doc_pn_{l_id}", clear_on_submit=True):
                dtp2 = st.selectbox(
                    "પ્રકાર:",
                    ["ફોટો", "આધાર કાર્ડ", "PAN / ચૂંટણી", "ભાડા કરાર", "બિલ ફોટો"],
                    key=f"dtp2_{l_id}",
                )
                dfl2 = st.file_uploader(
                    "ફોટો / PDF પસંદ કરો:",
                    type=["jpg", "jpeg", "png", "pdf"],
                    key=f"dfl2_{l_id}",
                )
                if (
                    st.form_submit_button(
                        "હા ✅ ફોટો/ડોક્યુમેન્ટ સેવ કરો", use_container_width=True
                    )
                    and dfl2
                ):
                  add_tenant_document(
                      t_id,
                      dtp2,
                      dfl2.name,
                      dfl2.type or "application/octet-stream",
                      dfl2.read(),
                  )
                  st.success("ફોટો / ડોક્યુમેન્ટ સેવ થઈ ગયું!")
                  st.rerun()

              with st.form(f"lnk_pn_{l_id}", clear_on_submit=True):
                st.markdown("**🔗 Google Drive ફોલ્ડર / ફાઈલ લિંક એડ કરો**")
                ln_title2 = st.text_input(
                    "ફોલ્ડર / ડોક્યુમેન્ટનું નામ:",
                    placeholder="દા.ત. આધાર & કરાર ફોલ્ડર",
                    key=f"lnt2_{l_id}",
                )
                ln_url2 = st.text_input(
                    "Google Drive લિંક:",
                    placeholder="https://drive.google.com/...",
                    key=f"lnu2_{l_id}",
                )
                if st.form_submit_button(
                    "🔗 Google લિંક સેવ કરો", use_container_width=True
                ):
                  if ln_url2.strip():
                    add_tenant_link(t_id, ln_title2, ln_url2)
                    st.success("Google Drive લિંક સેવ થઈ ગઈ!")
                    st.rerun()

              for lk_id, lk_t, lk_u, lk_dt in get_tenant_links(t_id):
                st.markdown(
                    f'<div class="link-row-box">🔗 <b>{lk_t}</b> ({lk_dt})<br><a'
                    f' href="{lk_u}" target="_blank" style="color:#6ee7b7;'
                    f' font-weight:800;">{lk_u}</a></div>',
                    unsafe_allow_html=True,
                )
                if st.button("🗑️ લિંક દૂર કરો", key=f"del_tl2_{l_id}_{lk_id}"):
                  delete_tenant_link(lk_id)
                  st.rerun()

              for d_id, tp_v, nm_v, mime_v, bl_v, dt_v in get_tenant_documents(
                  t_id
              ):
                st.write(f"📎 **{tp_v}** — {nm_v} ({dt_v})")
                if "image" in (mime_v or "") or nm_v.lower().endswith(
                    (".jpg", ".jpeg", ".png")
                ):
                  st.image(
                      bl_v, caption=f"{t_name} — {tp_v}", use_container_width=True
                  )
                st.download_button(
                    "📥 ડાઉનલોડ", data=bl_v, file_name=nm_v, key=f"dp2_{d_id}"
                )

    _, fab_col = st.columns([4.5, 1.5])
    with fab_col:
      if st.button("➕", key="fab_btn", use_container_width=True):
        st.session_state.show_add_box = not st.session_state.show_add_box

    if st.session_state.show_add_box:
      st.markdown("### ➕ નવા ભાડુઆત ઉમેરો (ફક્ત એક જ વાર)")
      with st.form("add_t_form", clear_on_submit=True):
        a1, a2 = st.columns(2)
        n_name = a1.text_input("ભાડુઆતનું નામ *:")
        n_unit = a2.text_input("મકાન / રૂમ નંબર *:")
        n_phone = a1.text_input("મોબાઈલ:")
        n_rent = a2.number_input(
            "માસિક ભાડું (₹) *:", min_value=0.0, step=100.0
        )
        n_dep = a1.number_input("ડિપોઝીટ (₹):", min_value=0.0, step=500.0)
        n_dt = a2.text_input(
            "શરૂઆત તારીખ:", value=today.strftime("%d/%m/%Y")
        )
        n_note = a1.text_input("નોંધ:")
        ay, an = st.columns(2)
        save_t = ay.form_submit_button("હા ✅ સેવ કરો", use_container_width=True)
        cancel_t = an.form_submit_button("ના ❌ બંધ કરો", use_container_width=True)
        if save_t:
          if n_name.strip() and n_unit.strip():
            add_tenant_once(
                n_name, n_phone, n_unit, n_rent, n_dep, n_dt, n_note
            )
            st.session_state.show_add_box = False
            st.success(f"'{n_name.strip()}' કાયમી યાદીમાં ઉમેરાઈ ગયા!")
            st.rerun()
          else:
            st.error("નામ અને રૂમ નંબર લખો.")
        elif cancel_t:
          st.session_state.show_add_box = False
          st.rerun()

  with tab_interest:
    st.markdown("### 💰 વ્યાજ (%) પર આપેલ રકમનો હિસાબ (A4)")
    all_loans = get_interest_loans()
    total_principal_all = sum(l[3] for l in all_loans)
    total_monthly_int_all = sum(l[3] * (l[4] / 100.0) for l in all_loans)

    st.markdown(
        f"""
            <div class="bb-sec-interest">
                <span class="sec-title">કુલ મુદ્દલ: ₹{total_principal_all:,.2f}</span>
                <span class="sec-amt">માસિક વ્યાજ: ₹{total_monthly_int_all:,.2f}</span>
            </div>
            """,
        unsafe_allow_html=True,
    )

    with st.expander(
        "➕ નવા વ્યક્તિને વ્યાજ (%) પર રકમ & સિક્યુરિટી નોંધો",
        expanded=(len(all_loans) == 0),
    ):
      with st.form("add_loan_form", clear_on_submit=True):
        l1, l2 = st.columns(2)
        lp_name = l1.text_input("ભાઈ / પાર્ટીનું નામ *:")
        lp_phone = l2.text_input("મોબાઈલ નંબર:")
        lp_amt = l1.number_input("આપેલ મુદ્દલ રકમ (₹) *:", min_value=0.0, step=1000.0)
        lp_rate = l2.number_input(
            "માસિક વ્યાજ દર (%) *:", min_value=0.0, value=1.0, step=0.25
        )
        lp_dt = l1.text_input("આપેલ તારીખ:", value=today.strftime("%d/%m/%Y"))
        lp_sec_st = l2.selectbox(
            "સિક્યુરિટી સ્થિતિ:",
            ["સિક્યુરિટીમાં જમા", "ગીરો રાખેલ", "પરત આપેલ", "કોઈ સિક્યુરિટી નથી"],
        )
        lp_sec_item = st.text_input(
            "સિક્યુરિટી / ગીરો વિગત (દા.ત. સોનું 15 ગ્રામ, ચાંદી, ગાડી RC બુક,"
            " મકાન/જમીન ડોક્યુમેન્ટ, ચેક):"
        )
        lp_note = st.text_input("વધારાની નોંધ / સાક્ષી:")
        ly, ln = st.columns(2)
        l_save = ly.form_submit_button(
            "હા ✅ વ્યાજ ખાતું સેવ કરો", use_container_width=True
        )
        ln.form_submit_button("ના ❌ રદ કરો", use_container_width=True)
        if l_save:
          if lp_name.strip() and lp_amt > 0:
            add_interest_loan(
                lp_name,
                lp_phone,
                lp_amt,
                lp_rate,
                lp_dt,
                lp_sec_item,
                lp_sec_st,
                lp_note,
            )
            st.success(f"'{lp_name.strip()}' નું વ્યાજ & સિક્યુરિટી ખાતું સેવ થઈ ગયું!")
            st.rerun()
          else:
            st.error("નામ અને મુદ્દલ રકમ લખો.")

    if all_loans:
      loan_map = {
          f"{l[1]} — મુદ્દલ: ₹{l[3]:,.0f} ({l[4]:.2f}% / મહિનો)": l for l in all_loans
      }
      sel_loan_lbl = st.selectbox(
          "વ્યાજ ખાતું પસંદ કરો:", list(loan_map.keys()), key="sel_loan_box"
      )
      cur_loan = loan_map[sel_loan_lbl]
      lid, lname, lphone, lprin, lrate, lgdt, lsec_item, lsec_st, lnotes = (
          cur_loan
      )
      m_int_val = lprin * (lrate / 100.0)
      tx_list = get_interest_txs(lid)

      tot_int_rec = sum(x[3] for x in tx_list)
      tot_prin_rec = sum(x[4] for x in tx_list)
      rem_prin_val = max(0.0, lprin - tot_prin_rec)

      st.markdown(
          f"""
                <div class="voucher-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span class="name-pill" style="{get_name_style(lid + 2)}">● {lname} ({lrate:.2f}% માસિક)</span>
                        <b style="font-size:16px;">માસિક વ્યાજ: ₹{m_int_val:,.2f}</b>
                    </div>
                    <div style="font-size:14px; color:#e2e8f0; margin-top:7px;">
                        📅 આપેલ તારીખ: {lgdt or '-'} &nbsp;|&nbsp; મૂળ મુદ્દલ: <b>₹{lprin:,.2f}</b><br>
                        ✅ મળેલ વ્યાજ: <b>₹{tot_int_rec:,.2f}</b> &nbsp;|&nbsp;
                        ✅ પરત મુદ્દલ: <b>₹{tot_prin_rec:,.2f}</b> &nbsp;|&nbsp;
                        ⏳ બાકી મુદ્દલ: <b>₹{rem_prin_val:,.2f}</b>
                    </div>
                </div>
                <div class="security-box">
                    🛡️ <b>સિક્યુરિટી / ગીરો વિગત:</b> {lsec_item or 'નોંધેલ નથી'}<br>
                    📌 <b>સ્થિતિ:</b> <b>{lsec_st or 'સિક્યુરિટીમાં જમા'}</b>
                </div>
                """,
          unsafe_allow_html=True,
      )

      with st.expander("🛡️ સિક્યુરિટી / ગીરો વિગત બદલો અથવા અપડેટ કરો"):
        with st.form(f"sec_upd_{lid}"):
          u_sec_item = st.text_input(
              "સિક્યુરિટી વિગત (સોનું, ચાંદી, ગાડી ડોક્યુમેન્ટ, વગેરે):",
              value=lsec_item or "",
          )
          sec_opts = [
              "સિક્યુરિટીમાં જમા",
              "ગીરો રાખેલ",
              "પરત આપેલ",
              "કોઈ સિક્યુરિટી નથી",
          ]
          idx_s = sec_opts.index(lsec_st) if lsec_st in sec_opts else 0
          u_sec_st = st.selectbox("સ્થિતિ:", sec_opts, index=idx_s)
          sy, sn = st.columns(2)
          s_upd = sy.form_submit_button("હા ✅ અપડેટ કરો", use_container_width=True)
          sn.form_submit_button("ના ❌ રદ કરો", use_container_width=True)
          if s_upd:
            update_interest_security(lid, u_sec_item, u_sec_st)
            st.success("સિક્યુરિટી વિગત અપડેટ થઈ ગઈ!")
            st.rerun()

      with st.expander("💵 વ્યાજ જમા / મુદ્દલ પરત એન્ટ્રી કરો"):
        with st.form(f"tx_loan_frm_{lid}", clear_on_submit=True):
          tc1, tc2 = st.columns(2)
          tx_dt_in = tc1.text_input("જમા તારીખ:", value=today.strftime("%d/%m/%Y"))
          tx_tp_in = tc2.selectbox(
              "પ્રકાર:", ["વ્યાજ જમા", "મુદ્દલ પરત", "વ્યાજ + મુદ્દલ બંને"]
          )
          int_in = tc1.number_input(
              "મળેલ વ્યાજ (₹):", min_value=0.0, value=float(m_int_val), step=100.0
          )
          prin_in = tc2.number_input(
              "પરત મળેલ મુદ્દલ (₹):", min_value=0.0, value=0.0, step=500.0
          )
          mode_in = tc1.selectbox("માધ્યમ:", ["રોકડ", "UPI / GPay", "બેંક / ચેક"])
          rem_in = tc2.text_input("નોંધ:")
          ty, tn = st.columns(2)
          t_save = ty.form_submit_button(
              "હા ✅ રોજમેળમાં સાચવો", use_container_width=True
          )
          tn.form_submit_button("ના ❌ રદ કરો", use_container_width=True)
          if t_save:
            add_interest_tx(
                lid, tx_dt_in, tx_tp_in, int_in, prin_in, mode_in, rem_in
            )
            st.success("વ્યાજ એન્ટ્રી સાચવાઈ ગઈ!")
            st.rerun()

      with st.expander(
          "📷 સિક્યુરિટી / ડોક્યુમેન્ટ / Google Drive ફોલ્ડર લિંક"
      ):
        with st.form(f"ldoc_frm_{lid}", clear_on_submit=True):
          ldt = st.selectbox(
              "પ્રકાર:",
              [
                  "સિક્યુરિટી / વસ્તુનો ફોટો",
                  "ગાડી / જમીન / મકાન ડોક્યુમેન્ટ",
                  "સહી કરેલ ચિઠ્ઠી / કરાર",
                  "આધાર / PAN",
              ],
          )
          ldfl = st.file_uploader(
              "ફોટો / PDF પસંદ કરો:", type=["jpg", "jpeg", "png", "pdf"]
          )
          if (
              st.form_submit_button(
                  "હા ✅ ફોટો/ડોક્યુમેન્ટ સેવ કરો", use_container_width=True
              )
              and ldfl
          ):
            add_interest_document(
                lid,
                ldt,
                ldfl.name,
                ldfl.type or "application/octet-stream",
                ldfl.read(),
            )
            st.success("ફોટો / ડોક્યુમેન્ટ સેવ થઈ ગયું!")
            st.rerun()

        with st.form(f"llnk_frm_{lid}", clear_on_submit=True):
          st.markdown("**🔗 Google Drive ફોલ્ડર / ફાઈલ લિંક એડ કરો**")
          ll_title = st.text_input(
              "ફોલ્ડર / ડોક્યુમેન્ટનું નામ:",
              placeholder="દા.ત. સિક્યુરિટી & કરાર ફોલ્ડર",
          )
          ll_url = st.text_input(
              "Google Drive લિંક:", placeholder="https://drive.google.com/..."
          )
          if st.form_submit_button(
              "🔗 Google લિંક સેવ કરો", use_container_width=True
          ):
            if ll_url.strip():
              add_interest_link(lid, ll_title, ll_url)
              st.success("Google Drive લિંક સેવ થઈ ગઈ!")
              st.rerun()

        for lk_id, lk_t, lk_u, lk_dt in get_interest_links(lid):
          st.markdown(
              f'<div class="link-row-box">🔗 <b>{lk_t}</b> ({lk_dt})<br><a'
              f' href="{lk_u}" target="_blank" style="color:#6ee7b7;'
              f' font-weight:800;">{lk_u}</a></div>',
              unsafe_allow_html=True,
          )
          if st.button("🗑️ લિંક દૂર કરો", key=f"del_il_{lid}_{lk_id}"):
            delete_interest_link(lk_id)
            st.rerun()

        for d_id, tp_v, nm_v, mime_v, bl_v, dt_v in get_interest_documents(lid):
          st.write(f"📎 **{tp_v}** — {nm_v} ({dt_v})")
          if "image" in (mime_v or "") or nm_v.lower().endswith(
              (".jpg", ".jpeg", ".png")
          ):
            st.image(bl_v, caption=f"{lname} — {tp_v}", use_container_width=True)
          st.download_button(
              "📥 ડાઉનલોડ", data=bl_v, file_name=nm_v, key=f"ldp_{d_id}"
          )

      st.markdown("#### 📄 A4 સાઈઝમાં ટોટલ વ્યાજ & સિક્યુરિટી હિસાબ (PDF & Word)")
      mc1, mc2 = st.columns(2)
      months_cnt = mc1.number_input(
          "કુલ કેટલા મહિનાનું વ્યાજ ગણવું? (મહિના):",
          min_value=1,
          max_value=120,
          value=12,
          step=1,
      )
      exp_int_tot = m_int_val * months_cnt
      pending_int_tot = max(0.0, exp_int_tot - tot_int_rec)
      final_total_due = rem_prin_val + pending_int_tot
      mc2.metric("કુલ બાકી લેણું (મુદ્દલ + વ્યાજ)", f"₹{final_total_due:,.2f}")

      int_a4_pdf = generate_interest_a4_pdf(cur_loan, tx_list, int(months_cnt))
      st.download_button(
          label=f"📑 {lname} નો A4 ટોટલ હિસાબ PDF ડાઉનલોડ કરો",
          data=int_a4_pdf,
          file_name=f"INTEREST_A4_HISAB_{lname}.pdf",
          mime="application/pdf",
          use_container_width=True,
      )

      int_a4_docx = generate_interest_a4_docx(cur_loan, tx_list, int(months_cnt))
      st.download_button(
          label=f"📄 {lname} નો A4 ટોટલ હિસાબ Word (.docx) ડાઉનલોડ કરો",
          data=int_a4_docx,
          file_name=f"INTEREST_A4_HISAB_{lname}.docx",
          mime=(
              "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
          ),
          use_container_width=True,
      )

      wa_int_msg = (
          f"💰 *RAMAVAT HOME CARE - વ્યાજ (%) હિસાબ*\n"
          f"👤 {lname}\n"
          f"💵 મુદ્દલ: ₹{lprin:,.0f} ({lrate:.2f}% માસિક)\n"
          f"🛡️ સિક્યુરિટી: {lsec_item or '-'} ({lsec_st or '-'})\n"
          f"📅 કુલ મહિના ({months_cnt}): વ્યાજ ₹{exp_int_tot:,.0f}\n"
          f"✅ મળેલ વ્યાજ: ₹{tot_int_rec:,.0f} | ⏳ બાકી વ્યાજ: ₹{pending_int_tot:,.0f}\n"
          f"🏦 બાકી મુદ્દલ: ₹{rem_prin_val:,.0f}\n"
          f"👉 *કુલ બાકી લેણું: ₹{final_total_due:,.0f}*"
      )
      st.markdown(
          f'<a href="{build_whatsapp_url(lphone, wa_int_msg)}" target="_blank" style="text-decoration:none;"><button class="wa-btn">🟢 WhatsApp વ્યાજ હિસાબ મોકલો</button></a>',
          unsafe_allow_html=True,
      )

      if tx_list:
        with st.expander("📜 વ્યાજ જમા / મુદ્દલ પરત રોજમેળ યાદી"):
          for _, t_dt, t_tp, i_pd, p_rep, p_md, rm in tx_list:
            st.write(
                f"📅 **{t_dt}** | {t_tp} | વ્યાજ: ₹{i_pd:,.2f} | મુદ્દલ પરત:"
                f" ₹{p_rep:,.2f} ({p_md}) {('— ' + rm) if rm else ''}"
            )

      with st.expander("🔒 આ વ્યાજ ખાતું ડિલીટ કરો (હા / ના)"):
        dy, dn = st.columns(2)
        if dy.button("હા ✅ ડિલીટ કરો", key=f"dy_l_{lid}", use_container_width=True):
          delete_interest_loan_permanent(lid)
          st.success("ડિલીટ થઈ ગયું.")
          st.rerun()
        if dn.button("ના ❌ રાખો", key=f"dn_l_{lid}", use_container_width=True):
          st.info("ખાતું સુરક્ષિત રાખ્યું છે.")

  with tab_charts:
    st.markdown("### ← ચાર્ટ્સ")
    ch1, ch2 = st.columns([1.2, 2.8])
    with ch1:
      ch_scope = st.selectbox("સમયગાળો:", ["માસિક", "બધા સમયે"], index=0)
    with ch2:
      ch_m = st.selectbox(
          "મહિનો:",
          list(GUJARATI_MONTHS.keys()),
          format_func=lambda m: f"< {GUJARATI_MONTHS[m]} {st.session_state.cur_year} >",
          index=st.session_state.cur_month - 1,
      )
    ch_type = st.radio(
        "પ્રકાર:",
        ["આવક", "✓ ખર્ચ / બાકી"],
        horizontal=True,
        label_visibility="collapsed",
    )
    all_roj = get_rojmel_entries(
        None, None if ch_scope == "બધા સમયે" else st.session_state.cur_year
    )
    if ch_scope != "બધા સમયે":
      all_roj = [x for x in all_roj if x[3] == ch_m]
    t_name_map = {t[0]: f"{t[1]} ({t[3]})" for t in all_tenants}
    st.markdown('<div class="panel-box">', unsafe_allow_html=True)
    if ch_type == "આવક":
      if not all_roj:
        st.markdown(
            "<div style='text-align:center; color:#94a3b8;"
            " padding-top:45px;'>બતાવવા માટે કોઈ આઈટમ્સ નથી.</div>",
            unsafe_allow_html=True,
        )
      else:
        by_tenant = {}
        for row in all_roj:
          lbl = t_name_map.get(row[1], f"Tenant #{row[1]}")
          by_tenant[lbl] = by_tenant.get(lbl, 0.0) + row[8]
        st.bar_chart(by_tenant)
        for k, v in by_tenant.items():
          st.markdown(
              f"<div style='display:flex;"
              f" justify-content:space-between;'><span>{k}</span><b>₹{v:,.2f}</b></div>",
              unsafe_allow_html=True,
          )
    else:
      st.markdown(
          "<div style='text-align:center; color:#fbbf24;"
          f" padding-top:35px;'>કુલ બાકી ભાડું: ₹{pending_amount_month:,.2f}</div>",
          unsafe_allow_html=True,
      )
    st.markdown("</div>", unsafe_allow_html=True)

  with tab_settings:
    st.markdown("### ← સેટિંગ્સ & A4 PDF")
    st.markdown(
        """
            <div class="set-row">
                <div class="set-title">ગુજરાતી (Gujarati)</div>
                <div class="set-sub">ભાષા • RAMAVAT HOME CARE BILL BOOK</div>
            </div>
            <div class="set-row">
                <div class="set-title">ચલણ</div>
                <div class="set-sub"><b>INR - Indian Rupee (₹)</b></div>
            </div>
            <div class="set-row">
                <div class="set-title">☁️ Google Drive બેકઅપ & નિકાસ</div>
                <div class="set-sub">CSV ફાઈલ ડાઉનલોડ કરીને Google Drive માં બેકઅપ રાખો.</div>
            </div>
            """,
        unsafe_allow_html=True,
    )
    all_roj_global = get_rojmel_entries(None, None)
    st.download_button(
        label="☁️ Google Drive બેકઅપ ફાઈલ (CSV) ડાઉનલોડ કરો",
        data=generate_csv_backup(all_tenants, all_roj_global),
        file_name="RAMAVAT_GOOGLE_DRIVE_BACKUP.csv",
        mime="text/csv",
        use_container_width=True,
    )
    st.divider()
    if all_tenants:
      s_map = {f"{t[1]} — રૂમ: {t[3]}": t for t in all_tenants}
      s_lbl = st.selectbox("ભાડુઆત પસંદ કરો:", list(s_map.keys()), key="set_t_sel")
      st_row = s_map[s_lbl]
      st_id, st_name, st_phone, st_unit, st_rent, st_dep, st_start, st_notes = (
          st_row
      )
      st.markdown(
          f'<span class="name-pill" style="{get_name_style(st_id)}">પસંદ કરેલ'
          f" ભાડુઆત: {st_name} • રૂમ {st_unit}</span>",
          unsafe_allow_html=True,
      )
      rc1, rc2 = st.columns(2)
      rec_y = rc1.selectbox(
          "વર્ષ:", [2024, 2025, 2026, 2027, 2028], index=2, key="ry"
      )
      rec_m = rc2.selectbox(
          "મહિનો (માસિક રસીદ માટે):",
          list(GUJARATI_MONTHS.keys()),
          format_func=lambda m: GUJARATI_MONTHS[m],
          index=st.session_state.cur_month - 1,
          key="rm",
      )
      s_12 = get_12_month_ledger(st_id, rec_y)
      m_cur = [r for r in s_12 if r[1] == rec_m][0]
      _, _, rp, lb, wb, pdt, mst = m_cur
      mtot = rp + lb + wb
      mpend = max(0.0, float(st_rent) - float(rp))

      pdf_rec_bytes = generate_receipt_pdf(
          st_name,
          st_phone,
          st_unit,
          rec_y,
          rec_m,
          pdt,
          rp,
          lb,
          wb,
          mtot,
          mpend,
          mst,
          st_dep,
      )
      st.download_button(
          label=f"🧾 {GUJARATI_MONTHS[rec_m]} {rec_y} ની માસિક રસીદ A4 PDF ડાઉનલોડ કરો",
          data=pdf_rec_bytes,
          file_name=f"RECEIPT_{st_unit}_{rec_m}_{rec_y}.pdf",
          mime="application/pdf",
          use_container_width=True,
      )
      st.markdown("#### 🏁 ભાડુઆત છૂટો થાય ત્યારે (12 Month Final Settlement A4)")
      fd1, fd2 = st.columns(2)
      ded_amt = fd1.number_input(
          "કપાત / બાકી બિલ (₹):", min_value=0.0, step=100.0, key=f"ded_{st_id}"
      )
      ded_note = fd2.text_input(
          "કપાત વિગત (દા.ત. છેલ્લું લાઈટ બિલ):", key=f"dedn_{st_id}"
      )
      final_pdf = generate_12month_final_settlement_pdf(
          st_name, st_phone, st_unit, rec_y, st_rent, st_dep, s_12, ded_amt, ded_note
      )
      st.download_button(
          label=f"📑 12 MONTH FINAL SETTLEMENT A4 PDF ({rec_y}) ડાઉનલોડ કરો",
          data=final_pdf,
          file_name=f"RAMAVAT_FINAL_SETTLEMENT_A4_{st_unit}_{rec_y}.pdf",
          mime="application/pdf",
          use_container_width=True,
      )
      final_docx = generate_12month_final_settlement_docx(
          st_name, st_phone, st_unit, rec_y, st_rent, st_dep, s_12, ded_amt, ded_note
      )
      st.download_button(
          label=f"📄 12 MONTH FINAL SETTLEMENT A4 Word (.docx) ડાઉનલોડ કરો",
          data=final_docx,
          file_name=f"RAMAVAT_FINAL_SETTLEMENT_A4_{st_unit}_{rec_y}.docx",
          mime=(
              "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
          ),
          use_container_width=True,
      )
      wa_msg = (
          f"🧾 *RAMAVAT HOME CARE - રસીદ*\n"
          f"👤 {st_name} (રૂમ: {st_unit})\n"
          f"📅 {GUJARATI_MONTHS[rec_m]} {rec_y}\n"
          f"🏠 ભાડું: ₹{rp:,.0f} | 💡 લાઈટ: ₹{lb:,.0f} | 💧 પાણી: ₹{wb:,.0f}\n"
          f"💰 *કુલ જમા: ₹{mtot:,.0f}* ({mst})\n"
          f"⏳ બાકી: ₹{mpend:,.0f} | 🔒 ડિપોઝીટ: ₹{st_dep:,.0f}"
      )
      wa_href = build_whatsapp_url(st_phone, wa_msg)
      st.markdown(
          f'<a href="{wa_href}" target="_blank" style="text-decoration:none;"><button class="wa-btn">🟢 WhatsApp રસીદ મોકલો</button></a>',
          unsafe_allow_html=True,
      )
      with st.expander("🪪 ભાડુઆતના ફોટા, ID ડોક્યુમેન્ટ્સ & Google ફોલ્ડર લિંક"):
        with st.form(f"s_doc_{st_id}", clear_on_submit=True):
          d_tp = st.selectbox(
              "પ્રકાર:", ["ફોટો", "સરકારી ID", "ચૂંટણી / PAN", "ભાડા કરાર", "અન્ય"]
          )
          d_fl = st.file_uploader(
              "ફાઈલ (JPG, PNG, PDF):", type=["jpg", "jpeg", "png", "pdf"]
          )
          dy_s, dn_s = st.columns(2)
          doc_s = dy_s.form_submit_button("હા ✅ સેવ કરો", use_container_width=True)
          dn_s.form_submit_button("ના ❌ રદ કરો", use_container_width=True)
          if doc_s and d_fl:
            add_tenant_document(
                st_id,
                d_tp,
                d_fl.name,
                d_fl.type or "application/octet-stream",
                d_fl.read(),
            )
            st.success("સેવ થઈ ગયું!")
            st.rerun()
        with st.form(f"s_lnk_{st_id}", clear_on_submit=True):
          st.markdown("**🔗 Google Drive ફોલ્ડર / ડોક્યુમેન્ટ લિંક એડ કરો**")
          s_ltitle = st.text_input(
              "ફોલ્ડર / ડોક્યુમેન્ટનું નામ:",
              placeholder="દા.ત. ભાડુઆત ડોક્યુમેન્ટ ફોલ્ડર",
          )
          s_lurl = st.text_input(
              "Google Drive લિંક:", placeholder="https://drive.google.com/..."
          )
          if st.form_submit_button(
              "🔗 Google લિંક સેવ કરો", use_container_width=True
          ):
            if s_lurl.strip():
              add_tenant_link(st_id, s_ltitle, s_lurl)
              st.success("Google Drive લિંક સેવ થઈ ગઈ!")
              st.rerun()
        for lk_id, lk_t, lk_u, lk_dt in get_tenant_links(st_id):
          st.markdown(
              f'<div class="link-row-box">🔗 <b>{lk_t}</b> ({lk_dt})<br><a'
              f' href="{lk_u}" target="_blank" style="color:#6ee7b7;'
              f' font-weight:800;">{lk_u}</a></div>',
              unsafe_allow_html=True,
          )
          if st.button("🗑️ લિંક દૂર કરો", key=f"del_sl_{st_id}_{lk_id}"):
            delete_tenant_link(lk_id)
            st.rerun()
        for d_id, tp_v, nm_v, mime_v, bl_v, dt_v in get_tenant_documents(st_id):
          st.write(f"📄 **{tp_v}** — {nm_v} ({dt_v})")
          if "image" in (mime_v or "") or nm_v.lower().endswith(
              (".jpg", ".jpeg", ".png")
          ):
            st.image(bl_v, caption=f"{st_name} — {tp_v}", use_container_width=True)
          st.download_button(
              "📥 ડાઉનલોડ", data=bl_v, file_name=nm_v, key=f"sdl_{d_id}"
          )
      with st.expander("🔒 કાયમી ડિલીટ (હા / ના)"):
        del_y, del_n = st.columns(2)
        if del_y.button(
            "હા ✅ ડિલીટ કરો", key=f"bd_y_{st_id}", use_container_width=True
        ):
          delete_tenant_permanent(st_id)
          st.success("ડિલીટ થઈ ગયું.")
          st.rerun()
        if del_n.button(
            "ના ❌ રાખો", key=f"bd_n_{st_id}", use_container_width=True
        ):
          st.info("ભાડુઆતનો રેકોર્ડ સુરક્ષિત રાખ્યો છે.")

# ══════════════════════════════════════════════════════════════════
# APP 2: RAMAVAT_BAZAR (EXACT COLORFUL ROYAL MARKETPLACE FORMAT)
# ══════════════════════════════════════════════════════════════════
else:
  st.markdown(
      """
        <style>
        html, body, .stApp {
            background: linear-gradient(180deg, #f3f4f8 0%, #e9edf5 100%) !important;
            color: #0f172a !important;
            font-family: 'Segoe UI', Roboto, sans-serif;
            overflow-x: hidden !important;
        }
        h1, h2, h3, h4, h5, h6, p, span, label, div {
            color: #0f172a;
        }
        div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #0f172a !important;
        }
        .rb-header {
            background: linear-gradient(135deg, #312e81 0%, #7e22ce 48%, #db2777 100%);
            padding: 15px 16px;
            border-radius: 18px;
            margin-bottom: 10px;
            color: #ffffff !important;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 8px 22px rgba(126, 34, 206, 0.25);
            border: 1px solid rgba(255, 255, 255, 0.22);
        }
        .rb-brand {
            font-size: 21px;
            font-weight: 900;
            color: #ffffff !important;
            letter-spacing: 0.5px;
        }
        .rb-sub {
            font-size: 12px;
            color: #fde047 !important;
            font-weight: 800;
            margin-top: 2px;
        }
        .rb-user-chip {
            background: rgba(255, 255, 255, 0.18);
            border: 1px solid rgba(253, 224, 71, 0.75);
            color: #ffffff !important;
            padding: 6px 11px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 800;
            white-space: nowrap;
        }
        .rb-banner {
            background: linear-gradient(90deg, #fef3c7 0%, #e0e7ff 50%, #fce7f3 100%);
            border: 1px solid #c084fc;
            border-left: 5px solid #7e22ce;
            border-radius: 12px;
            padding: 9px 13px;
            font-size: 13px;
            font-weight: 800;
            color: #4c1d95 !important;
            margin-bottom: 10px;
            box-shadow: 0 3px 10px rgba(124, 58, 237, 0.08);
        }
        .cat-pills-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            margin: 6px 0 10px 0;
        }
        .cat-pill-item {
            padding: 6px 11px;
            border-radius: 999px;
            font-size: 12.5px;
            font-weight: 900;
            border: 1px solid rgba(0,0,0,0.08);
        }
        .rb-card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 15px;
            padding: 10px;
            margin-bottom: 12px;
            box-shadow: 0 5px 14px rgba(15, 23, 42, 0.07);
        }
        .rb-price {
            font-size: 17.5px;
            font-weight: 900;
            color: #111827 !important;
            margin-top: 6px;
        }
        .rb-title {
            font-size: 14.5px;
            font-weight: 800;
            color: #1e293b !important;
            margin-top: 2px;
        }
        .rb-meta {
            font-size: 12px;
            color: #475569 !important;
            margin-top: 3px;
            line-height: 1.35;
        }
        .rb-desc-box {
            background-color: #f8fafc;
            border-left: 3px solid #7e22ce;
            border-radius: 8px;
            padding: 7px 9px;
            margin-top: 6px;
            font-size: 12.5px;
            color: #1e293b !important;
            white-space: pre-line;
            line-height: 1.4;
        }
        .rb-badge-sold {
            display: inline-block;
            background-color: #fee2e2;
            color: #b91c1c !important;
            font-size: 11px;
            font-weight: 900;
            padding: 2px 8px;
            border-radius: 999px;
            margin-left: 4px;
        }
        .rb-badge-avail {
            display: inline-block;
            background-color: #dcfce7;
            color: #15803d !important;
            font-size: 11px;
            font-weight: 900;
            padding: 2px 8px;
            border-radius: 999px;
            margin-left: 4px;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
            background-color: #ffffff;
            padding: 6px;
            border-radius: 14px;
            border: 1px solid #cbd5e1;
            margin-bottom: 10px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 10px !important;
            font-weight: 800 !important;
            font-size: 13.5px !important;
            padding: 8px 10px !important;
        }
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #4f46e5 0%, #db2777 100%) !important;
            color: #ffffff !important;
        }
        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff !important;
            color: #0f172a !important;
            font-size: 15px !important;
            font-weight: 700 !important;
            border: 1.5px solid #c7d2fe !important;
            border-radius: 12px !important;
        }
        .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
            background: linear-gradient(135deg, #4338ca 0%, #be185d 100%) !important;
            color: #ffffff !important;
            font-weight: 800 !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 44px !important;
            box-shadow: 0 3px 10px rgba(190, 24, 93, 0.22);
        }
        .wa-link-btn {
            display: block;
            text-align: center;
            background: linear-gradient(135deg, #059669 0%, #16a34a 100%);
            color: #ffffff !important;
            padding: 8px 10px;
            border-radius: 10px;
            font-weight: 900;
            font-size: 13px;
            text-decoration: none;
            margin-top: 8px;
            box-shadow: 0 3px 8px rgba(22, 163, 74, 0.25);
        }
        </style>
        """,
      unsafe_allow_html=True,
  )

  CAT_STYLES = {
      "બધું": ("🛍️", "#6d28d9", "#ede9fe"),
      "જમીન": ("🏞️", "#047857", "#d1fae5"),
      "મકાન": ("🏠", "#1d4ed8", "#dbeafe"),
      "દુકાન": ("🏪", "#b45309", "#fef3c7"),
      "ગાડી": ("🚗", "#be123c", "#ffe4e6"),
  }

  def register_user(username, full_name, phone, password):
    u = str(username or "").strip().lower()
    fn = str(full_name or "").strip()
    ph = str(phone or "").strip()
    pw = str(password or "").strip()
    if not u or not fn or not pw:
      return False, "યુઝરનેમ, પૂરું નામ અને પાસવર્ડ ભરો."
    try:
      with get_conn() as conn:
        c = conn.cursor()
        c.execute(
            """
                  INSERT INTO users (username, full_name, phone, password_hash, role)
                  VALUES (?, ?, ?, ?, 'user')
              """,
            (u, fn, ph, hash_password(pw)),
        )
      return True, "એકાઉન્ટ બની ગયું! હવે લોગિન કરો."
    except sqlite3.IntegrityError:
      return False, "આ યુઝરનેમ પહેલેથી નોંધાયેલ છે."

  def login_user(username, password):
    u = str(username or "").strip().lower()
    pw_h = hash_password(password)
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              SELECT id, username, full_name, phone, role
              FROM users WHERE username = ? AND password_hash = ?
          """,
          (u, pw_h),
      )
      return c.fetchone()

  def add_listing(
      owner_id,
      owner_name,
      phone,
      category,
      title,
      price,
      location,
      deal_type,
      description,
      photo_blob,
      photo_name,
  ):
    dt_str = today.strftime("%d/%m/%Y")
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
              INSERT INTO listings
              (owner_id, owner_name, phone, category, title, price, location, deal_type, status, description, photo_blob, photo_name, created_at)
              VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'ઉપલબ્ધ', ?, ?, ?, ?)
          """,
          (
              int(owner_id),
              str(owner_name).strip(),
              str(phone or "").strip(),
              str(category).strip(),
              str(title).strip(),
              float(price or 0),
              str(location or "").strip(),
              str(deal_type or "વેચાણ (Sell)").strip(),
              str(description or "").strip(),
              photo_blob,
              str(photo_name or ""),
              dt_str,
          ),
      )

  def get_listings(category_filter="બધું", search_q=""):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
              SELECT id, owner_id, owner_name, phone, category, title, price, location, deal_type, status, description, photo_blob, photo_name, created_at
              FROM listings ORDER BY id DESC
          """)
      rows = c.fetchall()
    out = []
    q = str(search_q or "").strip().lower()
    for r in rows:
      if category_filter != "બધું" and r[4] != category_filter:
        continue
      if q:
        hay = f"{r[5]} {r[7]} {r[4]} {r[10]} {r[2]}".lower()
        if q not in hay:
          continue
      out.append(r)
    return out

  def update_listing_status(listing_id, new_status):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          "UPDATE listings SET status = ? WHERE id = ?",
          (str(new_status), int(listing_id)),
      )

  def delete_listing(listing_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM listings WHERE id = ?", (int(listing_id),))

  def generate_bazar_csv():
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow([
        "તારીખ",
        "માલિક",
        "મોબાઈલ",
        "કેટેગરી",
        "પ્રકાર",
        "શીર્ષક",
        "કિંમત",
        "વિસ્તાર",
        "સ્થિતિ",
        "વિગત",
    ])
    for r in get_listings("બધું", ""):
      w.writerow([r[13], r[2], r[3], r[4], r[8], r[5], r[6], r[7], r[9], r[10]])
    return out.getvalue().encode("utf-8-sig")

  def restore_bazar_csv(csv_bytes):
    text = csv_bytes.decode("utf-8-sig", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    cnt = 0
    for row in reader:
      ttl = (row.get("શીર્ષક") or "").strip()
      if not ttl:
        continue
      add_listing(
          1,
          row.get("માલિક") or "RAMAVAT ADMIN",
          row.get("મોબાઈલ") or "",
          row.get("કેટેગરી") or "જમીન",
          ttl,
          float(row.get("કિંમત") or 0),
          row.get("વિસ્તાર") or "",
          row.get("પ્રકાર") or "વેચાણ (Sell)",
          row.get("વિગત") or "",
          None,
          "",
      )
      cnt += 1
    return cnt

  def make_wa_url(phone, title, price):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    msg = f"નમસ્તે *RAMAVAT_BAZAR* પર '{title}' (₹{price:,.0f}) વિશે માહિતી જોઈએ છે."
    enc = urllib.parse.quote(msg)
    return (
        f"https://api.whatsapp.com/send?phone={digits}&text={enc}"
        if digits
        else f"https://api.whatsapp.com/send?text={enc}"
    )

  if "rb_user" not in st.session_state:
    st.session_state.rb_user = None

  cur_user = st.session_state.rb_user
  user_chip_txt = f"👤 {cur_user[2]}" if cur_user else "🔒 Guest (Login)"

  st.markdown(
      f"""
        <div class="rb-header">
            <div>
                <div class="rb-brand">🏛️ RAMAVAT_BAZAR</div>
                <div class="rb-sub">જમીન • મકાન • દુકાન • ગાડી લે-વેચ</div>
            </div>
            <div class="rb-user-chip">{user_chip_txt}</div>
        </div>
        <div class="rb-banner">
            🌈 રંગબેરંગી પ્રોપર્ટી & ઓટો બજાર • સીધો WhatsApp સંપર્ક & લોગિન એકાઉન્ટ
        </div>
        """,
      unsafe_allow_html=True,
  )

  tab_home, tab_post, tab_account = st.tabs([
      "🏠 Home",
      "➕ પોસ્ટ મૂકો",
      "👤 Account (Login) & Backup",
  ])

  with tab_home:
    search_txt = st.text_input(
        "🔍 શોધો:",
        placeholder="જમીન, મકાન, દુકાન, ગાડી અથવા વિસ્તાર લખો...",
        label_visibility="collapsed",
    )
    cats = ["બધું", "જમીન", "મકાન", "દુકાન", "ગાડી"]
    sel_cat = st.radio(
        "કેટેગરી પસંદ કરો:",
        cats,
        horizontal=True,
        format_func=lambda c: f"{CAT_STYLES[c][0]} {c}",
    )
    badges_html = "".join([
        f'<span class="cat-pill-item" style="background:{CAT_STYLES[c][2]};'
        f' color:{CAT_STYLES[c][1]};">{CAT_STYLES[c][0]} {c}</span>'
        for c in cats
    ])
    st.markdown(
        f'<div class="cat-pills-wrap">{badges_html}</div>',
        unsafe_allow_html=True,
    )
    items = get_listings(sel_cat, search_txt)
    if not items:
      st.info(
          "હાલ કોઈ પોસ્ટ નથી. '➕ પોસ્ટ મૂકો' ટેબમાં જઈને નવી જમીન, મકાન, દુકાન"
          " કે ગાડી ઉમેરો."
      )
    else:
      for i in range(0, len(items), 2):
        pair = items[i : i + 2]
        g_cols = st.columns(2)
        for j, item in enumerate(pair):
          (
              lid,
              oid,
              oname,
              oph,
              ocat,
              otitle,
              oprice,
              oloc,
              odeal,
              ostatus,
              odesc,
              ophoto,
              _,
              odt,
          ) = item
          c_ico, c_fg, c_bg = CAT_STYLES.get(ocat, ("📦", "#4338ca", "#e0e7ff"))
          with g_cols[j]:
            st.markdown(
                f'<div class="rb-card" style="border-top: 4px solid {c_fg};">',
                unsafe_allow_html=True,
            )
            if ophoto:
              st.image(ophoto, use_container_width=True)
            else:
              st.markdown(
                  f"<div style='height:120px; background:{c_bg};"
                  " border-radius:10px; display:flex; align-items:center;"
                  " justify-content:center; font-size:36px;'>"
                  f"{c_ico}</div>",
                  unsafe_allow_html=True,
              )
            st_badge = (
                '<span class="rb-badge-sold">SOLD</span>'
                if ostatus == "વેચાઈ ગઈ"
                else '<span class="rb-badge-avail">ACTIVE</span>'
            )
            desc_html = (
                f'<div class="rb-desc-box" style="border-left-color:{c_fg};">{odesc}</div>'
                if odesc
                else ""
            )
            st.markdown(
                f"""
                            <span style="display:inline-block; background:{c_bg}; color:{c_fg}; font-size:11px; font-weight:900; padding:2px 8px; border-radius:999px; margin-top:4px;">{c_ico} {ocat}</span>{st_badge}
                            <div class="rb-price">₹{oprice:,.0f}</div>
                            <div class="rb-title">{otitle}</div>
                            <div class="rb-meta">📍 {oloc or '-'} • {odeal}<br>👤 {oname} ({odt})</div>
                            {desc_html}
                            """,
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<a href="{make_wa_url(oph, otitle, oprice)}" target="_blank" class="wa-link-btn">💬 WhatsApp</a>',
                unsafe_allow_html=True,
            )
            if cur_user and (cur_user[0] == oid or cur_user[4] == "admin"):
              act1, act2 = st.columns(2)
              nxt_st = "વેચાઈ ગઈ" if ostatus == "ઉપલબ્ધ" else "ઉપલબ્ધ"
              if act1.button(
                  f"🔄 {nxt_st}", key=f"st_{lid}", use_container_width=True
              ):
                update_listing_status(lid, nxt_st)
                st.rerun()
              if act2.button(
                  "🗑️ કાઢો", key=f"dl_{lid}", use_container_width=True
              ):
                delete_listing(lid)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

  with tab_post:
    st.markdown("### ➕ નવી જમીન / મકાન / દુકાન / ગાડી પોસ્ટ કરો")
    if not cur_user:
      st.warning("પોસ્ટ મૂકવા માટે પહેલા '👤 Account (Login)' ટેબમાં લોગિન કરો.")
    else:
      with st.form("post_listing_form", clear_on_submit=True):
        p_cat = st.selectbox("કેટેગરી *:", ["જમીન", "મકાન", "દુકાન", "ગાડી"])
        p_deal = st.selectbox(
            "પ્રકાર:", ["વેચાણ (Sell)", "ખરીદી માંગણી (Buy)", "ભાડે (Rent)"]
        )
        p_title = st.text_input(
            "શીર્ષક / મુખ્ય નામ *:",
            placeholder="દા.ત. હાઈવે નજીક ખેતીની જમીન અથવા 2 BHK મકાન",
        )
        p_price = st.number_input("કિંમત (₹) *:", min_value=0.0, step=10000.0)
        p_loc = st.text_input(
            "વિસ્તાર / ગામ / શહેર *:", placeholder="દા.ત. સુરત / પાલ / કામરેજ"
        )
        p_ph = st.text_input("સંપર્ક મોબાઈલ:", value=cur_user[3] or "")
        p_desc = st.text_area(
            "ટોટલ ડિસ્ક્રિપ્શન (માપ, દસ્તાવેજ, સર્વે/મોડેલ, સુવિધા અને પૂર્ણ"
            " વિગત):",
            height=190,
            placeholder=(
                "અહીં પૂર્ણ વિગત લખો...\n• માપ / વીઘા / ચો.વાર / મોડેલ\n•"
                " દસ્તાવેજ / ટાઈટલ / પેપર સ્થિતિ\n• રોડ / લોકેશન / અન્ય ખાસિયત"
            ),
        )
        p_img = st.file_uploader("ફોટો અપલોડ કરો:", type=["jpg", "jpeg", "png"])
        if st.form_submit_button(
            "✅ RAMAVAT_BAZAR માં પોસ્ટ કરો", use_container_width=True
        ):
          if p_title.strip() and p_price > 0:
            blob = p_img.read() if p_img else None
            fname = p_img.name if p_img else ""
            add_listing(
                cur_user[0],
                cur_user[2],
                p_ph,
                p_cat,
                p_title,
                p_price,
                p_loc,
                p_deal,
                p_desc,
                blob,
                fname,
            )
            st.success("તમારી પોસ્ટ RAMAVAT_BAZAR માં ઉમેરાઈ ગઈ!")
            st.rerun()
          else:
            st.error("શીર્ષક અને કિંમત લખો.")

  with tab_account:
    st.markdown("### 👤 લોગિન એકાઉન્ટ & બેકઅપ")
    if cur_user:
      st.success(
          f"લોગિન થયેલ છે: **{cur_user[2]}** (@{cur_user[1]}) • Role:"
          f" `{cur_user[4]}`"
      )
      if st.button("🚪 Logout", use_container_width=True):
        st.session_state.rb_user = None
        st.rerun()
    else:
      auth_mode = st.radio(
          "પસંદ કરો:", ["Login", "નવું એકાઉન્ટ બનાવો (Sign Up)"], horizontal=True
      )
      if auth_mode == "Login":
        with st.form("login_form"):
          l_u = st.text_input("યુઝરનેમ:", placeholder="admin")
          l_p = st.text_input("પાસવર્ડ:", type="password", placeholder="1234")
          if st.form_submit_button("🔐 Login", use_container_width=True):
            u_row = login_user(l_u, l_p)
            if u_row:
              st.session_state.rb_user = u_row
              st.success(f"સ્વાગત છે, {u_row[2]}!")
              st.rerun()
            else:
              st.error("યુઝરનેમ અથવા પાસવર્ડ ખોટો છે.")
      else:
        with st.form("signup_form", clear_on_submit=True):
          s_fn = st.text_input("પૂરું નામ *:")
          s_u = st.text_input("યુઝરનેમ (અંગ્રેજીમાં) *:")
          s_ph = st.text_input("મોબાઈલ નંબર:")
          s_p = st.text_input("પાસવર્ડ *:", type="password")
          if st.form_submit_button(
              "📝 એકાઉન્ટ બનાવો", use_container_width=True
          ):
            ok, msg = register_user(s_u, s_fn, s_ph, s_p)
            if ok:
              st.success(msg)
            else:
              st.error(msg)

    st.divider()
    st.markdown("#### ☁️ RAMAVAT_BAZAR બેકઅપ & રિસ્ટોર (CSV)")
    st.download_button(
        label="📥 બજારની બધી પોસ્ટ (CSV) ડાઉનલોડ કરો",
        data=generate_bazar_csv(),
        file_name="RAMAVAT_BAZAR_BACKUP.csv",
        mime="text/csv",
        use_container_width=True,
    )
    up_bz = st.file_uploader(
        "બજાર CSV બેકઅપ અપલોડ કરીને રિસ્ટોર કરો:", type=["csv"], key="bz_rest"
    )
    if up_bz and st.button("✅ બજાર પોસ્ટ રિસ્ટોર કરો", use_container_width=True):
      c_bz = restore_bazar_csv(up_bz.read())
      st.success(f"{c_bz} પોસ્ટ રિસ્ટોર થઈ ગઈ!")
      st.rerun()
