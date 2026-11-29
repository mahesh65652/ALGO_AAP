import io
import sqlite3
import urllib.parse
from fpdf import FPDF
import streamlit as st

# ── PAGE CONFIG ────────────────────────────────────────────────────
st.set_page_config(
    page_title="RAMAVAT HOME CARE",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── COLORFUL 3D THEME CSS ──────────────────────────────────────────
st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at 12% 10%, #1e1b4b 0%, #0f172a 48%, #060b14 100%) !important;
        color: #ffffff !important;
    }
    h1, h2, h3, h4, h5, h6, span, label, p, .stMarkdown {
        color: #ffffff !important;
    }

    /* Bold & Colorful Tenant Names */
    .tenant-name-hero {
        font-size: 27px !important;
        font-weight: 950 !important;
        background: linear-gradient(90deg, #38bdf8, #4ade80, #f472b6, #facc15);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 0.5px;
        display: inline-block;
    }
    .tenant-name-list {
        font-size: 16.5px !important;
        font-weight: 900 !important;
        background: linear-gradient(90deg, #67e8f9, #f472b6, #fde047);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 0.3px;
    }

    /* 3D Hero Header */
    .hero-3d {
        background: linear-gradient(135deg, rgba(14, 165, 233, 0.24), rgba(139, 92, 246, 0.24), rgba(16, 185, 129, 0.18));
        border: 1px solid rgba(125, 211, 252, 0.45);
        border-radius: 22px;
        padding: 24px 28px;
        margin-bottom: 22px;
        box-shadow:
            0 20px 38px -12px rgba(0, 0, 0, 0.72),
            0 0 28px rgba(56, 189, 248, 0.2),
            inset 0 1px 0 rgba(255, 255, 255, 0.22);
    }
    .main-title {
        background: linear-gradient(90deg, #38bdf8, #34d399, #f472b6, #facc15);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 34px;
        font-weight: 900;
        text-align: center;
        margin-bottom: 5px;
        letter-spacing: 1px;
    }
    .sub-title {
        color: #e2e8f0 !important;
        font-size: 14.5px;
        text-align: center;
        margin-bottom: 0px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e1b4b 0%, #0f172a 55%, #090d16 100%) !important;
        border-right: 1px solid rgba(167, 139, 250, 0.28);
    }

    /* Inputs */
    .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
        color: #ffffff !important;
        background: linear-gradient(145deg, #0b1324, #172542) !important;
        border: 1px solid rgba(99, 102, 241, 0.45) !important;
        border-radius: 12px !important;
    }

    /* Cards */
    .card-cyan {
        background: linear-gradient(145deg, rgba(14, 116, 144, 0.35), rgba(15, 23, 42, 0.94));
        border: 1px solid rgba(34, 211, 238, 0.45);
        border-left: 6px solid #22d3ee;
        padding: 18px 22px;
        border-radius: 18px;
        margin-bottom: 16px;
        box-shadow: 0 14px 28px -8px rgba(0, 0, 0, 0.65);
    }
    .card-purple {
        background: linear-gradient(145deg, rgba(109, 40, 217, 0.32), rgba(15, 23, 42, 0.94));
        border: 1px solid rgba(192, 132, 252, 0.45);
        border-left: 6px solid #c084fc;
        padding: 18px 22px;
        border-radius: 18px;
        margin-bottom: 16px;
        box-shadow: 0 14px 28px -8px rgba(0, 0, 0, 0.65);
    }

    /* Colorful Metric Cards */
    div[data-testid="stMetric"] {
        border-radius: 16px;
        padding: 12px 14px;
        box-shadow: 0 12px 22px -6px rgba(0, 0, 0, 0.6), inset 0 1px 0 rgba(255,255,255,0.18);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    div[data-testid="column"]:nth-of-type(1) div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #0284c7, #0c4a6e);
    }
    div[data-testid="column"]:nth-of-type(2) div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #7c3aed, #3b0764);
    }
    div[data-testid="column"]:nth-of-type(3) div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #059669, #064e3b);
    }
    div[data-testid="column"]:nth-of-type(4) div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #d97706, #78350f);
    }
    div[data-testid="column"]:nth-of-type(5) div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #db2777, #831843);
    }
    div[data-testid="column"]:nth-of-type(6) div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #4f46e5, #1e1b4b);
    }

    /* Buttons */
    .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
        background: linear-gradient(145deg, #6366f1, #0284c7) !important;
        color: #ffffff !important;
        border: 1px solid rgba(165, 243, 252, 0.45) !important;
        border-radius: 12px !important;
        font-weight: 800 !important;
        box-shadow: 0 7px 16px rgba(79, 70, 229, 0.4) !important;
    }

    /* WhatsApp Button */
    .wa-btn-3d {
        background: linear-gradient(145deg, #22c55e, #15803d);
        color: #ffffff;
        padding: 11px 16px;
        border: 1px solid rgba(187, 247, 208, 0.5);
        border-radius: 12px;
        font-weight: 900;
        cursor: pointer;
        width: 100%;
        margin-top: 8px;
        margin-bottom: 6px;
        box-shadow: 0 8px 18px rgba(21, 128, 61, 0.45);
    }

    /* Tabs */
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px 12px 6px 6px;
        padding: 10px 18px;
        background: linear-gradient(145deg, #1e293b, #0f172a);
        border: 1px solid rgba(148, 163, 184, 0.25);
        color: #e2e8f0 !important;
        font-weight: 800;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(145deg, #ec4899, #8b5cf6) !important;
        color: #ffffff !important;
        border-color: rgba(251, 207, 232, 0.55) !important;
    }

    div[data-testid="stExpander"] {
        background: linear-gradient(145deg, rgba(30, 41, 59, 0.82), rgba(15, 23, 42, 0.92));
        border: 1px solid rgba(129, 140, 248, 0.3);
        border-radius: 14px;
        margin-bottom: 10px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# ── DATABASE SETUP ─────────────────────────────────────────────────
DB_FILE = "ramavat_home_care_final.db"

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


def get_conn():
  conn = sqlite3.connect(DB_FILE)
  conn.execute("PRAGMA foreign_keys = ON;")
  return conn


def init_db():
  with get_conn() as conn:
    c = conn.cursor()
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


init_db()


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


def get_tenants(search_q=""):
  with get_conn() as conn:
    c = conn.cursor()
    like_q = f"%{search_q}%"
    c.execute(
        """
            SELECT id, tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes
            FROM tenants
            WHERE tenant_name LIKE ? OR unit_no LIKE ? OR phone LIKE ?
            ORDER BY id ASC
        """,
        (like_q, like_q, like_q),
    )
    return c.fetchall()


def get_12_month_ledger(tenant_id, ledger_year):
  seed_12_months(tenant_id, ledger_year)
  with get_conn() as conn:
    c = conn.cursor()
    c.execute(
        """
            SELECT id, month_num, rent_paid, light_bill, water_bill, paid_date, status
            FROM rent_ledger
            WHERE tenant_id = ? AND ledger_year = ?
            ORDER BY month_num ASC
        """,
        (int(tenant_id), int(ledger_year)),
    )
    return c.fetchall()


def update_month_entry(
    ledger_id, rent_paid, light_bill, water_bill, paid_date, status
):
  with get_conn() as conn:
    c = conn.cursor()
    c.execute(
        """
            UPDATE rent_ledger
            SET rent_paid = ?, light_bill = ?, water_bill = ?, paid_date = ?, status = ?
            WHERE id = ?
        """,
        (
            float(rent_paid or 0),
            float(light_bill or 0),
            float(water_bill or 0),
            str(paid_date or "").strip(),
            str(status or "બાકી"),
            int(ledger_id),
        ),
    )


def update_tenant_details(
    tenant_id, tenant_name, phone, unit_no, monthly_rent, deposit_amount, notes
):
  with get_conn() as conn:
    c = conn.cursor()
    c.execute(
        """
            UPDATE tenants
            SET tenant_name = ?, phone = ?, unit_no = ?, monthly_rent = ?, deposit_amount = ?, notes = ?
            WHERE id = ?
        """,
        (
            str(tenant_name).strip(),
            str(phone or "").strip(),
            str(unit_no).strip(),
            float(monthly_rent or 0),
            float(deposit_amount or 0),
            str(notes or "").strip(),
            int(tenant_id),
        ),
    )


def delete_tenant_permanent(tenant_id):
  with get_conn() as conn:
    c = conn.cursor()
    c.execute("DELETE FROM tenant_documents WHERE tenant_id = ?", (int(tenant_id),))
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


def delete_tenant_document(doc_id):
  with get_conn() as conn:
    c = conn.cursor()
    c.execute("DELETE FROM tenant_documents WHERE id = ?", (int(doc_id),))


def build_whatsapp_url(phone, message):
  clean_phone = "".join(ch for ch in str(phone or "") if ch.isdigit())
  if len(clean_phone) == 10:
    clean_phone = "91" + clean_phone
  encoded_msg = urllib.parse.quote(message)
  if clean_phone:
    return f"https://api.whatsapp.com/send?phone={clean_phone}&text={encoded_msg}"
  return f"https://api.whatsapp.com/send?text={encoded_msg}"


def safe_ascii(text):
  return str(text or "").encode("ascii", "ignore").decode("ascii").strip()


def generate_12m_settlement_pdf(
    tenant_name,
    phone,
    unit_no,
    rent_year,
    monthly_rent,
    deposit_amount,
    ledger_rows,
):
  pdf = FPDF()
  pdf.set_auto_page_break(auto=True, margin=12)
  pdf.add_page()

  pdf.set_fill_color(30, 27, 75)
  pdf.set_text_color(255, 255, 255)
  pdf.set_font("Helvetica", "B", 15)
  pdf.cell(
      0,
      11,
      "RAMAVAT HOME CARE - 12 MONTH FINAL SETTLEMENT",
      ln=True,
      align="C",
      fill=True,
  )
  pdf.ln(4)

  t_name_clean = safe_ascii(tenant_name) or "Tenant"
  t_unit_clean = safe_ascii(unit_no) or "-"
  t_phone_clean = safe_ascii(phone) or "-"

  pdf.set_text_color(15, 23, 42)
  pdf.set_font("Helvetica", "B", 11)
  pdf.cell(
      0, 7, f"Tenant: {t_name_clean}   |   Room/Unit: {t_unit_clean}", ln=True
  )
  pdf.set_font("Helvetica", "", 10)
  pdf.cell(
      0,
      7,
      f"Phone: {t_phone_clean}   |   Year: {rent_year}   |   Monthly Rent:"
      f" Rs.{monthly_rent:,.0f}",
      ln=True,
  )
  pdf.cell(0, 7, f"Security Deposit: Rs.{deposit_amount:,.0f}", ln=True)
  pdf.ln(3)

  eng_months = {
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

  pdf.set_fill_color(79, 70, 229)
  pdf.set_text_color(255, 255, 255)
  pdf.set_font("Helvetica", "B", 9)
  col_w = [34, 24, 24, 24, 26, 26, 32]
  headers = [
      "Month",
      "Rent (Rs)",
      "Light (Rs)",
      "Water (Rs)",
      "Total (Rs)",
      "Date",
      "Status",
  ]
  for w, h in zip(col_w, headers):
    pdf.cell(w, 8, h, border=1, align="C", fill=True)
  pdf.ln()

  pdf.set_text_color(0, 0, 0)
  pdf.set_font("Helvetica", "", 9)
  tot_rent = tot_light = tot_water = 0.0

  for _, m_num, r_paid, l_bill, w_bill, p_date, status in ledger_rows:
    m_sum = r_paid + l_bill + w_bill
    tot_rent += r_paid
    tot_light += l_bill
    tot_water += w_bill

    st_label = (
        "Paid"
        if status == "ભરેલ"
        else ("Partial" if status == "અંશતઃ ભરેલ" else "Pending")
    )
    dt_clean = safe_ascii(p_date) or "-"
    row_vals = [
        f"{m_num}. {eng_months.get(m_num, '')}",
        f"{r_paid:,.0f}",
        f"{l_bill:,.0f}",
        f"{w_bill:,.0f}",
        f"{m_sum:,.0f}",
        dt_clean,
        st_label,
    ]
    for w, val in zip(col_w, row_vals):
      pdf.cell(w, 7, str(val), border=1, align="C")
    pdf.ln()

  grand_total = tot_rent + tot_light + tot_water
  pdf.ln(4)

  pdf.set_font("Helvetica", "B", 10)
  pdf.cell(0, 7, f"12-Month Total Rent Paid: Rs.{tot_rent:,.0f}", ln=True)
  pdf.cell(0, 7, f"12-Month Total Light Bill: Rs.{tot_light:,.0f}", ln=True)
  pdf.cell(0, 7, f"12-Month Total Water Bill: Rs.{tot_water:,.0f}", ln=True)
  pdf.cell(0, 8, f"GRAND TOTAL COLLECTED: Rs.{grand_total:,.0f}", ln=True)
  pdf.cell(
      0,
      8,
      f"Deposit Amount: Rs.{deposit_amount:,.0f} (Final Settlement Copy)",
      ln=True,
  )

  out = pdf.output(dest="S")
  if isinstance(out, str):
    return out.encode("latin-1", errors="replace")
  return bytes(out)


# ── SIDEBAR ────────────────────────────────────────────────────────
with st.sidebar:
  st.markdown("## 🏠 RAMAVAT HOME CARE")
  st.caption("એકવાર એડ • 12 મહિનાનો હિસાબ • PDF અને રસીદ")
  st.divider()

  st.markdown("### 📋 કાયમી ભાડુઆતોની યાદી:")
  sidebar_tenants = get_tenants()
  if not sidebar_tenants:
    st.caption("હજુ કોઈ ભાડુઆત નોંધાયેલ નથી.")
  else:
    for idx, t in enumerate(sidebar_tenants, start=1):
      st.markdown(
          f"""
                <div style="margin-bottom:8px;">
                    {idx}. <span class="tenant-name-list">{t[1]}</span>
                    <span style="color:#e2e8f0;"> — રૂમ: <b>{t[3]}</b> (₹{t[4]:,.0f})</span>
                </div>
                """,
          unsafe_allow_html=True,
      )

  st.divider()
  st.markdown("### 📌 સરળ નિયમ:")
  st.markdown("• ભાડુઆત **એક જ વાર** એડ કરવાના.")
  st.markdown("• 12 મહિનાનો હિસાબ બેકગ્રાઉન્ડમાં સચવાયેલો રહેશે.")
  st.markdown("• છૂટો થાય ત્યારે 12 મહિનાની PDF કાઢી આપો.")

# ── HEADER ─────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-3d">
        <div class="main-title">✨ RAMAVAT HOME CARE ✨</div>
        <div class="sub-title">કાયમી ભાડુઆત યાદી • 12 મહિનાનો બેકગ્રાઉન્ડ હિસાબ • ઓટોમેટિક સરવાળો • ડોક્યુમેન્ટ્સ • PDF સેટલમેન્ટ • WhatsApp રસીદ</div>
    </div>
""",
    unsafe_allow_html=True,
)

# ── TABS ───────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([
    "👥 ભાડુઆતોની યાદી અને 12 મહિનાનો હિસાબ",
    "🪪 ડોક્યુમેન્ટ્સ (ID / ફાઈલો)",
    "🧾 માસિક રસીદ મોકલો",
])

# ── TAB 1 ──────────────────────────────────────────────────────────
with tab1:
  with st.expander(
      "➕ નવા ભાડુઆત ઉમેરો (ફક્ત એક જ વાર — ડિલીટ ન કરો ત્યાં સુધી કાયમી"
      " રહેશે)"
  ):
    with st.form("add_tenant_form", clear_on_submit=True):
      c1, c2, c3 = st.columns(3)
      with c1:
        t_name = st.text_input("ભાડુઆતનું પૂરું નામ:")
        t_phone = st.text_input("મોબાઈલ નંબર:")
      with c2:
        t_unit = st.text_input("મકાન / રૂમ નંબર:")
        t_start = st.text_input("શરૂઆતની તારીખ (દા.ત. 01/01/2026):")
      with c3:
        t_rent = st.number_input(
            "મહિનાનું નક્કી ભાડું (₹):", min_value=0.0, step=100.0
        )
        t_deposit = st.number_input(
            "ડિપોઝીટ રકમ (₹):", min_value=0.0, step=500.0
        )

      t_notes = st.text_input("નોંધ (લાઈટ/પાણી/ડિપોઝીટ વિગત):")

      if st.form_submit_button(
          "✅ કાયમી યાદીમાં ઉમેરો (12 મહિના તૈયાર થશે)", use_container_width=True
      ):
        if t_name.strip() and t_unit.strip():
          try:
            add_tenant_once(
                t_name, t_phone, t_unit, t_rent, t_deposit, t_start, t_notes
            )
            st.success(
                f"'{t_name.strip()}' ({t_unit.strip()}) કાયમી યાદીમાં ઉમેરાઈ"
                " ગયા છે!"
            )
            st.rerun()
          except sqlite3.Error as e:
            st.error(f"ડેટાબેઝમાં ભૂલ આવી: {e}")
        else:
          st.error("કૃપા કરીને ભાડુઆતનું નામ અને મકાન/રૂમ નંબર લખો.")

  st.divider()

  f1, f2, f3 = st.columns([1, 1, 2])
  with f1:
    selected_year = st.selectbox(
        "📅 હિસાબનું વર્ષ:", [2025, 2026, 2027, 2028], index=1
    )
  with f2:
    search_tenant = st.text_input("🔍 નામ / રૂમ / મોબાઈલ શોધો:", "")

  all_tenants = get_tenants()
  if all_tenants:
    all_dep_sum = sum(t[5] for t in all_tenants)
    all_rent_sum = 0.0
    all_light_sum = 0.0
    all_water_sum = 0.0

    for item in all_tenants:
      l_items = get_12_month_ledger(item[0], selected_year)
      all_rent_sum += sum(r[2] for r in l_items)
      all_light_sum += sum(r[3] for r in l_items)
      all_water_sum += sum(r[4] for r in l_items)

    all_grand_sum = all_rent_sum + all_light_sum + all_water_sum

    st.markdown(f"### 📊 બધા ભાડુઆતોનો કુલ સરવાળો ({selected_year})")
    g1, g2, g3, g4, g5, g6 = st.columns(6)
    g1.metric("👥 કુલ ભાડુઆત", f"{len(all_tenants)}")
    g2.metric("🔒 કુલ ડિપોઝીટ", f"₹ {all_dep_sum:,.0f}")
    g3.metric("🏠 કુલ ભાડું", f"₹ {all_rent_sum:,.0f}")
    g4.metric("💡 કુલ લાઈટ", f"₹ {all_light_sum:,.0f}")
    g5.metric("💧 કુલ પાણી", f"₹ {all_water_sum:,.0f}")
    g6.metric("💰 કુલ જમા", f"₹ {all_grand_sum:,.0f}")
    st.divider()

  filtered_tenants = get_tenants(search_q=search_tenant)

  if not filtered_tenants:
    st.info("હાલમાં કોઈ ભાડુઆત નોંધાયેલ નથી. ઉપરથી નવા ભાડુઆત ઉમેરો.")
  else:
    tenant_map = {f"{t[1]} — રૂમ/મકાન: {t[3]}": t for t in filtered_tenants}
    with f3:
      selected_label = st.selectbox(
          "👤 ભાડુઆત પસંદ કરો:", list(tenant_map.keys())
      )

    t_row = tenant_map[selected_label]
    t_id, t_name, t_phone, t_unit, t_rent, t_deposit, t_start, t_notes = t_row

    st.markdown(
        f"""
        <div class="card-cyan">
            <div>👤 <span class="tenant-name-hero">{t_name}</span> &nbsp;|&nbsp; <span style="font-size:18px; font-weight:800; color:#fde047;">🏡 મકાન/રૂમ: {t_unit}</span></div>
            <p style="margin:6px 0 4px 0;"><b>📞 મોબાઈલ:</b> {t_phone or "—"} &nbsp;|&nbsp; <b>🗓️ શરૂઆત:</b> {t_start or "—"} &nbsp;|&nbsp; <b>📅 વર્ષ:</b> {selected_year}</p>
            <p style="margin:4px 0; color:#6ee7b7; font-size:16px;"><b>માસિક ભાડું:</b> ₹ {t_rent:,.0f} &nbsp;|&nbsp; <b>ડિપોઝીટ:</b> ₹ {t_deposit:,.0f}</p>
            <p style="margin:6px 0 0 0; color:#e2e8f0;"><b>નોંધ:</b> {t_notes or "—"}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("✏️ ભાડુઆતની વિગત / ડિપોઝીટ / માસિક ભાડું બદલો"):
      with st.form(f"upd_tenant_{t_id}"):
        u1, u2, u3 = st.columns(3)
        with u1:
          upd_name = st.text_input("નામ:", value=t_name)
          upd_phone = st.text_input("મોબાઈલ:", value=t_phone or "")
        with u2:
          upd_unit = st.text_input("મકાન/રૂમ નંબર:", value=t_unit)
          upd_rent = st.number_input(
              "માસિક ભાડું (₹):", value=float(t_rent), step=100.0
          )
        with u3:
          upd_dep = st.number_input(
              "ડિપોઝીટ રકમ (₹):", value=float(t_deposit), step=500.0
          )
          upd_notes = st.text_input("નોંધ:", value=t_notes or "")

        if st.form_submit_button("💾 વિગત અપડેટ કરો", use_container_width=True):
          update_tenant_details(
              t_id, upd_name, upd_phone, upd_unit, upd_rent, upd_dep, upd_notes
          )
          st.success("વિગતો અપડેટ થઈ ગઈ!")
          st.rerun()

    ledger_rows = get_12_month_ledger(t_id, selected_year)
    total_rent_paid = sum(r[2] for r in ledger_rows)
    total_light = sum(r[3] for r in ledger_rows)
    total_water = sum(r[4] for r in ledger_rows)
    grand_total = total_rent_paid + total_light + total_water

    st.markdown(
        f'### 📈 <span class="tenant-name-list">{t_name}</span> નો'
        f" {selected_year} વાર્ષિક સરવાળો (12 મહિના)",
        unsafe_allow_html=True,
    )
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("🔒 ડિપોઝીટ", f"₹ {t_deposit:,.0f}")
    m2.metric("🏠 કુલ ભરેલ ભાડું", f"₹ {total_rent_paid:,.0f}")
    m3.metric("💡 કુલ લાઈટ બિલ", f"₹ {total_light:,.0f}")
    m4.metric("💧 કુલ પાણી બિલ", f"₹ {total_water:,.0f}")
    m5.metric("📊 કુલ જમા", f"₹ {grand_total:,.0f}")

    # 12-Month Final Settlement PDF Download Button
    try:
      pdf_bytes = generate_12m_settlement_pdf(
          tenant_name=t_name,
          phone=t_phone,
          unit_no=t_unit,
          rent_year=selected_year,
          monthly_rent=t_rent,
          deposit_amount=t_deposit,
          ledger_rows=ledger_rows,
      )
      st.download_button(
          label=(
              "📄 ભાડુઆત છૂટો થાય ત્યારે આપવા માટે 12 મહિનાનો ટોટલ હિસાબ PDF"
              " ડાઉનલોડ કરો"
          ),
          data=pdf_bytes,
          file_name=f"RAMAVAT_HOME_CARE_{t_unit}_{selected_year}_12M.pdf",
          mime="application/pdf",
          use_container_width=True,
      )
    except Exception:
      st.caption(
          "PDF ડાઉનલોડ માટે `pip install fpdf2` ઇન્સ્ટોલ કરેલ હોવું જરૂરી છે."
      )

    st.markdown(f"### 📅 {selected_year} ના 12 મહિનાનો હિસાબ (બેકગ્રાઉન્ડમાં સચવાયેલ)")

    for l_id, m_num, r_paid, l_bill, w_bill, p_date, status in ledger_rows:
      month_name = GUJARATI_MONTHS[m_num]
      month_sum = r_paid + l_bill + w_bill
      badge = (
          "✅ ભરેલ"
          if status == "ભરેલ"
          else ("🌓 અંશતઃ" if status == "અંશતઃ ભરેલ" else "⏳ બાકી")
      )

      with st.expander(
          f"{m_num}. {month_name} {selected_year} — {badge} | ભાડું:"
          f" ₹{r_paid:,.0f} | લાઈટ: ₹{l_bill:,.0f} | પાણી: ₹{w_bill:,.0f} |"
          f" કુલ: ₹{month_sum:,.0f}"
      ):
        with st.form(f"m_form_{l_id}"):
          fc1, fc2, fc3 = st.columns(3)
          with fc1:
            in_rent = st.number_input(
                "મકાન ભાડું (₹):",
                value=float(r_paid if r_paid > 0 else t_rent),
                step=100.0,
                key=f"r_{l_id}",
            )
            st_opts = ["બાકી", "ભરેલ", "અંશતઃ ભરેલ"]
            in_status = st.selectbox(
                "સ્થિતિ:",
                st_opts,
                index=st_opts.index(status) if status in st_opts else 0,
                key=f"s_{l_id}",
            )
          with fc2:
            in_light = st.number_input(
                "લાઈટ બિલ (₹):",
                value=float(l_bill),
                step=50.0,
                key=f"l_{l_id}",
            )
            in_date = st.text_input(
                "ભરેલ તારીખ:", value=p_date or "", key=f"d_{l_id}"
            )
          with fc3:
            in_water = st.number_input(
                "પાણી બિલ (₹):",
                value=float(w_bill),
                step=50.0,
                key=f"w_{l_id}",
            )

          if st.form_submit_button(
              f"💾 {month_name} નો હિસાબ સાચવો", use_container_width=True
          ):
            update_month_entry(
                l_id, in_rent, in_light, in_water, in_date, in_status
            )
            st.success(f"{month_name} નો હિસાબ સાચવાઈ ગયો!")
            st.rerun()

    with st.expander("🗑️ આ ભાડુઆતને કાયમ માટે ડિલીટ કરો"):
      st.warning(
          "નોંધ: આ બટન દબાવશો તો જ ભાડુઆત અને તેનો 12 મહિનાનો રેકોર્ડ ડિલીટ"
          " થશે."
      )
      if st.button("🗑️ કાયમ માટે ડિલીટ કરો", key=f"del_t_{t_id}"):
        delete_tenant_permanent(t_id)
        st.success("ભાડુઆત ડિલીટ થઈ ગયા!")
        st.rerun()

# ── TAB 2 ──────────────────────────────────────────────────────────
with tab2:
  st.subheader("🪪 ભાડુઆતે આપેલ ડોક્યુમેન્ટ્સ (ID પ્રૂફ, લાયસન્સ, કરાર વિગેરે)")

  all_tenants_doc = get_tenants()
  if not all_tenants_doc:
    st.info("પહેલા 'ભાડુઆતોની યાદી અને 12 મહિનાનો હિસાબ' ટેબમાં ભાડુઆત ઉમેરો.")
  else:
    doc_t_map = {f"{t[1]} — રૂમ/મકાન: {t[3]}": t for t in all_tenants_doc}
    doc_sel_label = st.selectbox(
        "👤 ભાડુઆત પસંદ કરો:", list(doc_t_map.keys()), key="doc_t_sel"
    )
    dt_row = doc_t_map[doc_sel_label]
    dt_id, dt_name, _, dt_unit, *_ = dt_row

    with st.form(f"upload_doc_form_{dt_id}", clear_on_submit=True):
      d_col1, d_col2 = st.columns(2)
      with d_col1:
        doc_type = st.selectbox(
            "ડોક્યુમેન્ટનો પ્રકાર:",
            [
                "આધાર કાર્ડ / સરકારી ID પ્રૂફ",
                "ચૂંટણી કાર્ડ / PAN / અન્ય ID",
                "ડ્રાઇવિંગ લાયસન્સ / પાસપોર્ટ",
                "ભાડા કરાર / અન્ય ડોક્યુમેન્ટ",
            ],
        )
      with d_col2:
        uploaded_doc = st.file_uploader(
            "📎 ફાઈલ અપલોડ કરો (JPG, PNG, PDF):",
            type=["jpg", "jpeg", "png", "pdf"],
        )

      if st.form_submit_button("💾 ડોક્યુમેન્ટ સાચવો", use_container_width=True):
        if uploaded_doc is not None:
          add_tenant_document(
              tenant_id=dt_id,
              doc_type=doc_type,
              file_name=uploaded_doc.name,
              mime_type=uploaded_doc.type or "application/octet-stream",
              file_blob=uploaded_doc.read(),
          )
          st.success(
              f"'{dt_name}' ({dt_unit}) માટે '{doc_type}' સફળતાપૂર્વક સેવ થઈ"
              " ગયું!"
          )
          st.rerun()
        else:
          st.error("કૃપા કરીને ડોક્યુમેન્ટ ફાઈલ પસંદ કરો.")

    st.divider()
    st.markdown(
        f'### 📂 <span class="tenant-name-list">{dt_name}</span> ({dt_unit})'
        " ના સાચવેલ ડોક્યુમેન્ટ્સ",
        unsafe_allow_html=True,
    )

    docs_list = get_tenant_documents(dt_id)
    if not docs_list:
      st.info("આ ભાડુઆત માટે હજુ સુધી કોઈ ડોક્યુમેન્ટ સાચવેલ નથી.")
    else:
      for doc_id, d_type, f_name, m_type, f_blob, up_at in docs_list:
        st.markdown(
            f"""
            <div class="card-purple">
                <h4 style="color:#e9d5ff; margin-bottom:4px;">📄 {d_type}</h4>
                <p style="margin:2px 0; color:#e2e8f0;"><b>ફાઈલ:</b> {f_name} &nbsp;|&nbsp; <b>તારીખ:</b> {up_at}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if "image" in (m_type or "").lower() or f_name.lower().endswith((
            ".jpg",
            ".jpeg",
            ".png",
        )):
          st.image(f_blob, caption=f"{d_type} - {f_name}", width=360)

        b_col1, b_col2 = st.columns([2, 1])
        with b_col1:
          st.download_button(
              label="📥 ડોક્યુમેન્ટ ડાઉનલોડ કરો",
              data=f_blob,
              file_name=f_name,
              mime=m_type or "application/octet-stream",
              key=f"dl_doc_{doc_id}",
          )
        with b_col2:
          if st.button("🗑️ ડિલીટ કરો", key=f"del_doc_{doc_id}"):
            delete_tenant_document(doc_id)
            st.success("ડોક્યુમેન્ટ ડિલીટ થઈ ગયું!")
            st.rerun()
        st.divider()

# ── TAB 3 ──────────────────────────────────────────────────────────
with tab3:
  st.subheader("🧾 દર મહિને ભાડાની રસીદ મેસેજ મોકલો")

  all_tenants_rec = get_tenants()
  if not all_tenants_rec:
    st.info("પહેલા 'ભાડુઆતોની યાદી અને 12 મહિનાનો હિસાબ' ટેબમાં ભાડુઆત ઉમેરો.")
  else:
    r_col1, r_col2, r_col3 = st.columns(3)
    with r_col1:
      r_tenant_map = {f"{t[1]} — રૂમ/મકાન: {t[3]}": t for t in all_tenants_rec}
      r_sel_label = st.selectbox(
          "👤 ભાડુઆત પસંદ કરો:", list(r_tenant_map.keys()), key="rec_t_sel"
      )
    with r_col2:
      r_year = st.selectbox(
          "📅 વર્ષ:", [2025, 2026, 2027, 2028], index=1, key="rec_y_sel"
      )
    with r_col3:
      r_month_num = st.selectbox(
          "🗓️ મહિનો:",
          list(GUJARATI_MONTHS.keys()),
          format_func=lambda m: GUJARATI_MONTHS[m],
          index=10,
      )

    rt_row = r_tenant_map[r_sel_label]
    rt_id, rt_name, rt_phone, rt_unit, rt_rent, rt_deposit, rt_start, rt_notes = (
        rt_row
    )
    r_ledger = {row[1]: row for row in get_12_month_ledger(rt_id, r_year)}
    m_row = r_ledger.get(r_month_num)

    r_paid = m_row[2] if m_row else 0.0
    l_bill = m_row[3] if m_row else 0.0
    w_bill = m_row[4] if m_row else 0.0
    p_date = m_row[5] if m_row else ""
    m_status = m_row[6] if m_row else "બાકી"
    m_total = r_paid + l_bill + w_bill
    month_guj = GUJARATI_MONTHS[r_month_num]

    receipt_text = (
        f"🧾 *RAMAVAT HOME CARE - માસિક રસીદ*\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"📅 મહિનો: *{month_guj} {r_year}*\n"
        f"👤 ભાડુઆત: *{rt_name}*\n"
        f"🏡 મકાન/રૂમ: *{rt_unit}*\n"
        f"📌 સ્થિતિ: *{m_status}*\n"
        f"🗓️ તારીખ: *{p_date or '—'}*\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🏠 મકાન ભાડું: ₹{r_paid:,.0f}\n"
        f"💡 લાઈટ બિલ: ₹{l_bill:,.0f}\n"
        f"💧 પાણી બિલ: ₹{w_bill:,.0f}\n"
        f"💰 *કુલ રકમ: ₹{m_total:,.0f}*\n"
        f"🔒 ડિપોઝીટ: ₹{rt_deposit:,.0f}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"આભાર — *RAMAVAT HOME CARE*"
    )

    st.markdown("### 📄 રસીદ મેસેજ પ્રીવ્યુ")
    custom_receipt = st.text_area(
        "જરૂર પડે તો મેસેજમાં ફેરફાર કરી શકો છો:",
        value=receipt_text,
        height=310,
    )

    wa_receipt_link = build_whatsapp_url(rt_phone, custom_receipt)
    st.markdown(
        f"""
        <a href="{wa_receipt_link}" target="_blank" style="text-decoration:none;">
            <button class="wa-btn-3d">
                🟢 WhatsApp પર રસીદ મેસેજ મોકલો
            </button>
        </a>
        """,
        unsafe_allow_html=True,
    )
