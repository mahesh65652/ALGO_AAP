import csv
import datetime
import io
import sqlite3
import urllib.parse
from docx import Document
import streamlit as st

# ── PAGE CONFIG ────────────────────────────────────────────────────
st.set_page_config(
    page_title="RAMAVAT HOME CARE • Bill Book",
    page_icon="🧾",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── COLORFUL BILL BOOK + STABLE STICKY CSS ────────────────────────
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

    /* Sticky Top Bill Book Header */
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
        font-size: 19px;
        font-weight: 900;
        color: #ffffff !important;
        letter-spacing: 0.3px;
    }
    .bb-tag {
        font-size: 11.5px;
        color: #6ee7b7 !important;
        font-weight: 600;
    }
    .drive-chip {
        background-color: rgba(16, 185, 129, 0.18);
        border: 1px solid #34d399;
        color: #a7f3d0 !important;
        padding: 4px 10px;
        border-radius: 8px;
        font-size: 12px;
        font-weight: 800;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #151e1c;
        padding: 0 6px;
        border-radius: 0 0 12px 12px;
        border: 1px solid #253632;
        border-top: none;
        gap: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #94a3b8 !important;
        font-size: 13.5px !important;
        font-weight: 700 !important;
        padding: 10px 10px !important;
        border: none !important;
        border-bottom: 3px solid transparent !important;
    }
    .stTabs [aria-selected="true"] {
        color: #34d399 !important;
        border-bottom: 3px solid #34d399 !important;
        background-color: transparent !important;
    }

    /* Colorful Bill Book Month Banner */
    .bb-date-card {
        background: linear-gradient(135deg, #17493a 0%, #143642 100%);
        border: 1px solid #2e7862;
        border-radius: 12px;
        padding: 10px 14px;
        margin: 6px 0 10px 0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        min-height: 68px;
    }
    .day-sq {
        border: 2px solid #6ee7b7;
        background-color: rgba(255, 255, 255, 0.08);
        border-radius: 9px;
        padding: 3px 10px;
        font-size: 20px;
        font-weight: 900;
        color: #ffffff !important;
        margin-right: 10px;
        display: inline-block;
    }
    .bb-main-date {
        font-size: 16px;
        font-weight: 800;
        color: #ffffff !important;
    }
    .bb-sub-date {
        font-size: 12px;
        color: #a7f3d0 !important;
    }
    .bb-due-box {
        text-align: right;
    }
    .bb-due-lbl {
        font-size: 12px;
        color: #fde68a !important;
        font-weight: 700;
    }
    .bb-due-val {
        font-size: 17px;
        font-weight: 900;
        color: #ffffff !important;
    }

    /* C/F Strip */
    .cf-strip {
        background-color: #162022;
        border: 1px solid #25363a;
        border-radius: 9px;
        display: flex;
        justify-content: space-between;
        padding: 8px 12px;
        font-size: 15px;
        font-weight: 800;
        color: #fde68a !important;
        margin-bottom: 8px;
    }

    /* Colorful Tenant Roster Box */
    .roster-box {
        background-color: #141c1b;
        border: 1px solid #243532;
        border-radius: 10px;
        padding: 9px 11px;
        margin-bottom: 10px;
    }
    .name-pill {
        display: inline-block;
        padding: 3px 9px;
        border-radius: 999px;
        font-size: 12.5px;
        font-weight: 800;
        margin: 2px 4px 2px 0;
        border: 1px solid rgba(255,255,255,0.18);
    }

    /* Bill Book Section Bars */
    .bb-sec-income {
        background: linear-gradient(90deg, #163c2e 0%, #1b2826 100%);
        border-left: 4px solid #10b981;
        border-radius: 8px;
        padding: 10px 14px;
        margin-top: 8px;
        margin-bottom: 6px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .bb-sec-due {
        background: linear-gradient(90deg, #3f2b14 0%, #1f2226 100%);
        border-left: 4px solid #f59e0b;
        border-radius: 8px;
        padding: 10px 14px;
        margin-top: 8px;
        margin-bottom: 6px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .sec-title {
        font-size: 16px;
        font-weight: 800;
        color: #ffffff !important;
    }
    .sec-amt {
        font-size: 16px;
        font-weight: 900;
        color: #ffffff !important;
    }
    .muted-hint {
        color: #94a3b8 !important;
        font-size: 13px;
        padding: 4px 10px 10px 10px;
    }

    /* Rojmel Voucher Card */
    .voucher-card {
        background-color: #151f1d;
        border: 1px solid #263834;
        border-radius: 10px;
        padding: 10px 12px;
        margin-bottom: 8px;
    }

    /* Chart & Settings Panels */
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
        font-size: 15.5px;
        font-weight: 700;
        color: #ffffff !important;
    }
    .set-sub {
        font-size: 12.5px;
        color: #94a3b8 !important;
        margin-top: 2px;
    }

    /* Inputs & Buttons */
    .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
        background-color: #16201e !important;
        color: #ffffff !important;
        border: 1px solid #2f6f5c !important;
        border-radius: 10px !important;
    }
    .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
        background: linear-gradient(135deg, #1b5e4a 0%, #174554 100%) !important;
        color: #ffffff !important;
        border: 1px solid #34d399 !important;
        border-radius: 10px !important;
        font-weight: 800 !important;
        min-height: 42px !important;
    }
    .wa-btn {
        background-color: #16a34a;
        color: #ffffff !important;
        padding: 11px 14px;
        border: none;
        border-radius: 10px;
        font-weight: 800;
        width: 100%;
        cursor: pointer;
    }
    div[data-testid="stExpander"] {
        background-color: #151e1c !important;
        border: 1px solid #263834 !important;
        border-radius: 10px !important;
        margin-bottom: 6px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── COLORFUL NAME PALETTE FOR BILL BOOK ────────────────────────────
NAME_COLORS = [
    ("#064e3b", "#6ee7b7"),  # Emerald
    ("#1e3a8a", "#93c5fd"),  # Royal Blue
    ("#78350f", "#fcd34d"),  # Amber Gold
    ("#581c87", "#e9d5ff"),  # Violet
    ("#831843", "#fbcfe8"),  # Rose Pink
    ("#134e4a", "#5eead4"),  # Teal
]


def get_name_style(tenant_id):
  bg, fg = NAME_COLORS[int(tenant_id or 0) % len(NAME_COLORS)]
  return f"background-color:{bg}; color:{fg};"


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
    existing_cols = [
        col[1] for col in c.execute("PRAGMA table_info(payment_history)").fetchall()
    ]
    if "pending_after" not in existing_cols:
      c.execute(
          "ALTER TABLE payment_history ADD COLUMN pending_after REAL NOT NULL"
          " DEFAULT 0"
      )
    if "pay_mode" not in existing_cols:
      c.execute(
          "ALTER TABLE payment_history ADD COLUMN pay_mode TEXT NOT NULL DEFAULT"
          " 'રોકડ'"
      )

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


def get_tenants():
  with get_conn() as conn:
    c = conn.cursor()
    c.execute("""
            SELECT id, tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes
            FROM tenants
            ORDER BY id ASC
        """)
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
  p_dt = (
      str(paid_date or "").strip() or datetime.date.today().strftime("%d/%m/%Y")
  )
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
                FROM payment_history
                WHERE tenant_id = ? AND ledger_year = ?
                ORDER BY ledger_year ASC, month_num ASC, id ASC
            """,
          (int(tenant_id), int(year_filter)),
      )
    elif tenant_id:
      c.execute(
          """
                SELECT id, tenant_id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                FROM payment_history
                WHERE tenant_id = ?
                ORDER BY ledger_year ASC, month_num ASC, id ASC
            """,
          (int(tenant_id),),
      )
    elif year_filter and year_filter != "બધા વર્ષો":
      c.execute(
          """
                SELECT id, tenant_id, ledger_year, month_num, paid_date, rent_paid, light_bill, water_bill, total_paid, pending_after, pay_mode, status, remark
                FROM payment_history
                WHERE ledger_year = ?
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


def build_whatsapp_url(phone, message):
  clean_phone = "".join(ch for ch in str(phone or "") if ch.isdigit())
  if len(clean_phone) == 10:
    clean_phone = "91" + clean_phone
  encoded_msg = urllib.parse.quote(message)
  if clean_phone:
    return f"https://api.whatsapp.com/send?phone={clean_phone}&text={encoded_msg}"
  return f"https://api.whatsapp.com/send?text={encoded_msg}"


# ── BUILT-IN PDF & DOCX GENERATORS ─────────────────────────────────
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
      "RAMAVAT HOME CARE - BILL BOOK RECEIPT",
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
      "RAMAVAT HOME CARE - 12 MONTH FINAL SETTLEMENT",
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
  doc.add_heading("RAMAVAT HOME CARE - 12 MONTH FINAL SETTLEMENT", level=1)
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


# ── SESSION STATE ──────────────────────────────────────────────────
today = datetime.date.today()
if "cur_month" not in st.session_state:
  st.session_state.cur_month = today.month
if "cur_year" not in st.session_state:
  st.session_state.cur_year = today.year
if "show_add_box" not in st.session_state:
  st.session_state.show_add_box = False

# ── STICKY TOP BILL BOOK HEADER ────────────────────────────────────
st.markdown(
    """
    <div class="sticky-header-box">
        <div class="billbook-top">
            <div>
                <div class="bb-brand">🧾 RAMAVAT HOME CARE</div>
                <div class="bb-tag">કલરફુલ બીલ બુક • માસિક ભાડું/લાઈટ/પાણી • રોજમેળ</div>
            </div>
            <div style="display:flex; align-items:center; gap:10px;">
                <span class="drive-chip">☁️ Google Drive</span>
                <span style="font-size:19px;">⋮</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_ledger, tab_charts, tab_settings = st.tabs(
    ["દૈનિક / માસિક / વાર્ષિક", "📊 ચાર્ટ્સ", "⚙️ સેટિંગ્સ & Settlement PDF"]
)

all_tenants = get_tenants()

# ══════════════════════════════════════════════════════════════════
# TAB 1: કલરફુલ બીલ બુક (માસિક ભાડું/લાઈટ/પાણી & રોજમેળ)
# ══════════════════════════════════════════════════════════════════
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

  # Colorful Name Badges for All Saved Tenants
  if all_tenants:
    pills_html = "".join([
        f'<span class="name-pill" style="{get_name_style(t[0])}">'
        f"● {t[1]} ({t[3]}) • ₹{t[4]:,.0f}</span>"
        for t in all_tenants
    ])
    st.markdown(
        f'<div class="roster-box"><div style="font-size:12px; color:#94a3b8;'
        f' margin-bottom:4px;"><b>કાયમી ભાડુઆત (એક જ વાર એડ):</b></div>{pills_html}</div>',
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
                            <b>₹{tot_v:,.2f}</b>
                        </div>
                        <div style="font-size:12.5px; color:#cbd5e1; margin-top:5px;">
                            📅 {p_dt} • {GUJARATI_MONTHS.get(m_v,'')} {yr_v} ({mode_v})<br>
                            ભાડું: ₹{rp_v:,.0f} • લાઈટ: ₹{lb_v:,.0f} • પાણી: ₹{wb_v:,.0f} • બાકી: ₹{pend_v:,.0f} {('• ' + rm_v) if rm_v else ''}
                        </div>
                    </div>
                    """,
            unsafe_allow_html=True,
        )
  else:
    # 'આવક' Block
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
            in_rm = st.text_input("નોંધ:", key=f"rm1_{l_id}")
            if st.form_submit_button(
                "💾 મહિનાનું બીલ / રોજમેળ સાચવો", use_container_width=True
            ):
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

    # 'બાકી / ખર્ચ' Block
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
            in_rm = st.text_input("નોંધ:", key=f"rm2_{l_id}")
            if st.form_submit_button(
                "✅ આ મહિનાનું ભાડું + લાઈટ + પાણી જમા કરો",
                use_container_width=True,
            ):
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
      if st.form_submit_button(
          "✅ કાયમી બીલ બુકમાં સેવ કરો", use_container_width=True
      ):
        if n_name.strip() and n_unit.strip():
          add_tenant_once(
              n_name, n_phone, n_unit, n_rent, n_dep, n_dt, n_note
          )
          st.session_state.show_add_box = False
          st.success(f"'{n_name.strip()}' કાયમી યાદીમાં ઉમેરાઈ ગયા!")
          st.rerun()
        else:
          st.error("નામ અને રૂમ નંબર લખો.")

# ══════════════════════════════════════════════════════════════════
# TAB 2: ચાર્ટ્સ
# ══════════════════════════════════════════════════════════════════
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

# ══════════════════════════════════════════════════════════════════
# TAB 3: સેટિંગ્સ + માસિક PDF રસીદ + 12 MONTH FINAL SETTLEMENT PDF/DOCX
# ══════════════════════════════════════════════════════════════════
with tab_settings:
  st.markdown("### ← સેટિંગ્સ & Final Settlement")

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
    s_lbl = st.selectbox(
        "ભાડુઆત પસંદ કરો:",
        list(s_map.keys()),
        key="set_t_sel",
    )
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
        label=f"🧾 {GUJARATI_MONTHS[rec_m]} {rec_y} ની માસિક રસીદ PDF ડાઉનલોડ કરો",
        data=pdf_rec_bytes,
        file_name=f"RECEIPT_{st_unit}_{rec_m}_{rec_y}.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

    st.markdown("#### 🏁 ભાડુઆત છૂટો થાય ત્યારે (12 Month Final Settlement)")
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
        label=f"📑 12 MONTH FINAL SETTLEMENT PDF ({rec_y}) ડાઉનલોડ કરો",
        data=final_pdf,
        file_name=f"RAMAVAT_FINAL_SETTLEMENT_{st_unit}_{rec_y}.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

    final_docx = generate_12month_final_settlement_docx(
        st_name, st_phone, st_unit, rec_y, st_rent, st_dep, s_12, ded_amt, ded_note
    )
    st.download_button(
        label=f"📄 12 MONTH FINAL SETTLEMENT Word (.docx) ડાઉનલોડ કરો",
        data=final_docx,
        file_name=f"RAMAVAT_FINAL_SETTLEMENT_{st_unit}_{rec_y}.docx",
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

    with st.expander("🪪 ભાડુઆતના ID ડોક્યુમેન્ટ્સ"):
      with st.form(f"s_doc_{st_id}", clear_on_submit=True):
        d_tp = st.selectbox(
            "પ્રકાર:", ["સરકારી ID", "ચૂંટણી / PAN", "ભાડા કરાર", "અન્ય"]
        )
        d_fl = st.file_uploader(
            "ફાઈલ (JPG, PNG, PDF):", type=["jpg", "jpeg", "png", "pdf"]
        )
        if st.form_submit_button("💾 સેવ કરો", use_container_width=True) and d_fl:
          add_tenant_document(
              st_id,
              d_tp,
              d_fl.name,
              d_fl.type or "application/octet-stream",
              d_fl.read(),
          )
          st.success("સેવ થઈ ગયું!")
          st.rerun()

      for d_id, tp_v, nm_v, _, bl_v, dt_v in get_tenant_documents(st_id):
        st.write(f"📄 **{tp_v}** — {nm_v} ({dt_v})")
        st.download_button(
            "📥 ડાઉનલોડ", data=bl_v, file_name=nm_v, key=f"sdl_{d_id}"
        )

    with st.expander("🔒 કાયમી ડિલીટ (ખાતરી જરૂરી)"):
      ok_chk = st.checkbox(
          "હું સમજું છું કે આ ભાડુઆત અને તેનો રોજમેળ કાયમ માટે ડિલીટ થશે",
          key=f"okd_{st_id}",
      )
      if st.button("🗑️ ડિલીટ કરો", key=f"bd_{st_id}"):
        if ok_chk:
          delete_tenant_permanent(st_id)
          st.success("ડિલીટ થઈ ગયું.")
          st.rerun()
        else:
          st.warning("પહેલા ખાતરી બોક્સ ટીક કરો.")
