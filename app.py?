import csv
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

# ── STABLE DARK EMERALD MOBILE CSS ─────────────────────────────────
st.markdown(
    """
    <style>
    html, body, .stApp {
        background-color: #111514 !important;
        color: #f1f5f9 !important;
        font-family: 'Segoe UI', Roboto, sans-serif;
        overflow-x: hidden !important;
    }
    h1, h2, h3, h4, h5, h6, p, span, label, div {
        color: #f1f5f9;
    }

    /* Sticky Top Header */
    .sticky-header-box {
        position: sticky;
        top: 0;
        z-index: 999;
        background-color: #111514;
        padding-top: 4px;
        padding-bottom: 4px;
        border-bottom: 1px solid #243330;
    }
    .app-bar {
        background-color: #18211f;
        padding: 12px 15px;
        border-radius: 10px 10px 0 0;
        border: 1px solid #253330;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .app-title {
        font-size: 19px;
        font-weight: 800;
        color: #ffffff !important;
        line-height: 1.2;
    }
    .app-sub {
        font-size: 11.5px;
        color: #6ee7b7 !important;
    }
    .drive-chip {
        background-color: #1b4338;
        border: 1px solid #34d399;
        color: #a7f3d0 !important;
        padding: 4px 10px;
        border-radius: 8px;
        font-size: 12px;
        font-weight: 700;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #18211f;
        padding: 0 6px;
        border-radius: 0 0 10px 10px;
        border: 1px solid #253330;
        border-top: none;
        gap: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #9ca3af !important;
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

    /* Green Date / Month Banner */
    .date-card {
        background-color: #1c463a;
        border: 1px solid #2c6e5b;
        border-radius: 10px;
        padding: 10px 14px;
        margin: 6px 0 10px 0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        min-height: 68px;
    }
    .day-badge {
        border: 2px solid #a7f3d0;
        border-radius: 8px;
        padding: 3px 10px;
        font-size: 20px;
        font-weight: 900;
        color: #ffffff !important;
        margin-right: 10px;
        display: inline-block;
    }
    .date-main {
        font-size: 16px;
        font-weight: 800;
        color: #ffffff !important;
    }
    .date-sub {
        font-size: 12px;
        color: #a7f3d0 !important;
    }
    .right-due {
        text-align: right;
    }
    .right-due-lbl {
        font-size: 12px;
        color: #a7f3d0 !important;
    }
    .right-due-val {
        font-size: 17px;
        font-weight: 800;
        color: #ffffff !important;
    }

    /* C/F Row */
    .cf-bar {
        display: flex;
        justify-content: space-between;
        padding: 6px 10px;
        font-size: 15.5px;
        font-weight: 800;
        color: #e2e8f0 !important;
    }

    /* Permanent Tenants Strip */
    .perm-list-box {
        background-color: #151c1a;
        border: 1px solid #243330;
        border-radius: 8px;
        padding: 8px 12px;
        margin-bottom: 8px;
        font-size: 13px;
        color: #cbd5e1 !important;
    }

    /* Section Bars */
    .sec-strip {
        background-color: #1e2625;
        border-radius: 7px;
        padding: 11px 14px;
        margin-top: 8px;
        margin-bottom: 6px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .sec-lbl {
        font-size: 16.5px;
        font-weight: 800;
        color: #ffffff !important;
    }
    .sec-val {
        font-size: 16.5px;
        font-weight: 800;
        color: #e2e8f0 !important;
    }
    .muted-note {
        color: #9ca3af !important;
        font-size: 13px;
        padding: 4px 10px 10px 10px;
    }

    /* Charts & Settings */
    .chart-box {
        border: 1px solid #263532;
        border-radius: 12px;
        padding: 14px;
        margin-top: 8px;
        background-color: #141b19;
        min-height: 185px;
    }
    .setting-item {
        padding: 12px 10px;
        border-bottom: 1px solid #222e2b;
    }
    .setting-title {
        font-size: 16px;
        font-weight: 700;
        color: #ffffff !important;
    }
    .setting-desc {
        font-size: 13px;
        color: #9ca3af !important;
        margin-top: 2px;
    }
    .rojmel-box {
        background-color: #17201e;
        border: 1px solid #283834;
        border-left: 4px solid #34d399;
        border-radius: 8px;
        padding: 10px 12px;
        margin-bottom: 8px;
    }

    /* Controls */
    .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
        background-color: #18211f !important;
        color: #ffffff !important;
        border: 1px solid #2d6a58 !important;
        border-radius: 10px !important;
    }
    .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
        background-color: #1e5646 !important;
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
        background-color: #161e1c !important;
        border: 1px solid #253330 !important;
        border-radius: 10px !important;
        margin-bottom: 6px !important;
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

  stream_parts = ["BT", "/F1 11 Tf", "45 790 Td"]
  for idx, line in enumerate(lines):
    if idx == 0:
      stream_parts.append(f"({esc(line)}) Tj")
    else:
      stream_parts.append("0 -18 Td")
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
      "RAMAVAT HOME CARE - RENT RECEIPT",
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


def generate_statement_pdf(
    tenant_name,
    phone,
    unit_no,
    yr_label,
    monthly_rent,
    deposit_amount,
    rojmel_rows,
):
  lines = [
      f"RAMAVAT HOME CARE - STATEMENT ({yr_label})",
      f"Tenant: {tenant_name} | Unit: {unit_no} | Phone: {phone or '-'}",
      f"Monthly Rent: Rs.{monthly_rent:,.0f} | Deposit: Rs.{deposit_amount:,.0f}",
      "----------------------------------------------------------------------",
  ]
  tot_all = 0.0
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
      _,
  ) in rojmel_rows:
    tot_all += tot_v
    m_short = ENGLISH_MONTHS.get(m_v, str(m_v))[:3]
    lines.append(
        f"{p_dt} | {m_short} {yr_v} | R:{rp_v:,.0f} L:{lb_v:,.0f} W:{wb_v:,.0f}"
        f" | Paid:Rs.{tot_v:,.0f} | Bal:Rs.{pend_v:,.0f} | {mode_v}"
    )
  lines.append("----------------------------------------------------------------------")
  lines.append(f"TOTAL PAID IN ROJMEL: Rs. {tot_all:,.2f}")
  return _build_pdf_bytes(lines)


def generate_statement_docx(
    tenant_name,
    phone,
    unit_no,
    yr_label,
    monthly_rent,
    deposit_amount,
    rojmel_rows,
):
  doc = Document()
  doc.add_heading(f"RAMAVAT HOME CARE - STATEMENT ({yr_label})", level=1)
  doc.add_paragraph(
      f"ભાડુઆત: {tenant_name}  |  રૂમ: {unit_no}  |  મોબાઈલ: {phone or '-'}"
  )
  doc.add_paragraph(
      f"માસિક ભાડું: ₹{monthly_rent:,.0f}  |  ડિપોઝીટ: ₹{deposit_amount:,.0f}"
  )

  tbl = doc.add_table(rows=1, cols=7)
  tbl.style = "Table Grid"
  headers = [
      "તારીખ",
      "મહિનો/વર્ષ",
      "ભાડું",
      "લાઈટ+પાણી",
      "કુલ જમા",
      "બાકી",
      "માધ્યમ/નોંધ",
  ]
  for i, h in enumerate(headers):
    tbl.rows[0].cells[i].text = h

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
      st_v,
      rm_v,
  ) in rojmel_rows:
    cells = tbl.add_row().cells
    cells[0].text = p_dt
    cells[1].text = f"{GUJARATI_MONTHS.get(m_v, '')} {yr_v}"
    cells[2].text = f"₹{rp_v:,.0f}"
    cells[3].text = f"₹{(lb_v + wb_v):,.0f}"
    cells[4].text = f"₹{tot_v:,.0f}"
    cells[5].text = f"₹{pend_v:,.0f}"
    cells[6].text = f"{mode_v} ({st_v}){(' - ' + rm_v) if rm_v else ''}"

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

# ── STICKY TOP HEADER ──────────────────────────────────────────────
st.markdown(
    """
    <div class="sticky-header-box">
        <div class="app-bar">
            <div>
                <div class="app-title">RAMAVAT HOME CARE</div>
                <div class="app-sub">કાયમી ભાડુઆત • માસિક ભાડું/લાઈટ/પાણી • રોજમેળ</div>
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
    ["દૈનિક / માસિક / વાર્ષિક", "📊 ચાર્ટ્સ", "⚙️ સેટિંગ્સ & PDF રસીદ"]
)

