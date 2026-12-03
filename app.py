import datetime
import io
import sqlite3
import urllib.parse
from docx import Document
import streamlit as st

# ── PAGE CONFIG ────────────────────────────────────────────────────
st.set_page_config(
    page_title="RAMAVAT HOME CARE",
    page_icon="🏠",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── DAY-TO-DAY EXPENSES DARK EMERALD MOBILE THEME CSS ──────────────
st.markdown(
    """
    <style>
    .stApp {
        background-color: #111514 !important;
        color: #f1f5f9 !important;
        font-family: 'Segoe UI', Roboto, sans-serif;
    }
    h1, h2, h3, h4, h5, h6, p, span, label, div {
        color: #f1f5f9;
    }

    /* Top App Header Bar */
    .top-app-bar {
        background-color: #192220;
        padding: 14px 18px;
        border-radius: 12px 12px 0 0;
        border-bottom: 1px solid #263532;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 6px;
    }
    .app-bar-title {
        font-size: 21px;
        font-weight: 800;
        color: #ffffff !important;
        letter-spacing: 0.4px;
    }
    .app-bar-sub {
        font-size: 12px;
        color: #6ee7b7 !important;
        font-weight: 600;
    }

    /* Tabs Styled Like Mobile Top Navigation */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #192220;
        padding: 0px 8px;
        border-radius: 0 0 12px 12px;
        gap: 6px;
        border-bottom: 1px solid #263532;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #9ca3af !important;
        font-size: 13.5px !important;
        font-weight: 700 !important;
        padding: 11px 10px !important;
        border: none !important;
        border-bottom: 3px solid transparent !important;
    }
    .stTabs [aria-selected="true"] {
        color: #34d399 !important;
        border-bottom: 3px solid #34d399 !important;
        background-color: transparent !important;
    }

    /* Green Date / Month Navigator Banner */
    .month-banner {
        background-color: #1b4338;
        border: 1px solid #2d6a58;
        border-radius: 10px;
        padding: 12px 16px;
        margin: 10px 0 14px 0;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .date-box-outline {
        border: 2px solid #a7f3d0;
        border-radius: 8px;
        padding: 4px 12px;
        font-size: 22px;
        font-weight: 900;
        color: #ffffff !important;
        background-color: rgba(16, 185, 129, 0.15);
        display: inline-block;
        margin-right: 12px;
    }
    .month-title-text {
        font-size: 17px;
        font-weight: 800;
        color: #ffffff !important;
    }
    .month-sub-text {
        font-size: 13px;
        color: #a7f3d0 !important;
    }
    .pending-box {
        text-align: right;
    }
    .pending-label {
        font-size: 13px;
        color: #a7f3d0 !important;
    }
    .pending-val {
        font-size: 18px;
        font-weight: 800;
        color: #ffffff !important;
    }

    /* C/F Row */
    .cf-strip {
        display: flex;
        justify-content: space-between;
        padding: 6px 10px;
        font-size: 16px;
        font-weight: 800;
        color: #e2e8f0 !important;
    }

    /* Dark Section Bars */
    .section-header-bar {
        background-color: #1f2726;
        border-radius: 8px;
        padding: 12px 16px;
        margin-top: 10px;
        margin-bottom: 8px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-left: 4px solid #2d8a6e;
    }
    .section-header-title {
        font-size: 16.5px;
        font-weight: 800;
        color: #ffffff !important;
    }
    .section-header-amount {
        font-size: 16.5px;
        font-weight: 800;
        color: #34d399 !important;
    }
    .section-header-amount-due {
        font-size: 16.5px;
        font-weight: 800;
        color: #fbbf24 !important;
    }
    .helper-hint {
        color: #9ca3af !important;
        font-size: 13.5px;
        padding: 4px 12px 12px 12px;
        line-height: 1.5;
    }

    /* Rojmel Entry Card */
    .rojmel-card {
        background-color: #17201e;
        border: 1px solid #283834;
        border-left: 4px solid #34d399;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 8px;
    }
    .rojmel-date {
        color: #6ee7b7 !important;
        font-weight: 800;
        font-size: 14px;
    }
    .rojmel-total {
        color: #ffffff !important;
        font-weight: 900;
        font-size: 16px;
    }

    /* Mode Summary Chips */
    .mode-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 8px;
        margin-bottom: 12px;
    }
    .mode-chip {
        background-color: #182220;
        border: 1px solid #2a3e39;
        border-radius: 8px;
        padding: 8px 10px;
        text-align: center;
    }
    .mode-chip-lbl {
        font-size: 12px;
        color: #9ca3af !important;
    }
    .mode-chip-val {
        font-size: 15px;
        font-weight: 800;
        color: #6ee7b7 !important;
    }

    /* Inputs */
    .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
        background-color: #18201e !important;
        color: #ffffff !important;
        border: 1px solid #2d6a58 !important;
        border-radius: 10px !important;
    }

    /* Buttons */
    .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
        background-color: #1e5646 !important;
        color: #ffffff !important;
        border: 1px solid #34d399 !important;
        border-radius: 12px !important;
        font-weight: 800 !important;
    }
    .stButton > button:hover {
        background-color: #256d58 !important;
    }

    /* WhatsApp Button */
    .wa-btn {
        background-color: #16a34a;
        color: #ffffff !important;
        padding: 12px 16px;
        border: none;
        border-radius: 12px;
        font-weight: 800;
        width: 100%;
        cursor: pointer;
        font-size: 15px;
    }

    div[data-testid="stExpander"] {
        background-color: #161d1b !important;
        border: 1px solid #263532 !important;
        border-radius: 10px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── DATABASE SETUP ─────────────────────────────────────────────────
DB_FILE = "ramavat_home_care_docx.db"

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

GUJARATI_WEEKDAYS = {
    0: "સોમવાર",
    1: "મંગળવાર",
    2: "બુધવાર",
    3: "ગુરુવાર",
    4: "શુક્રવાર",
    5: "શનિવાર",
    6: "રવિવાર",
}


def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db():
    with get_conn() as conn:
        c = conn.cursor()
        c.execute(
            """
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
            """
        )
        c.execute(
            """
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
            """
        )
        c.execute(
            """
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
            """
        )
        # Ensure new columns exist if upgrading older DB
        existing_cols = [col[1] for col in c.execute("PRAGMA table_info(payment_history)").fetchall()]
        if "pending_after" not in existing_cols:
            c.execute("ALTER TABLE payment_history ADD COLUMN pending_after REAL NOT NULL DEFAULT 0")
        if "pay_mode" not in existing_cols:
            c.execute("ALTER TABLE payment_history ADD COLUMN pay_mode TEXT NOT NULL DEFAULT 'રોકડ'")

        c.execute(
            """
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
            """
        )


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


def add_tenant_once(tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes):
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


def record_payment_and_update_month(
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
    p_dt = str(paid_date or "").strip() or datetime.date.today().strftime("%d/%m/%Y")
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


def get_rojmel_entries(tenant_id, year_filter=None):
    with get_conn() as conn:
        c = conn.cursor()
        if year_filter and year_filter != "બધા વર્ષો":
            c.execute(
                """
                SELECT id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                FROM payment_history
                WHERE tenant_id = ? AND ledger_year = ?
                ORDER BY ledger_year ASC, month_num ASC, id ASC
                """,
                (int(tenant_id), int(year_filter)),
            )
        else:
            c.execute(
                """
                SELECT id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                FROM payment_history
                WHERE tenant_id = ?
                ORDER BY ledger_year ASC, month_num ASC, id ASC
                """,
                (int(tenant_id),),
            )
        return c.fetchall()


def delete_rojmel_entry(entry_id):
    with get_conn() as conn:
        c = conn.cursor()
        c.execute("DELETE FROM payment_history WHERE id = ?", (int(entry_id),))


def update_tenant_details(tenant_id, tenant_name, phone, unit_no, monthly_rent, deposit_amount, notes):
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
        c.execute("DELETE FROM payment_history WHERE tenant_id = ?", (int(tenant_id),))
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


def generate_single_receipt_docx(
    tenant_name, phone, unit_no, yr_v, m_v, p_dt, rp_v, lb_v, wb_v, tot_v, pend_v, mode_v, st_v, dep_v, rm_v
):
    doc = Document()
    doc.add_heading("RAMAVAT HOME CARE - RENT RECEIPT (રસીદ)", level=1)
    doc.add_paragraph(f"ભાડુઆત / Tenant: {tenant_name}   |   મકાન/રૂમ / Unit: {unit_no}")
    doc.add_paragraph(f"મોબાઈલ: {phone or '-'}   |   મહિનો / વર્ષ: {GUJARATI_MONTHS.get(m_v, '')} {yr_v}")
    doc.add_paragraph(f"ચુકવેલ તારીખ: {p_dt or '-'}   |   માધ્યમ: {mode_v}   |   સ્થિતિ: {st_v}")

    tbl = doc.add_table(rows=2, cols=5)
    tbl.style = "Table Grid"
    headers = ["મકાન ભાડું (₹)", "લાઈટ બિલ (₹)", "પાણી બિલ (₹)", "કુલ જમા (₹)", "બાકી રકમ (₹)"]
    vals = [f"{rp_v:,.0f}", f"{lb_v:,.0f}", f"{wb_v:,.0f}", f"{tot_v:,.0f}", f"{pend_v:,.0f}"]
    for i in range(5):
        tbl.rows[0].cells[i].text = headers[i]
        tbl.rows[1].cells[i].text = vals[i]

    doc.add_paragraph(f"\nડિપોઝીટ રકમ: ₹{dep_v:,.0f}")
    if rm_v:
        doc.add_paragraph(f"નોંધ: {rm_v}")
    doc.add_paragraph("\nઆભાર — RAMAVAT HOME CARE")

    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()


def generate_statement_docx(
    tenant_name, phone, unit_no, yr_label, monthly_rent, deposit_amount, rojmel_rows, ledger_12
):
    doc = Document()
    doc.add_heading(f"RAMAVAT HOME CARE - ACCOUNT STATEMENT ({yr_label})", level=1)
    doc.add_paragraph(
        f"ભાડુઆત / Tenant: {tenant_name}   |   મકાન/રૂમ / Unit: {unit_no}   |   મોબાઈલ: {phone or '-'}"
    )
    doc.add_paragraph(
        f"માસિક ભાડું: ₹{monthly_rent:,.0f}   |   ડિપોઝીટ: ₹{deposit_amount:,.0f}"
    )

    doc.add_heading("1. વર્ષ-ટુ-વર્ષ રોજમેળ સ્ટેટમેન્ટ", level=2)
    r_table = doc.add_table(rows=1, cols=8)
    r_table.style = "Table Grid"
    r_headers = ["તારીખ", "મહિનો/વર્ષ", "ભાડું", "લાઈટ", "પાણી", "કુલ જમા", "બાકી", "માધ્યમ/નોંધ"]
    for idx, h in enumerate(r_headers):
        r_table.rows[0].cells[idx].text = h

    rt_sum = 0.0
    for _, yr_v, m_v, p_dt, rp_v, lb_v, wb_v, tot_v, pend_v, mode_v, st_v, rm_v in rojmel_rows:
        rt_sum += tot_v
        cells = r_table.add_row().cells
        cells[0].text = p_dt
        cells[1].text = f"{GUJARATI_MONTHS.get(m_v, '')} {yr_v}"
        cells[2].text = f"₹{rp_v:,.0f}"
        cells[3].text = f"₹{lb_v:,.0f}"
        cells[4].text = f"₹{wb_v:,.0f}"
        cells[5].text = f"₹{tot_v:,.0f}"
        cells[6].text = f"₹{pend_v:,.0f}"
        cells[7].text = f"{mode_v} ({st_v}){(' - ' + rm_v) if rm_v else ''}"

    doc.add_paragraph(f"\nરોજમેળની કુલ જમા રકમ: ₹{rt_sum:,.0f}")
    doc.add_paragraph(f"ડિપોઝીટ રકમ: ₹{deposit_amount:,.0f}")

    if ledger_12:
        doc.add_heading("2. 12 મહિનાનો સારાંશ પત્રક", level=2)
        m_table = doc.add_table(rows=1, cols=6)
        m_table.style = "Table Grid"
        m_headers = ["મહિનો", "ભાડું (₹)", "લાઈટ (₹)", "પાણી (₹)", "કુલ (₹)", "સ્થિતિ"]
        for idx, h in enumerate(m_headers):
            m_table.rows[0].cells[idx].text = h

        for _, m_num, r_paid, l_bill, w_bill, _, status in ledger_12:
            m_sum = r_paid + l_bill + w_bill
            m_cells = m_table.add_row().cells
            m_cells[0].text = f"{m_num}. {GUJARATI_MONTHS.get(m_num, '')}"
            m_cells[1].text = f"{r_paid:,.0f}"
            m_cells[2].text = f"{l_bill:,.0f}"
            m_cells[3].text = f"{w_bill:,.0f}"
            m_cells[4].text = f"{m_sum:,.0f}"
            m_cells[5].text = status

    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()


# ── SESSION STATE ──────────────────────────────────────────────────
today = datetime.date.today()
if "cur_month" not in st.session_state:
    st.session_state.cur_month = today.month
if "cur_year" not in st.session_state:
    st.session_state.cur_year = today.year
if "show_add_box" not in st.session_state:
    st.session_state.show_add_box = False

# ── TOP APP BAR ────────────────────────────────────────────────────
st.markdown(
    """
    <div class="top-app-bar">
        <div>
            <div class="app-bar-title">🏠 RAMAVAT HOME CARE</div>
            <div class="app-bar-sub">કાયમી હિસાબ • વર્ષ-ટુ-વર્ષ રોજમેળ • રસીદ & સ્ટેટમેન્ટ</div>
        </div>
        <div style="font-size:19px;">🛡️📒</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── TOP NAVIGATION TABS ────────────────────────────────────────────
tab_monthly, tab_rojmel, tab_receipt_stmt = st.tabs(
    ["📅 માસિક હિસાબ", "📖 રોજમેળ (વર્ષ-ટુ-વર્ષ)", "🧾 રસીદ, સ્ટેટમેન્ટ & ID"]
)

all_tenants = get_tenants()

# ══════════════════════════════════════════════════════════════════
# TAB 1: માસિક હિસાબ (Photo Style + Rojmel Entry)
# ══════════════════════════════════════════════════════════════════
with tab_monthly:
    nav1, nav2, nav3 = st.columns([1, 5, 1])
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

    pending_amount_month = max(0.0, total_expected_month - sum(x[1][2] for x in paid_entries))

    with nav2:
        st.markdown(
            f"""
            <div class="month-banner">
                <div style="display:flex; align-items:center;">
                    <div class="date-box-outline">{today.day:02d}</div>
                    <div>
                        <div class="month-title-text">{month_guj_name}, {sel_y}</div>
                        <div class="month-sub-text">{weekday_guj} • કુલ ભાડુઆત: {len(all_tenants)}</div>
                    </div>
                </div>
                <div class="pending-box">
                    <div class="pending-label">બાકી ભાડું</div>
                    <div class="pending-val">₹{pending_amount_month:,.2f}</div>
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

    # ── SECTION 1: આવક ────────────────────────────────────────────
    st.markdown(
        f"""
        <div class="section-header-bar">
            <span class="section-header-title">આવક (ભરેલ ભાડું)</span>
            <span class="section-header-amount">₹{total_income_month:,.2f}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not paid_entries:
        st.markdown(
            '<div class="helper-hint">નવા ભાડુઆત ઉમેરવા નીચે \'+\' દબાવો અને ચુકવેલ રકમ નોંધવા નીચેથી ભાડુઆત ખોલો (દરેક નોંધ રોજમેળમાં કાયમ સચવાશે).</div>',
            unsafe_allow_html=True,
        )
    else:
        for t, m_rec, row_total in paid_entries:
            t_id, t_name, t_phone, t_unit, t_rent, t_dep, _, _ = t
            l_id, _, r_paid, l_bill, w_bill, p_date, status = m_rec
            with st.expander(f"✅ {t_name} (રૂમ: {t_unit}) — ₹{row_total:,.2f} | તા: {p_date or '-'}"):
                with st.form(f"edit_paid_{l_id}"):
                    c1, c2, c3 = st.columns(3)
                    in_r = c1.number_input("ભાડું (₹):", value=float(r_paid), step=100.0, key=f"pr_{l_id}")
                    in_l = c2.number_input("લાઈટ (₹):", value=float(l_bill), step=50.0, key=f"pl_{l_id}")
                    in_w = c3.number_input("પાણી (₹):", value=float(w_bill), step=50.0, key=f"pw_{l_id}")
                    c4, c5, c6 = st.columns(3)
                    in_d = c4.text_input("ચુકવેલ તારીખ:", value=p_date or today.strftime("%d/%m/%Y"), key=f"pd_{l_id}")
                    in_mode = c5.selectbox("માધ્યમ:", ["રોકડ", "UPI / GPay", "બેંક / ચેક"], key=f"pm_{l_id}")
                    in_s = c6.selectbox("સ્થિતિ:", ["ભરેલ", "અંશતઃ ભરેલ", "બાકી"], index=0, key=f"ps_{l_id}")
                    in_rm = st.text_input("રોજમેળ નોંધ:", key=f"prm_{l_id}")
                    if st.form_submit_button("💾 રોજમેળમાં નવી નોંધ ઉમેરો", use_container_width=True):
                        record_payment_and_update_month(
                            l_id, t_id, t_rent, sel_y, sel_m, in_r, in_l, in_w, in_d, in_mode, in_s, in_rm
                        )
                        st.success("રોજમેળમાં નોંધાઈ ગયું!")
                        st.rerun()

    # ── SECTION 2: બાકી ભાડુઆતો ──────────────────────────────────────
    st.markdown(
        f"""
        <div class="section-header-bar" style="border-left-color:#f59e0b;">
            <span class="section-header-title">બાકી ભાડુઆતો ({len(pending_entries)})</span>
            <span class="section-header-amount-due">₹{pending_amount_month:,.2f}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not pending_entries:
        st.markdown(
            '<div class="helper-hint">આ મહિનાનું ભાડું જમા થઈ ગયું છે અથવા હજુ કોઈ ભાડુઆત ઉમેરેલ નથી.</div>',
            unsafe_allow_html=True,
        )
    else:
        for t, m_rec, row_total in pending_entries:
            t_id, t_name, t_phone, t_unit, t_rent, t_dep, _, _ = t
            l_id, _, r_paid, l_bill, w_bill, p_date, status = m_rec
            with st.expander(f"⏳ {t_name} (રૂમ: {t_unit}) — નક્કી ભાડું: ₹{t_rent:,.0f} ({status})"):
                with st.form(f"edit_pend_{l_id}"):
                    c1, c2, c3 = st.columns(3)
                    in_r = c1.number_input(
                        "ચુકવેલ ભાડું (₹):", value=float(r_paid if r_paid > 0 else t_rent), step=100.0, key=f"ur_{l_id}"
                    )
                    in_l = c2.number_input("લાઈટ બિલ (₹):", value=float(l_bill), step=50.0, key=f"ul_{l_id}")
                    in_w = c3.number_input("પાણી બિલ (₹):", value=float(w_bill), step=50.0, key=f"uw_{l_id}")
                    c4, c5, c6 = st.columns(3)
                    in_d = c4.text_input("ચુકવેલ તારીખ:", value=p_date or today.strftime("%d/%m/%Y"), key=f"ud_{l_id}")
                    in_mode = c5.selectbox("માધ્યમ:", ["રોકડ", "UPI / GPay", "બેંક / ચેક"], key=f"um_{l_id}")
                    in_s = c6.selectbox("સ્થિતિ:", ["ભરેલ", "અંશતઃ ભરેલ", "બાકી"], index=0, key=f"us_{l_id}")
                    in_rm = st.text_input("રોજમેળ નોંધ:", key=f"urm_{l_id}")
                    if st.form_submit_button("✅ ભાડું જમા કરો અને રોજમેળમાં સાચવો", use_container_width=True):
                        record_payment_and_update_month(
                            l_id, t_id, t_rent, sel_y, sel_m, in_r, in_l, in_w, in_d, in_mode, in_s, in_rm
                        )
                        st.success(f"{t_name} ની ચુકવણી રોજમેળમાં નોંધાઈ ગઈ!")
                        st.rerun()

    # ── FLOATING '+' BUTTON ────────────────────────────────────────
    _, fab_col = st.columns([4, 1])
    with fab_col:
        if st.button("➕", key="fab_add_tenant", help="નવા ભાડુઆત ઉમેરો", use_container_width=True):
            st.session_state.show_add_box = not st.session_state.show_add_box

    if st.session_state.show_add_box:
        st.markdown("### ➕ નવા ભાડુઆત ઉમેરો (કાયમી યાદી)")
        with st.form("add_tenant_modal_form", clear_on_submit=True):
            ac1, ac2 = st.columns(2)
            with ac1:
                new_name = st.text_input("ભાડુઆતનું પૂરું નામ *:")
                new_phone = st.text_input("મોબાઈલ નંબર:")
                new_rent = st.number_input("માસિક ભાડું (₹) *:", min_value=0.0, step=100.0)
            with ac2:
                new_unit = st.text_input("મકાન / રૂમ નંબર *:")
                new_start = st.text_input("શરૂઆતની તારીખ:", value=today.strftime("%d/%m/%Y"))
                new_dep = st.number_input("ડિપોઝીટ રકમ (₹):", min_value=0.0, step=500.0)
            new_notes = st.text_input("નોંધ:")

            if st.form_submit_button("✅ કાયમી યાદીમાં સેવ કરો", use_container_width=True):
                if new_name.strip() and new_unit.strip():
                    add_tenant_once(new_name, new_phone, new_unit, new_rent, new_dep, new_start, new_notes)
                    st.session_state.show_add_box = False
                    st.success(f"'{new_name.strip()}' કાયમી યાદીમાં ઉમેરાઈ ગયા!")
                    st.rerun()
                else:
                    st.error("કૃપા કરીને ભાડુઆતનું નામ અને રૂમ નંબર લખો.")

# ══════════════════════════════════════════════════════════════════
# TAB 2: રોજમેળ (વર્ષ-ટુ-વર્ષ દરેક ચુકવણીનો હિસાબ)
# ══════════════════════════════════════════════════════════════════
with tab_rojmel:
    if not all_tenants:
        st.info("પહેલા 'માસિક હિસાબ' ટેબમાં '+' દબાવીને ભાડુઆત ઉમેરો.")
    else:
        r_col1, r_col2 = st.columns([2, 1])
        with r_col1:
            t_map = {f"{t[1]} — રૂમ: {t[3]}": t for t in all_tenants}
            sel_t_lbl = st.selectbox("👤 ભાડુઆત પસંદ કરો:", list(t_map.keys()), key="roj_t")
        with r_col2:
            yr_opt = st.selectbox(
                "📅 વર્ષ પસંદ કરો:",
                ["બધા વર્ષો", 2024, 2025, 2026, 2027, 2028, 2029, 2030],
                index=0,
                key="roj_yr",
            )

        t_row = t_map[sel_t_lbl]
        t_id, t_name, t_phone, t_unit, t_rent, t_dep, t_start, t_notes = t_row
        rojmel_rows = get_rojmel_entries(t_id, yr_opt)

        tot_rojmel_amt = sum(x[7] for x in rojmel_rows)
        tot_rojmel_rent = sum(x[4] for x in rojmel_rows)
        tot_rojmel_light = sum(x[5] for x in rojmel_rows)
        tot_rojmel_water = sum(x[6] for x in rojmel_rows)

        cash_sum = sum(x[7] for x in rojmel_rows if x[9] == "રોકડ")
        upi_sum = sum(x[7] for x in rojmel_rows if x[9] == "UPI / GPay")
        bank_sum = sum(x[7] for x in rojmel_rows if x[9] == "બેંક / ચેક")

        st.markdown(
            f"""
            <div class="month-banner">
                <div>
                    <div class="month-title-text">📖 {t_name} ({t_unit}) નો રોજમેળ</div>
                    <div class="month-sub-text">વર્ષ: {yr_opt} • માસિક ભાડું: ₹{t_rent:,.0f} • ડિપોઝીટ: ₹{t_dep:,.0f}</div>
                </div>
                <div class="pending-box">
                    <div class="pending-label">કુલ ચુકવેલ રકમ</div>
                    <div class="pending-val">₹{tot_rojmel_amt:,.2f}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Cash / UPI / Bank Summary Chips
        st.markdown(
            f"""
            <div class="mode-grid">
                <div class="mode-chip">
                    <div class="mode-chip-lbl">💵 રોકડ (Cash)</div>
                    <div class="mode-chip-val">₹{cash_sum:,.0f}</div>
                </div>
                <div class="mode-chip">
                    <div class="mode-chip-lbl">📱 UPI / GPay</div>
                    <div class="mode-chip-val">₹{upi_sum:,.0f}</div>
                </div>
                <div class="mode-chip">
                    <div class="mode-chip-lbl">🏦 બેંક / ચેક</div>
                    <div class="mode-chip-val">₹{bank_sum:,.0f}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
            <div class="section-header-bar"><span class="section-header-title">🏠 કુલ ભાડું</span><span class="section-header-amount">₹{tot_rojmel_rent:,.0f}</span></div>
            <div class="section-header-bar"><span class="section-header-title">💡 કુલ લાઈટ + 💧 પાણી</span><span class="section-header-amount">₹{(tot_rojmel_light + tot_rojmel_water):,.0f}</span></div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### 🗓️ તારીખવાર અને વર્ષ-ટુ-વર્ષ રોજમેળ નોંધ")
        if not rojmel_rows:
            st.info("આ ભાડુઆત માટે પસંદ કરેલ વર્ષમાં હજુ સુધી કોઈ ચુકવણી નોંધાઈ નથી.")
        else:
            for e_id, e_yr, e_m, e_dt, e_r, e_l, e_w, e_tot, e_pend, e_mode, e_st, e_rm in rojmel_rows:
                m_lbl = GUJARATI_MONTHS.get(e_m, str(e_m))
                st.markdown(
                    f"""
                    <div class="rojmel-card">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <span class="rojmel-date">📅 {e_dt} &nbsp;|&nbsp; {m_lbl} {e_yr} • {e_mode} ({e_st})</span>
                            <span class="rojmel-total">₹{e_tot:,.2f}</span>
                        </div>
                        <div style="color:#cbd5e1; font-size:13.5px; margin-top:4px;">
                            ભાડું: ₹{e_r:,.0f} &nbsp;•&nbsp; લાઈટ: ₹{e_l:,.0f} &nbsp;•&nbsp; પાણી: ₹{e_w:,.0f}
                            &nbsp;•&nbsp; <span style="color:#fbbf24;">બાકી: ₹{e_pend:,.0f}</span>
                            {f' &nbsp;•&nbsp; <i>નોંધ: {e_rm}</i>' if e_rm else ''}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        # Safe Delete Protection for Rojmel Entry
        with st.expander("🔒 રોજમેળ એન્ટ્રી સુરક્ષા / ડિલીટ (ખાતરી જરૂરી)"):
            if rojmel_rows:
                del_opts = {
                    f"#{x[0]} | {x[3]} | {GUJARATI_MONTHS.get(x[2],'')} {x[1]} — ₹{x[7]:,.0f}": x[0]
                    for x in rojmel_rows
                }
                sel_del_lbl = st.selectbox("એન્ટ્રી પસંદ કરો:", list(del_opts.keys()), key="sel_roj_del")
                confirm_roj = st.checkbox("હું સમજું છું અને આ રોજમેળ એન્ટ્રી કાયમ માટે ડિલીટ કરવા માંગું છું", key="chk_roj_del")
                if st.button("🗑️ ખાતરી સાથે એન્ટ્રી ડિલીટ કરો", key="btn_roj_del"):
                    if confirm_roj:
                        delete_rojmel_entry(del_opts[sel_del_lbl])
                        st.success("રોજમેળ એન્ટ્રી ડિલીટ થઈ ગઈ.")
                        st.rerun()
                    else:
                        st.warning("ડિલીટ કરતા પહેલા ઉપરનું ખાતરી બોક્સ ટીક કરો.")

        # Statement Word Download
        yr_num_for_12m = yr_opt if isinstance(yr_opt, int) else st.session_state.cur_year
        ledger_12_for_doc = get_12_month_ledger(t_id, yr_num_for_12m)
        stmt_bytes = generate_statement_docx(
            t_name, t_phone, t_unit, str(yr_opt), t_rent, t_dep, rojmel_rows, ledger_12_for_doc
        )
        st.download_button(
            label="📄 સંપૂર્ણ સ્ટેટમેન્ટ Word (.docx) ડાઉનલોડ કરો",
            data=stmt_bytes,
            file_name=f"RAMAVAT_STATEMENT_{t_unit}_{yr_opt}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True,
        )

        # Tenant Edit + Safe Delete
        with st.expander("✏️ ભાડુઆતની વિગત સુધારો / કાયમી ડિલીટ (સુરક્ષિત)"):
            with st.form(f"upd_t_{t_id}"):
                u1, u2 = st.columns(2)
                un = u1.text_input("નામ:", value=t_name)
                up = u2.text_input("મોબાઈલ:", value=t_phone)
                uu = u1.text_input("રૂમ નંબર:", value=t_unit)
                ur = u2.number_input("માસિક ભાડું:", value=float(t_rent), step=100.0)
                ud = u1.number_input("ડિપોઝીટ:", value=float(t_dep), step=500.0)
                uno = u2.text_input("નોંધ:", value=t_notes)
                if st.form_submit_button("💾 વિગત અપડેટ કરો", use_container_width=True):
                    update_tenant_details(t_id, un, up, uu, ur, ud, uno)
                    st.success("અપડેટ થઈ ગયું!")
                    st.rerun()

            confirm_t_del = st.checkbox(
                f"હું ખાતરી આપું છું કે '{t_name}' નો બધો રેકોર્ડ અને રોજમેળ કાયમ માટે ડિલીટ કરવો છે",
                key=f"chk_t_del_{t_id}",
            )
            if st.button("🗑️ ખાતરી સાથે ભાડુઆત ડિલીટ કરો", key=f"del_perm_{t_id}"):
                if confirm_t_del:
                    delete_tenant_permanent(t_id)
                    st.success("ભાડુઆત ડિલીટ થઈ ગયા.")
                    st.rerun()
                else:
                    st.warning("ભૂલથી ડિલીટ ન થાય તે માટે પહેલા ખાતરી બોક્સ ટીક કરો.")

# ══════════════════════════════════════════════════════════════════
# TAB 3: WhatsApp & Word રસીદ, સ્ટેટમેન્ટ અને ID ડોક્યુમેન્ટ્સ
# ══════════════════════════════════════════════════════════════════
with tab_receipt_stmt:
    if not all_tenants:
        st.info("પહેલા 'માસિક હિસાબ' ટેબમાં '+' દબાવીને ભાડુઆત ઉમેરો.")
    else:
        r_map = {f"{t[1]} — રૂમ: {t[3]}": t for t in all_tenants}
        sel_r_lbl = st.selectbox("👤 ભાડુઆત પસંદ કરો:", list(r_map.keys()), key="doc_rec_t")
        rt = r_map[sel_r_lbl]
        rt_id, rt_name, rt_phone, rt_unit, rt_rent, rt_dep, _, _ = rt

        st.markdown("### 🧾 માસિક રસીદ (WhatsApp અને Word)")
        rc1, rc2 = st.columns(2)
        rec_y = rc1.selectbox("વર્ષ:", [2024, 2025, 2026, 2027, 2028], index=2, key="ry")
        rec_m = rc2.selectbox(
            "મહિનો:",
            list(GUJARATI_MONTHS.keys()),
            format_func=lambda m: GUJARATI_MONTHS[m],
            index=st.session_state.cur_month - 1,
            key="rm",
        )

        m_data = [r for r in get_12_month_ledger(rt_id, rec_y) if r[1] == rec_m][0]
        _, _, rp, lb, wb, pdt, mst = m_data
        mtot = rp + lb + wb
        mpend = max(0.0, float(rt_rent) - float(rp))

        msg_txt = (
            f"🧾 *RAMAVAT HOME CARE - માસિક રસીદ*\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📅 મહિનો: *{GUJARATI_MONTHS[rec_m]} {rec_y}*\n"
            f"👤 ભાડુઆત: *{rt_name}*\n"
            f"🏡 મકાન/રૂમ: *{rt_unit}*\n"
            f"📌 સ્થિતિ: *{mst}*\n"
            f"🗓️ તારીખ: *{pdt or '—'}*\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🏠 મકાન ભાડું: ₹{rp:,.0f}\n"
            f"💡 લાઈટ બિલ: ₹{lb:,.0f}\n"
            f"💧 પાણી બિલ: ₹{wb:,.0f}\n"
            f"💰 *કુલ જમા: ₹{mtot:,.0f}*\n"
            f"⏳ બાકી ભાડું: ₹{mpend:,.0f}\n"
            f"🔒 ડિપોઝીટ: ₹{rt_dep:,.0f}\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"આભાર — *RAMAVAT HOME CARE*"
        )

        edited_msg = st.text_area("રસીદ મેસેજ:", value=msg_txt, height=255)
        wa_url = build_whatsapp_url(rt_phone, edited_msg)
        st.markdown(
            f'<a href="{wa_url}" target="_blank" style="text-decoration:none;"><button class="wa-btn">🟢 WhatsApp પર રસીદ મોકલો</button></a>',
            unsafe_allow_html=True,
        )

        single_rec_docx = generate_single_receipt_docx(
            rt_name, rt_phone, rt_unit, rec_y, rec_m, pdt, rp, lb, wb, mtot, mpend, "રોકડ/UPI", mst, rt_dep, ""
        )
        st.download_button(
            label="📥 માસિક રસીદ Word (.docx) ડાઉનલોડ કરો",
            data=single_rec_docx,
            file_name=f"RECEIPT_{rt_unit}_{rec_m}_{rec_y}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True,
        )

        st.divider()
        st.markdown("### 🪪 ભાડુઆતના ID ડોક્યુમેન્ટ્સ")
        with st.form(f"up_doc_{rt_id}", clear_on_submit=True):
            dtype = st.selectbox("ડોક્યુમેન્ટ પ્રકાર:", ["આધાર / સરકારી ID", "ચૂંટણી / PAN કાર્ડ", "ભાડા કરાર", "અન્ય"])
            up_file = st.file_uploader("ફાઈલ પસંદ કરો (JPG, PNG, PDF):", type=["jpg", "jpeg", "png", "pdf"])
            if st.form_submit_button("💾 ડોક્યુમેન્ટ સેવ કરો", use_container_width=True):
                if up_file:
                    add_tenant_document(rt_id, dtype, up_file.name, up_file.type or "application/octet-stream", up_file.read())
                    st.success("ડોક્યુમેન્ટ સેવ થઈ ગયું!")
                    st.rerun()

        for d_id, d_tp, f_nm, m_tp, f_bl, up_dt in get_tenant_documents(rt_id):
            st.markdown(f"**📄 {d_tp}** — `{f_nm}` ({up_dt})")
            if "image" in (m_tp or "").lower() or f_nm.lower().endswith((".jpg", ".jpeg", ".png")):
                st.image(f_bl, width=280)
            dc1, dc2 = st.columns(2)
            dc1.download_button("📥 ડાઉનલોડ", data=f_bl, file_name=f_nm, key=f"dl_{d_id}")
            confirm_doc = dc2.checkbox("ખાતરી", key=f"cd_{d_id}")
            if dc2.button("🗑️ ડિલીટ", key=f"dd_{d_id}"):
                if confirm_doc:
                    delete_tenant_document(d_id)
                    st.rerun()
                else:
                    st.warning("ખાતરી ટીક કરો")