all_tenants = get_tenants()

# ══════════════════════════════════════════════════════════════════
# TAB 1: માસિક ભાડું/લાઈટ/પાણી એન્ટ્રી & કાયમી ભાડુઆત યાદી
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
            <div class="date-card">
                <div style="display:flex; align-items:center;">
                    <div class="day-badge">{today.day:02d}</div>
                    <div>
                        <div class="date-main">{month_guj_name}, {sel_y}</div>
                        <div class="date-sub">{weekday_guj} • કાયમી ભાડુઆત: {len(all_tenants)}</div>
                    </div>
                </div>
                <div class="right-due">
                    <div class="right-due-lbl">બાકી</div>
                    <div class="right-due-val">₹{pending_amount_month:,.2f}</div>
                </div>
            </div>
            """,
        unsafe_allow_html=True,
    )

  st.markdown(
      f"""
        <div class="cf-bar">
            <span>C/F</span>
            <span>₹{total_deposit_cf:,.2f}</span>
        </div>
        """,
      unsafe_allow_html=True,
  )

  # Show already added permanent tenants summary so user knows they are saved once
  if all_tenants:
    chips_txt = " &nbsp;|&nbsp; ".join(
        [f"<b>{t[1]}</b> ({t[3]}: ₹{t[4]:,.0f})" for t in all_tenants]
    )
    st.markdown(
        f'<div class="perm-list-box">👥 <b>કાયમી ભાડુઆત:</b> {chips_txt}</div>',
        unsafe_allow_html=True,
    )

  if mode_view == "વાર્ષિક / રોજમેળ":
    if not all_tenants:
      st.markdown(
          '<div class="muted-note">પ્રથમવાર ભાડુઆત ઉમેરવા નીચે \'+\' દબાવો.</div>',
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
          f'<div class="sec-strip"><span class="sec-lbl">રોજમેળ કુલ જમા</span><span class="sec-val">₹{sum(x[8] for x in r_rows):,.2f}</span></div>',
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
                    <div class="rojmel-box">
                        <div style="display:flex; justify-content:space-between;">
                            <b>📅 {p_dt} • {GUJARATI_MONTHS.get(m_v,'')} {yr_v} ({mode_v})</b>
                            <b>₹{tot_v:,.2f}</b>
                        </div>
                        <div style="font-size:12.5px; color:#cbd5e1; margin-top:3px;">
                            ભાડું: ₹{rp_v:,.0f} • લાઈટ: ₹{lb_v:,.0f} • પાણી: ₹{wb_v:,.0f} • બાકી: ₹{pend_v:,.0f} {('• ' + rm_v) if rm_v else ''}
                        </div>
                    </div>
                    """,
            unsafe_allow_html=True,
        )
  else:
    # 'આવક' (ભરેલ ભાડું + લાઈટ બિલ + પાણી બિલ)
    st.markdown(
        f"""
            <div class="sec-strip">
                <span class="sec-lbl">આવક</span>
                <span class="sec-val">₹{total_income_month:,.2f}</span>
            </div>
            """,
        unsafe_allow_html=True,
    )

    if not paid_entries:
      st.markdown(
          '<div class="muted-note">આ મહિનાનું ભાડું, લાઈટ બિલ અને પાણી બિલ ભરવા નીચેની યાદીમાંથી ભાડુઆત ખોલો.</div>',
          unsafe_allow_html=True,
      )
    else:
      for t, m_rec, row_total in paid_entries:
        t_id, t_name, t_phone, t_unit, t_rent, t_dep, _, _ = t
        l_id, _, r_paid, l_bill, w_bill, p_date, status = m_rec
        with st.expander(
            f"✅ {t_name} ({t_unit}) — ₹{row_total:,.2f} (ભાડું ₹{r_paid:,.0f} +"
            f" લાઈટ ₹{l_bill:,.0f} + પાણી ₹{w_bill:,.0f})"
        ):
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
                "💾 મહિનાનો હિસાબ / રોજમેળ સાચવો", use_container_width=True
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

    # 'બાકી / ખર્ચ' (દર મહિને ભરવાનું ભાડું + લાઈટ બિલ + પાણી બિલ)
    st.markdown(
        f"""
            <div class="sec-strip">
                <span class="sec-lbl">બાકી / ખર્ચ</span>
                <span class="sec-val">₹{pending_amount_month:,.2f}</span>
            </div>
            """,
        unsafe_allow_html=True,
    )

    if not pending_entries:
      st.markdown(
          '<div class="muted-note">નવા ભાડુઆત (એક જ વાર) ઉમેરવા \'+\' પર ટેપ કરો.</div>',
          unsafe_allow_html=True,
      )
    else:
      for t, m_rec, row_total in pending_entries:
        t_id, t_name, t_phone, t_unit, t_rent, t_dep, _, _ = t
        l_id, _, r_paid, l_bill, w_bill, p_date, status = m_rec
        with st.expander(
            f"⏳ {t_name} ({t_unit}) — {month_guj_name} ભાડું/બિલ ભરો (નક્કી"
            f" ભાડું: ₹{t_rent:,.0f})"
        ):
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

  # Plus Button (Only for adding a NEW permanent tenant once)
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
          "✅ કાયમી યાદીમાં સેવ કરો", use_container_width=True
      ):
        if n_name.strip() and n_unit.strip():
          add_tenant_once(
              n_name, n_phone, n_unit, n_rent, n_dep, n_dt, n_note
          )
          st.session_state.show_add_box = False
          st.success(
              f"'{n_name.strip()}' કાયમી યાદીમાં ઉમેરાઈ ગયા! હવે દર મહિને"
              " ફક્ત ભાડું/લાઈટ/પાણી જ ભરવાના રહેશે."
          )
          st.rerun()
        else:
          st.error("નામ અને રૂમ નંબર લખો.")

# ══════════════════════════════════════════════════════════════════
# TAB 2: ચાર્ટ્સ + PDF રિપોર્ટ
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

  st.markdown('<div class="chart-box">', unsafe_allow_html=True)
  if ch_type == "આવક":
    if not all_roj:
      st.markdown(
          "<div style='text-align:center; color:#9ca3af;"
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

  if all_tenants:
    first_t = all_tenants[0]
    t_roj = get_rojmel_entries(first_t[0], None)
    pdf_stmt = generate_statement_pdf(
        first_t[1],
        first_t[2],
        first_t[3],
        str(st.session_state.cur_year),
        first_t[4],
        first_t[5],
        t_roj,
    )
    st.download_button(
        label="📑 PDF સ્ટેટમેન્ટ ડાઉનલોડ કરો",
        data=pdf_stmt,
        file_name=f"RAMAVAT_STATEMENT_{st.session_state.cur_year}.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

# ══════════════════════════════════════════════════════════════════
# TAB 3: સેટિંગ્સ + PDF / Word રસીદ + Google Drive બેકઅપ + ID
# ══════════════════════════════════════════════════════════════════
with tab_settings:
  st.markdown("### ← સેટિંગ્સ")

  st.markdown(
      """
        <div class="setting-item">
            <div class="setting-title">ગુજરાતી (Gujarati)</div>
            <div class="setting-desc">ભાષા • RAMAVAT HOME CARE</div>
        </div>
        <div class="setting-item">
            <div class="setting-title">ચલણ</div>
            <div class="setting-desc"><b>INR - Indian Rupee (₹)</b></div>
        </div>
        <div class="setting-item">
            <div class="setting-title">☁️ Google Drive બેકઅપ & નિકાસ</div>
            <div class="setting-desc">CSV ફાઈલ ડાઉનલોડ કરીને Google Drive માં બેકઅપ રાખો.</div>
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
        "ભાડુઆત પસંદ કરો (PDF રસીદ / સ્ટેટમેન્ટ / ID):",
        list(s_map.keys()),
        key="set_t_sel",
    )
    st_row = s_map[s_lbl]
    st_id, st_name, st_phone, st_unit, st_rent, st_dep, st_start, st_notes = (
        st_row
    )

    rc1, rc2 = st.columns(2)
    rec_y = rc1.selectbox(
        "વર્ષ:", [2024, 2025, 2026, 2027, 2028], index=2, key="ry"
    )
    rec_m = rc2.selectbox(
        "મહિનો:",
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
        label=f"🧾 {GUJARATI_MONTHS[rec_m]} {rec_y} ની રસીદ PDF ડાઉનલોડ કરો",
        data=pdf_rec_bytes,
        file_name=f"RECEIPT_{st_unit}_{rec_m}_{rec_y}.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

    s_roj = get_rojmel_entries(st_id, None)
    pdf_full_stmt = generate_statement_pdf(
        st_name, st_phone, st_unit, "Year-to-Year", st_rent, st_dep, s_roj
    )
    st.download_button(
        label=f"📑 {st_name} નું સંપૂર્ણ સ્ટેટમેન્ટ PDF ડાઉનલોડ કરો",
        data=pdf_full_stmt,
        file_name=f"STATEMENT_{st_unit}.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

    docx_full_stmt = generate_statement_docx(
        st_name, st_phone, st_unit, "Year-to-Year", st_rent, st_dep, s_roj
    )
    st.download_button(
        label=f"📄 {st_name} નું સ્ટેટમેન્ટ Word (.docx) ડાઉનલોડ કરો",
        data=docx_full_stmt,
        file_name=f"STATEMENT_{st_unit}.docx",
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
