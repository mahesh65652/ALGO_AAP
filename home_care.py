import csv
import datetime
import io
import sqlite3
import urllib.parse
import streamlit as st

# ==========================================================
# કોડમાં ફિક્સ ભાડુઆત (ક્યારેય ડિલીટ નહીં થાય)
# ==========================================================
FIXED_TENANTS = [
    {
        "name": "કિશોરભાઈ દેવજી ભાઈ કેરવાળીયા",
        "unit": "રૂમ નં. 2 / વિશ્વકર્મા સો.",
        "phone": "",
        "rent": 5500.0,
        "deposit": 0.0,
        "start_date": "01/12/2026",
        "notes": "કોડમાં ફિક્સ ભાડુઆત",
    },
    {
        "name": "પ્રભાત ભાઈ નિરુભાઈ ચાવડા",
        "unit": "રૂમ નં. 2 / વિશ્વકર્મા સો.",
        "phone": "",
        "rent": 4000.0,
        "deposit": 0.0,
        "start_date": "01/12/2026",
        "notes": "કોડમાં ફિક્સ ભાડુઆત",
    },
]

PAY_MODES = [
    "રોકડ (Cash)",
    "UPI / QR",
    "નેટબેંકિંગ / બેંક (NEFT/IMPS/RTGS)",
]


def run_home_care():
  today = datetime.date.today()

  st.markdown(
      """
        <style>
        html, body, .stApp {
            background-color: #f2f7f4 !important;
            color: #0f172a !important;
            font-family: 'Segoe UI', Roboto, sans-serif;
            overflow-x: hidden !important;
        }
        h1, h2, h3, h4, h5, h6, p, span, label, div {
            color: #0f172a !important;
        }

        /* Dropdown Popover & Options */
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
        }
        li[role="option"]:hover,
        li[role="option"][aria-selected="true"] {
            background-color: #dcfce7 !important;
            color: #14532d !important;
        }
        div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #0f172a !important;
        }

        /* File Uploader */
        div[data-testid="stFileUploader"] section {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border: 2px dashed #15803d !important;
            border-radius: 12px !important;
        }

        /* Green Ledger Header */
        .ok-header {
            background: linear-gradient(135deg, #15803d 0%, #166534 100%);
            padding: 15px 16px;
            border-radius: 16px;
            margin-bottom: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 6px 16px rgba(21, 128, 61, 0.22);
        }
        .ok-header div, .ok-header span {
            color: #ffffff !important;
        }
        .ok-title {
            font-size: 20px;
            font-weight: 900;
            color: #ffffff !important;
        }
        .ok-sub {
            font-size: 12.5px;
            color: #dcfce7 !important;
            font-weight: 700;
            margin-top: 2px;
        }
        .ok-badge {
            background: #ffffff;
            color: #15803d !important;
            padding: 5px 11px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 900;
            white-space: nowrap;
        }

        /* Summary Box */
        .ok-summary-box {
            background-color: #ffffff;
            border: 1.5px solid #bbf7d0;
            border-radius: 14px;
            padding: 12px 14px;
            margin-bottom: 10px;
            box-shadow: 0 3px 10px rgba(15, 23, 42, 0.05);
        }
        .ok-sum-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 4px 0;
        }
        .ok-sum-lbl {
            font-size: 13.5px;
            font-weight: 800;
            color: #334155 !important;
        }
        .ok-sum-due {
            font-size: 18px;
            font-weight: 900;
            color: #dc2626 !important;
        }
        .ok-sum-paid {
            font-size: 16px;
            font-weight: 900;
            color: #15803d !important;
        }
        .ok-sum-cf {
            font-size: 15px;
            font-weight: 900;
            color: #1d4ed8 !important;
        }

        /* Cards */
        .ok-tenant-card {
            background-color: #ffffff !important;
            border: 1px solid #e2e8f0;
            border-left: 5px solid #15803d;
            border-radius: 12px;
            padding: 11px 13px;
            margin-bottom: 8px;
            box-shadow: 0 2px 7px rgba(15, 23, 42, 0.04);
        }
        .ok-t-name {
            font-size: 16px;
            font-weight: 900;
            color: #0f172a !important;
        }
        .ok-t-meta {
            font-size: 12.5px;
            font-weight: 700;
            color: #475569 !important;
            margin-top: 2px;
        }
        .ok-entry-card {
            background-color: #ffffff !important;
            border: 1px solid #cbd5e1;
            border-radius: 12px;
            padding: 10px 12px;
            margin-bottom: 6px;
        }
        .ok-qr-box {
            background-color: #f8fafc !important;
            border: 1px solid #bbf7d0;
            border-radius: 12px;
            padding: 10px;
            margin-bottom: 10px;
        }

        /* Expander clean light background */
        div[data-testid="stExpander"] > div {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border-radius: 12px !important;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
            background-color: #ffffff;
            padding: 6px;
            border-radius: 12px;
            border: 1px solid #cbd5e1;
            margin-bottom: 10px;
            flex-wrap: wrap;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 9px !important;
            font-weight: 900 !important;
            font-size: 13px !important;
            padding: 8px 10px !important;
            color: #1e293b !important;
        }
        .stTabs [aria-selected="true"] {
            background-color: #15803d !important;
            color: #ffffff !important;
        }
        .stTabs [aria-selected="true"] p,
        .stTabs [aria-selected="true"] span {
            color: #ffffff !important;
        }

        /* Inputs & Buttons */
        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff !important;
            color: #0f172a !important;
            font-size: 15px !important;
            font-weight: 800 !important;
            border: 1.5px solid #86efac !important;
            border-radius: 10px !important;
        }
        .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
            background-color: #15803d !important;
            color: #ffffff !important;
            font-weight: 900 !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 42px !important;
            opacity: 1 !important;
        }
        .stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p,
        .stButton > button span, .stFormSubmitButton > button span, .stDownloadButton > button span {
            color: #ffffff !important;
            font-weight: 900 !important;
        }
        .wa-btn-link {
            display: block;
            text-align: center;
            background-color: #16a34a;
            color: #ffffff !important;
            padding: 9px 12px;
            border-radius: 10px;
            font-weight: 900;
            font-size: 13.5px;
            text-decoration: none;
            margin-top: 6px;
        }
        .upi-btn-link {
            display: block;
            text-align: center;
            background-color: #0f766e;
            color: #ffffff !important;
            padding: 8px 12px;
            border-radius: 10px;
            font-weight: 900;
            font-size: 13px;
            text-decoration: none;
            margin-top: 6px;
        }
        </style>
        """,
      unsafe_allow_html=True,
  )

  DB_FILE = "ramavat_home_care_fixed.db"

  def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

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
                    notes TEXT NOT NULL DEFAULT '',
                    is_fixed INTEGER NOT NULL DEFAULT 0,
                    UNIQUE(tenant_name, unit_no)
                )
            """)
      c.execute("""
                CREATE TABLE IF NOT EXISTS rent_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tenant_id INTEGER NOT NULL,
                    entry_year INTEGER NOT NULL,
                    month_num INTEGER NOT NULL,
                    entry_date TEXT NOT NULL,
                    rent_amt REAL NOT NULL DEFAULT 0,
                    light_amt REAL NOT NULL DEFAULT 0,
                    water_amt REAL NOT NULL DEFAULT 0,
                    paid_amt REAL NOT NULL DEFAULT 0,
                    due_amt REAL NOT NULL DEFAULT 0,
                    pay_mode TEXT NOT NULL DEFAULT 'રોકડ (Cash)',
                    remark TEXT NOT NULL DEFAULT '',
                    UNIQUE(tenant_id, entry_year, month_num),
                    FOREIGN KEY (tenant_id) REFERENCES tenants (id) ON DELETE CASCADE
                )
            """)
      c.execute("""
                CREATE TABLE IF NOT EXISTS pct_customers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cust_name TEXT NOT NULL,
                    phone TEXT NOT NULL DEFAULT '',
                    principal_amt REAL NOT NULL DEFAULT 0,
                    pct_rate REAL NOT NULL DEFAULT 0,
                    calc_amt REAL NOT NULL DEFAULT 0,
                    received_amt REAL NOT NULL DEFAULT 0,
                    entry_date TEXT NOT NULL DEFAULT '',
                    remark TEXT NOT NULL DEFAULT ''
                )
            """)
      c.execute("""
                CREATE TABLE IF NOT EXISTS rojmel_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    entry_type TEXT NOT NULL DEFAULT 'ખર્ચ',
                    amount REAL NOT NULL DEFAULT 0,
                    entry_date TEXT NOT NULL DEFAULT '',
                    pay_mode TEXT NOT NULL DEFAULT 'રોકડ (Cash)',
                    detail TEXT NOT NULL DEFAULT ''
                )
            """)
      c.execute("""
                CREATE TABLE IF NOT EXISTS app_settings (
                    k TEXT PRIMARY KEY,
                    v TEXT NOT NULL DEFAULT ''
                )
            """)

  def get_setting(key, default=""):
    with get_conn() as conn:
      row = conn.execute(
          "SELECT v FROM app_settings WHERE k = ?", (key,)
      ).fetchone()
      return row[0] if row else default

  def set_setting(key, val):
    with get_conn() as conn:
      conn.execute(
          """
                INSERT INTO app_settings (k, v) VALUES (?, ?)
                ON CONFLICT(k) DO UPDATE SET v = excluded.v
            """,
          (key, str(val or "").strip()),
      )

  def build_upi_uri(upi_id, payee_name="RAMAVAT HOME CARE", amount=0.0, note=""):
    upi_clean = str(upi_id or "").strip()
    if not upi_clean:
      return ""
    params = {
        "pa": upi_clean,
        "pn": payee_name,
        "cu": "INR",
    }
    if amount and float(amount) > 0:
      params["am"] = f"{float(amount):.2f}"
    if note:
      params["tn"] = str(note)[:60]
    return "upi://pay?" + urllib.parse.urlencode(params)

  def build_qr_image_url(upi_uri, size=220):
    enc = urllib.parse.quote(upi_uri)
    return f"https://api.qrserver.com/v1/create-qr-code/?size={size}x{size}&data={enc}"

  def sync_fixed_tenants():
    with get_conn() as conn:
      c = conn.cursor()
      for ft in FIXED_TENANTS:
        t_name = str(ft.get("name") or "").strip()
        t_unit = str(ft.get("unit") or "").strip()
        if not t_name or not t_unit:
          continue
        c.execute(
            """
                    INSERT OR IGNORE INTO tenants
                    (tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes, is_fixed)
                    VALUES (?, ?, ?, ?, ?, ?, ?, 1)
                """,
            (
                t_name,
                str(ft.get("phone") or "").strip(),
                t_unit,
                float(ft.get("rent") or 0),
                float(ft.get("deposit") or 0),
                str(ft.get("start_date") or today.strftime("%d/%m/%Y")).strip(),
                str(ft.get("notes") or "કોડમાં ફિક્સ ભાડુઆત").strip(),
            ),
        )
        c.execute(
            """
                    UPDATE tenants
                    SET monthly_rent = ?, deposit_amount = ?, phone = ?, is_fixed = 1
                    WHERE tenant_name = ? AND unit_no = ?
                """,
            (
                float(ft.get("rent") or 0),
                float(ft.get("deposit") or 0),
                str(ft.get("phone") or "").strip(),
                t_name,
                t_unit,
            ),
        )

  init_db()
  sync_fixed_tenants()

  def get_tenants():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
                SELECT id, tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes, is_fixed
                FROM tenants ORDER BY is_fixed DESC, id ASC
            """)
      return c.fetchall()

  def add_tenant_once(
      tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes
  ):
    t_name = str(tenant_name or "").strip()
    t_unit = str(unit_no or "").strip()
    if not t_name or not t_unit:
      return False, "ભાડુઆતનું નામ અને રૂમ/મકાન નંબર લખો."
    try:
      with get_conn() as conn:
        c = conn.cursor()
        c.execute(
            """
                    INSERT INTO tenants
                    (tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes, is_fixed)
                    VALUES (?, ?, ?, ?, ?, ?, ?, 0)
                """,
            (
                t_name,
                str(phone or "").strip(),
                t_unit,
                float(monthly_rent or 0),
                float(deposit_amount or 0),
                str(start_date or "").strip(),
                str(notes or "").strip(),
            ),
        )
      return (
          True,
          f"✅ '{t_name}' ({t_unit}) લિસ્ટમાં ઉમેરાઈ ગયા (ફક્ત એક જ વાર).",
      )
    except sqlite3.IntegrityError:
      return (
          False,
          f"⚠️ '{t_name}' ({t_unit}) પહેલેથી એડ થયેલા છે! ભાડુઆત એક જ વાર એડ"
          " કરવાનો છે.",
      )

  def add_month_entry_once(
      tenant_id,
      entry_year,
      month_num,
      entry_date,
      rent_amt,
      light_amt,
      water_amt,
      paid_amt,
      pay_mode,
      remark,
      allow_update=False,
  ):
    r_v = float(rent_amt or 0)
    l_v = float(light_amt or 0)
    w_v = float(water_amt or 0)
    total_bill = r_v + l_v + w_v
    p_v = float(paid_amt or 0)
    d_v = max(0.0, total_bill - p_v)
    dt_s = str(entry_date or "").strip() or today.strftime("%d/%m/%Y")
    m_lbl = GUJARATI_MONTHS.get(int(month_num), str(month_num))

    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
                SELECT id FROM rent_entries
                WHERE tenant_id = ? AND entry_year = ? AND month_num = ?
            """,
          (int(tenant_id), int(entry_year), int(month_num)),
      )
      existing = c.fetchone()
      if existing and not allow_update:
        return (
            False,
            f"⚠️ {m_lbl} {entry_year} ની એન્ટ્રી પહેલેથી બનેલી છે! મહિનામાં એક"
            " જ એન્ટ્રી બને છે.",
        )

      if existing and allow_update:
        c.execute(
            """
                    UPDATE rent_entries
                    SET entry_date = ?, rent_amt = ?, light_amt = ?, water_amt = ?,
                        paid_amt = ?, due_amt = ?, pay_mode = ?, remark = ?
                    WHERE id = ?
                """,
            (
                dt_s,
                r_v,
                l_v,
                w_v,
                p_v,
                d_v,
                str(pay_mode or PAY_MODES[0]),
                str(remark or "").strip(),
                int(existing[0]),
            ),
        )
        return True, f"✅ {m_lbl} {entry_year} ની એન્ટ્રી અપડેટ થઈ."
      else:
        c.execute(
            """
                    INSERT INTO rent_entries
                    (tenant_id, entry_year, month_num, entry_date, rent_amt, light_amt, water_amt,
                     paid_amt, due_amt, pay_mode, remark)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
            (
                int(tenant_id),
                int(entry_year),
                int(month_num),
                dt_s,
                r_v,
                l_v,
                w_v,
                p_v,
                d_v,
                str(pay_mode or PAY_MODES[0]),
                str(remark or "").strip(),
            ),
        )
        return True, f"✅ {m_lbl} {entry_year} ની એન્ટ્રી સેવ થઈ."

  def get_entries(tenant_id=None):
    with get_conn() as conn:
      c = conn.cursor()
      if tenant_id:
        c.execute(
            """
                    SELECT id, tenant_id, entry_year, month_num, entry_date, rent_amt, light_amt, water_amt,
                           paid_amt, due_amt, pay_mode, remark
                    FROM rent_entries WHERE tenant_id = ?
                    ORDER BY entry_year DESC, month_num DESC, id DESC
                """,
            (int(tenant_id),),
        )
      else:
        c.execute("""
                    SELECT id, tenant_id, entry_year, month_num, entry_date, rent_amt, light_amt, water_amt,
                           paid_amt, due_amt, pay_mode, remark
                    FROM rent_entries ORDER BY entry_year DESC, month_num DESC, id DESC
                """)
      return c.fetchall()

  def delete_entry(entry_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM rent_entries WHERE id = ?", (int(entry_id),))

  def delete_non_fixed_tenant(tenant_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("SELECT is_fixed FROM tenants WHERE id = ?", (int(tenant_id),))
      row = c.fetchone()
      if row and int(row[0]) == 1:
        return False, "⚠️ આ ભાડુઆત કોડમાં ફિક્સ છે."
      c.execute(
          "DELETE FROM rent_entries WHERE tenant_id = ?", (int(tenant_id),)
      )
      c.execute("DELETE FROM tenants WHERE id = ?", (int(tenant_id),))
      return True, "🗑️ ભાડુઆત ડિલીટ થઈ ગયા."

  def add_pct_customer(
      cust_name, phone, principal_amt, pct_rate, received_amt, entry_date, remark
  ):
    p_v = float(principal_amt or 0)
    r_v = float(pct_rate or 0)
    calc_v = (p_v * r_v) / 100.0
    rec_v = float(received_amt or 0)
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
                INSERT INTO pct_customers
                (cust_name, phone, principal_amt, pct_rate, calc_amt, received_amt, entry_date, remark)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
          (
              str(cust_name or "").strip(),
              str(phone or "").strip(),
              p_v,
              r_v,
              calc_v,
              rec_v,
              str(entry_date or today.strftime("%d/%m/%Y")).strip(),
              str(remark or "").strip(),
          ),
      )

  def get_pct_customers():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
                SELECT id, cust_name, phone, principal_amt, pct_rate, calc_amt, received_amt, entry_date, remark
                FROM pct_customers ORDER BY id DESC
            """)
      return c.fetchall()

  def delete_pct_customer(cid):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM pct_customers WHERE id = ?", (int(cid),))

  def add_rojmel_entry(entry_type, amount, entry_date, pay_mode, detail):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
                INSERT INTO rojmel_entries (entry_type, amount, entry_date, pay_mode, detail)
                VALUES (?, ?, ?, ?, ?)
            """,
          (
              str(entry_type or "ખર્ચ").strip(),
              float(amount or 0),
              str(entry_date or today.strftime("%d/%m/%Y")).strip(),
              str(pay_mode or PAY_MODES[0]).strip(),
              str(detail or "").strip(),
          ),
      )

  def get_rojmel_entries():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
                SELECT id, entry_type, amount, entry_date, pay_mode, detail
                FROM rojmel_entries ORDER BY id DESC
            """)
      return c.fetchall()

  def delete_rojmel_entry(rid):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM rojmel_entries WHERE id = ?", (int(rid),))

  def make_wa_link(
      phone,
      tenant_name,
      unit_no,
      m_lbl,
      yr_v,
      paid_v,
      due_v,
      total_v,
      pay_mode="",
      upi_id="",
  ):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    msg = (
        f"*RAMAVAT HOME CARE* - બિલ / હિસાબ ({m_lbl} {yr_v})\n"
        f"ભાડુઆત: {tenant_name} ({unit_no})\n"
        f"કુલ બિલ: ₹{total_v:,.0f}\n"
        f"જમા રકમ: ₹{paid_v:,.0f} ({pay_mode or 'રોકડ'})\n"
        f"બાકી રકમ: ₹{due_v:,.0f}\n"
        f"{f'UPI ID: {upi_id}' if upi_id else ''}"
    ).strip()
    enc = urllib.parse.quote(msg)
    return (
        f"https://api.whatsapp.com/send?phone={digits}&text={enc}"
        if digits
        else f"https://api.whatsapp.com/send?text={enc}"
    )

  def make_ughrani_wa_link(phone, tenant_name, unit_no, due_v, upi_id=""):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits

    qr_link = ""
    if upi_id:
      upi_uri = build_upi_uri(
          upi_id,
          payee_name="RAMAVAT HOME CARE",
          amount=due_v,
          note=f"{tenant_name} ({unit_no})",
      )
      qr_link = build_qr_image_url(upi_uri, size=250)

    msg = (
        f"*RAMAVAT HOME CARE - ઉઘરાણી / ભાડાની યાદી*\n"
        f"નમસ્તે *{tenant_name}* ({unit_no}),\n"
        f"તમારું બાકી ભાડું: *₹{due_v:,.0f}*\n"
        f"કૃપા કરીને સમયસર ચુકવણી કરશો.\n"
        f"{f'UPI ID: *{upi_id}*\n' if upi_id else ''}"
        f"{f'QR કોડ લિંક: {qr_link}' if qr_link else ''}"
    ).strip()
    enc = urllib.parse.quote(msg)
    return (
        f"https://api.whatsapp.com/send?phone={digits}&text={enc}"
        if digits
        else f"https://api.whatsapp.com/send?text={enc}"
    )

  def build_csv(tenants_rows, entries_rows):
    out = io.StringIO()
    w = csv.writer(out)
    t_map = {t[0]: (t[1], t[2], t[3], t[5]) for t in tenants_rows}
    w.writerow([
        "તારીખ",
        "ભાડુઆત",
        "મોબાઈલ",
        "રૂમ",
        "ડિપોઝીટ",
        "વર્ષ",
        "મહિનો",
        "ભાડું",
        "લાઈટ",
        "પાણી",
        "જમા",
        "બાકી",
        "માધ્યમ",
        "નોંધ",
    ])
    for (
        _,
        tid,
        yr_v,
        m_v,
        dt_s,
        r_v,
        l_v,
        w_v,
        p_v,
        d_v,
        md_s,
        rm_s,
    ) in entries_rows:
      tn, tp, tu, td = t_map.get(tid, ("", "", "", 0))
      w.writerow([
          dt_s,
          tn,
          tp,
          tu,
          td,
          yr_v,
          GUJARATI_MONTHS.get(m_v, m_v),
          r_v,
          l_v,
          w_v,
          p_v,
          d_v,
          md_s,
          rm_s,
      ])
    return out.getvalue().encode("utf-8-sig")

  def build_docx(tenants_rows, entries_rows, pct_rows, rojmel_rows=None):
    try:
      from docx import Document
    except ImportError:
      return None, "python-docx ઇન્સ્ટોલ નથી (requirements.txt માં python-docx ઉમેરો)."

    doc = Document()
    doc.add_heading("RAMAVAT HOME CARE - હિસાબ રિપોર્ટ", level=1)
    doc.add_paragraph(f"તારીખ: {today.strftime('%d/%m/%Y')}")

    doc.add_heading("ભાડુઆત યાદી", level=2)
    t_tbl = doc.add_table(rows=1, cols=5)
    hdr = t_tbl.rows[0].cells
    hdr[0].text = "ભાડુઆત"
    hdr[1].text = "રૂમ"
    hdr[2].text = "માસિક ભાડું"
    hdr[3].text = "ડિપોઝીટ"
    hdr[4].text = "મોબાઈલ"
    for t in tenants_rows:
      row_cells = t_tbl.add_row().cells
      row_cells[0].text = str(t[1])
      row_cells[1].text = str(t[3])
      row_cells[2].text = f"{float(t[4]):,.0f}"
      row_cells[3].text = f"{float(t[5]):,.0f}"
      row_cells[4].text = str(t[2] or "-")

    t_map = {t[0]: (t[1], t[3]) for t in tenants_rows}
    doc.add_heading("મહિનાવાર એન્ટ્રીઓ", level=2)
    e_tbl = doc.add_table(rows=1, cols=7)
    eh = e_tbl.rows[0].cells
    eh[0].text = "ભાડુઆત"
    eh[1].text = "મહિનો/વર્ષ"
    eh[2].text = "ભાડું+લાઈટ+પાણી"
    eh[3].text = "જમા"
    eh[4].text = "બાકી"
    eh[5].text = "માધ્યમ"
    eh[6].text = "તારીખ"
    for _, tid, yr_v, m_v, dt_s, r_v, l_v, w_v, p_v, d_v, md_s, _ in entries_rows:
      tn, tu = t_map.get(tid, ("", ""))
      rc = e_tbl.add_row().cells
      rc[0].text = f"{tn} ({tu})"
      rc[1].text = f"{GUJARATI_MONTHS.get(m_v, m_v)} {yr_v}"
      rc[2].text = f"{float(r_v+l_v+w_v):,.0f}"
      rc[3].text = f"{float(p_v):,.0f}"
      rc[4].text = f"{float(d_v):,.0f}"
      rc[5].text = str(md_s)
      rc[6].text = str(dt_s)

    if pct_rows:
      doc.add_heading("% ગ્રાહકોનો હિસાબ", level=2)
      p_tbl = doc.add_table(rows=1, cols=5)
      ph = p_tbl.rows[0].cells
      ph[0].text = "ગ્રાહક"
      ph[1].text = "મૂળ રકમ"
      ph[2].text = "દર (%)"
      ph[3].text = "ગણતરી"
      ph[4].text = "મળેલ"
      for _, pnm, _, pam, prt, pcalc, prec, _, _ in pct_rows:
        rc = p_tbl.add_row().cells
        rc[0].text = str(pnm)
        rc[1].text = f"{float(pam):,.0f}"
        rc[2].text = f"{float(prt):g}%"
        rc[3].text = f"{float(pcalc):,.2f}"
        rc[4].text = f"{float(prec):,.2f}"

    if rojmel_rows:
      doc.add_heading("રોજમેળ / પર્સનલ ડાયરી (આવક / ખર્ચ)", level=2)
      r_tbl = doc.add_table(rows=1, cols=5)
      rh = r_tbl.rows[0].cells
      rh[0].text = "પ્રકાર"
      rh[1].text = "રકમ"
      rh[2].text = "તારીખ"
      rh[3].text = "માધ્યમ"
      rh[4].text = "વિગત"
      for _, rty, ram, rdt, rmd, rdet in rojmel_rows:
        rc = r_tbl.add_row().cells
        rc[0].text = str(rty)
        rc[1].text = f"{float(ram):,.0f}"
        rc[2].text = str(rdt)
        rc[3].text = str(rmd)
        rc[4].text = str(rdet or "-")

    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue(), None

  def build_pdf(tenants_rows, entries_rows):
    try:
      from reportlab.lib.pagesizes import A4
      from reportlab.pdfgen import canvas
    except ImportError:
      return None, "reportlab ઇન્સ્ટોલ નથી (requirements.txt માં reportlab ઉમેરો)."

    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    _, height = A4
    y = height - 45

    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, f"RAMAVAT HOME CARE - REPORT ({today.strftime('%d/%m/%Y')})")
    y -= 24

    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "Tenants:")
    y -= 16
    c.setFont("Helvetica", 10)
    for t in tenants_rows:
      if y < 60:
        c.showPage()
        y = height - 45
        c.setFont("Helvetica", 10)
      line = f"- ID:{t[0]} | {t[1]} | {t[3]} | Rent:{float(t[4]):,.0f} | Dep:{float(t[5]):,.0f}"
      c.drawString(45, y, line[:105])
      y -= 14

    y -= 10
    c.setFont("Helvetica-Bold", 11)
    if y < 60:
      c.showPage()
      y = height - 45
    c.drawString(40, y, "Entries:")
    y -= 16
    c.setFont("Helvetica", 10)
    t_map = {t[0]: t[1] for t in tenants_rows}
    for _, tid, yr_v, m_v, dt_s, r_v, l_v, w_v, p_v, d_v, md_s, _ in entries_rows:
      if y < 60:
        c.showPage()
        y = height - 45
        c.setFont("Helvetica", 10)
      tot_e = float(r_v + l_v + w_v)
      line = f"- {t_map.get(tid, '')} | {m_v}/{yr_v} ({dt_s}) | Bill:{tot_e:,.0f} | Paid:{float(p_v):,.0f} | Due:{float(d_v):,.0f} | {md_s}"
      c.drawString(45, y, line[:105])
      y -= 14

    c.save()
    return buf.getvalue(), None

  def restore_csv(csv_bytes):
    text = csv_bytes.decode("utf-8-sig", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    cnt = 0
    for row in reader:
      tn = (row.get("ભાડુઆત") or "").strip()
      tu = (row.get("રૂમ") or "").strip()
      if not tn or not tu:
        continue
      add_tenant_once(
          tn,
          row.get("મોબાઈલ") or "",
          tu,
          float(row.get("ભાડું") or 0),
          float(row.get("ડિપોઝીટ") or 0),
          row.get("તારીખ") or "",
          "CSV Restored",
      )
      t_lookup = {
          (t[1].strip(), t[3].strip()): t[0] for t in get_tenants()
      }
      tid = t_lookup.get((tn, tu))
      if tid:
        yr_v = int(float(row.get("વર્ષ") or today.year))
        m_txt = (row.get("મહિનો") or "").strip()
        m_v = next(
            (
                k
                for k, v in GUJARATI_MONTHS.items()
                if v == m_txt or str(k) == m_txt
            ),
            today.month,
        )
        ok, _ = add_month_entry_once(
            tid,
            yr_v,
            m_v,
            row.get("તારીખ") or today.strftime("%d/%m/%Y"),
            float(row.get("ભાડું") or 0),
            float(row.get("લાઈટ") or 0),
            float(row.get("પાણી") or 0),
            float(row.get("જમા") or 0),
            row.get("માધ્યમ") or PAY_MODES[0],
            row.get("નોંધ") or "",
            allow_update=True,
        )
        if ok:
          cnt += 1
    return cnt

  if "hc_msg" not in st.session_state:
    st.session_state.hc_msg = ""

  tenants = get_tenants()
  all_entries = get_entries()
  pct_rows = get_pct_customers()
  rojmel_rows = get_rojmel_entries()
  saved_upi = get_setting("default_upi_id", "ramavat990@oksbi")
  tot_due = sum(e[9] for e in all_entries)
  tot_paid = sum(e[8] for e in all_entries)
  tot_cash = sum(e[8] for e in all_entries if "રોકડ" in str(e[10]))
  tot_digital = sum(e[8] for e in all_entries if "રોકડ" not in str(e[10]))
  tot_dep = sum(t[5] for t in tenants)

  st.markdown(
      f"""
        <div class="ok-header">
            <div>
                <div class="ok-title">🧾 RAMAVAT HOME CARE</div>
                <div class="ok-sub">ભાડુઆત • Cash/UPI/NetBanking • ઉઘરાણી • QR • CSV/DOCX/PDF</div>
            </div>
            <div class="ok-badge">ભાડુઆત: {len(tenants)}</div>
        </div>
        <div class="ok-summary-box">
            <div class="ok-sum-row">
                <span class="ok-sum-lbl">કુલ બાકી ભાડું (Due)</span>
                <span class="ok-sum-due">₹{tot_due:,.2f}</span>
            </div>
            <div class="ok-sum-row">
                <span class="ok-sum-lbl">કુલ જમા ભાડું (Collected)</span>
                <span class="ok-sum-paid">₹{tot_paid:,.2f}</span>
            </div>
            <div class="ok-sum-row">
                <span class="ok-sum-lbl">💵 રોકડ જમા / 🏦 UPI & નેટબેંકિંગ</span>
                <span class="ok-sum-cf">₹{tot_cash:,.0f} / ₹{tot_digital:,.0f}</span>
            </div>
            <div class="ok-sum-row">
                <span class="ok-sum-lbl">કુલ ડિપોઝીટ (Deposit)</span>
                <span class="ok-sum-cf">₹{tot_dep:,.2f}</span>
            </div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  # General UPI ID & QR Code (saved in SQLite)
  with st.expander("💳 UPI ID & QR પેમેન્ટ (કાયમી સેટિંગ)"):
    u_col1, u_col2 = st.columns([2, 1])
    upi_val = u_col1.text_input(
        "તમારું UPI ID:",
        value=saved_upi,
        placeholder="દા.ત. ramavat990@oksbi",
        key="hc_global_upi",
    )
    gen_amt = u_col2.number_input(
        "રકમ (₹, 0 = ખુલ્લી):", min_value=0.0, value=0.0, step=500.0
    )
    if st.button("💾 UPI ID સેવ કરો"):
      set_setting("default_upi_id", upi_val)
      st.session_state.hc_msg = "✅ UPI ID સેવ થઈ ગઈ."
      st.rerun()

    active_upi = (upi_val or saved_upi).strip()
    if active_upi:
      gen_uri = build_upi_uri(
          active_upi,
          payee_name="RAMAVAT HOME CARE",
          amount=gen_amt,
          note="Rent / Payment",
      )
      st.image(
          build_qr_image_url(gen_uri, size=220),
          caption=f"UPI: {active_upi}",
          width=220,
      )
      st.code(active_upi, language=None)
      st.markdown(
          f'<a href="{gen_uri}" class="upi-btn-link">📲 UPI App માં ખોલો</a>',
          unsafe_allow_html=True,
      )
    else:
      st.caption("QR જોવા માટે ઉપર UPI ID લખો.")

  if st.session_state.hc_msg:
    st.info(st.session_state.hc_msg)
    st.session_state.hc_msg = ""

  tab_tenants, tab_rojmel, tab_pct, tab_add_t, tab_backup = st.tabs([
      "📒 ભાડુઆત હિસાબ",
      "📓 રોજમેળ ડાયરી",
      "📈 % ગ્રાહકો",
      "➕ વધારાના ભાડુઆત",
      "📄 CSV / DOCX / PDF",
  ])

  with tab_tenants:
    for t in tenants:
      t_id, t_name, t_phone, t_unit, t_rent, t_dep, t_start, t_notes, t_fix = t
      t_entries = get_entries(t_id)
      t_due_sum = sum(x[9] for x in t_entries)
      t_paid_sum = sum(x[8] for x in t_entries)
      t_cash_sum = sum(x[8] for x in t_entries if "રોકડ" in str(x[10]))
      t_bank_sum = sum(x[8] for x in t_entries if "રોકડ" not in str(x[10]))
      fix_lbl = " 🔒 [કોડમાં ફિક્સ]" if int(t_fix) == 1 else ""
      due_color = "#dc2626" if t_due_sum > 0 else "#15803d"
      phone_part = f" • 📞 {t_phone}" if t_phone else ""

      st.markdown(
          f"""
                <div class="ok-tenant-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div class="ok-t-name">👤 {t_name} ({t_unit}){fix_lbl}</div>
                        <div style="font-weight:900; color:{due_color} !important;">
                            બાકી: ₹{t_due_sum:,.0f}
                        </div>
                    </div>
                    <div class="ok-t-meta">
                        માસિક ભાડું: ₹{t_rent:,.0f} • ડિપોઝીટ: ₹{t_dep:,.0f} • જમા: ₹{t_paid_sum:,.0f}<br>
                        💵 રોકડ: ₹{t_cash_sum:,.0f} • 🏦 UPI/નેટબેંકિંગ: ₹{t_bank_sum:,.0f}{phone_part}
                    </div>
                </div>
                """,
          unsafe_allow_html=True,
      )

      with st.expander(f"📂 {t_name} ({t_unit}) નું ખાતું ખોલો"):
        # સીધું ઉઘરાણી મેસેજ બટન (એન્ટ્રી સેવ કર્યા વગર પણ કામ કરે)
        ughrani_amt = float(t_due_sum) if t_due_sum > 0 else float(t_rent)
        ughrani_wa = make_ughrani_wa_link(
            t_phone, t_name, t_unit, ughrani_amt, upi_id=saved_upi
        )
        st.markdown(
            f'<a href="{ughrani_wa}" target="_blank" class="wa-btn-link">📲 WhatsApp પર ઉઘરાણી મેસેજ મોકલો (₹{ughrani_amt:,.0f})</a>',
            unsafe_allow_html=True,
        )

        # QR toggle (nested expander ટાળવા માટે)
        if saved_upi and st.checkbox(
            f"💳 બાકી ભાડાનો QR બતાવો (₹{ughrani_amt:,.0f})",
            key=f"qr_chk_{t_id}",
        ):
          t_upi_uri = build_upi_uri(
              saved_upi,
              payee_name="RAMAVAT HOME CARE",
              amount=ughrani_amt,
              note=f"{t_name} ({t_unit})",
          )
          st.markdown('<div class="ok-qr-box">', unsafe_allow_html=True)
          st.image(
              build_qr_image_url(t_upi_uri, size=200),
              caption=f"UPI: {saved_upi}",
              width=200,
          )
          st.code(saved_upi, language=None)
          st.markdown(
              f'<a href="{t_upi_uri}" class="upi-btn-link">📲 UPI App માં પેમેન્ટ ખોલો</a>',
              unsafe_allow_html=True,
          )
          st.markdown("</div>", unsafe_allow_html=True)

        with st.form(f"new_m_entry_{t_id}", clear_on_submit=True):
          st.markdown("**➕ નવા મહિનાની એન્ટ્રી (મહિનામાં 1 જ વાર)**")
          c1, c2, c3 = st.columns(3)
          m_sel = c1.selectbox(
              "મહિનો:",
              list(GUJARATI_MONTHS.keys()),
              index=today.month - 1,
              format_func=lambda k: GUJARATI_MONTHS[k],
              key=f"ms_{t_id}",
          )
          y_sel = c2.selectbox(
              "વર્ષ:", [2024, 2025, 2026, 2027, 2028], index=2, key=f"ys_{t_id}"
          )
          dt_in = c3.text_input(
              "તારીખ:", value=today.strftime("%d/%m/%Y"), key=f"dt_{t_id}"
          )

          r1, r2, r3, r4 = st.columns(4)
          r_in = r1.number_input(
              "ભાડું (₹):", value=float(t_rent), step=100.0, key=f"rn_{t_id}"
          )
          l_in = r2.number_input(
              "લાઈટ (₹):", value=0.0, step=50.0, key=f"ln_{t_id}"
          )
          w_in = r3.number_input(
              "પાણી (₹):", value=0.0, step=50.0, key=f"wn_{t_id}"
          )
          p_in = r4.number_input(
              "જમા રકમ (₹):", value=float(t_rent), step=100.0, key=f"pn_{t_id}"
          )

          m_mode = st.selectbox(
              "ચુકવણી માધ્યમ (એન્ટ્રી સાથે જ સેવ થશે):",
              PAY_MODES,
              key=f"md_{t_id}",
          )
          rm_txt = st.text_input("નોંધ / વિગત:", key=f"rm_{t_id}")

          if st.form_submit_button(
              "✅ મહિનાની એન્ટ્રી સેવ કરો", use_container_width=True
          ):
            ok_e, msg_e = add_month_entry_once(
                t_id,
                y_sel,
                m_sel,
                dt_in,
                r_in,
                l_in,
                w_in,
                p_in,
                m_mode,
                rm_txt,
                allow_update=False,
            )
            st.session_state.hc_msg = msg_e
            st.rerun()

        st.divider()
        st.markdown("**📜 એન્ટ્રીઓ (Delete બટન સાથે)**")
        if not t_entries:
          st.caption("હજી કોઈ મહિનાની એન્ટ્રી નથી.")
        else:
          for e in t_entries:
            e_id, _, e_yr, e_m, e_dt, e_r, e_l, e_w, e_p, e_d, e_md, e_rm = e
            e_tot = e_r + e_l + e_w
            m_name = GUJARATI_MONTHS.get(e_m, str(e_m))
            rm_part = f"<br>📝 {e_rm}" if e_rm else ""
            st.markdown(
                f"""
                                <div class="ok-entry-card">
                                    <b>{m_name} {e_yr}</b> • 📅 {e_dt} • <b>({e_md})</b><br>
                                    ભાડું: ₹{e_r:,.0f} + લાઈટ: ₹{e_l:,.0f} + પાણી: ₹{e_w:,.0f} = <b>કુલ ₹{e_tot:,.0f}</b><br>
                                    ✅ જમા: <b>₹{e_p:,.0f}</b> &nbsp;|&nbsp; ❌ બાકી: <b>₹{e_d:,.0f}</b>{rm_part}
                                </div>
                                """,
                unsafe_allow_html=True,
            )
            b_wa, b_del = st.columns([2, 1])
            wa_u = make_wa_link(
                t_phone,
                t_name,
                t_unit,
                m_name,
                e_yr,
                e_p,
                e_d,
                e_tot,
                pay_mode=e_md,
                upi_id=saved_upi,
            )
            b_wa.markdown(
                f'<a href="{wa_u}" target="_blank" class="wa-btn-link">💬 WhatsApp બિલ</a>',
                unsafe_allow_html=True,
            )
            if b_del.button(
                "🗑️ Delete", key=f"del_e_{e_id}", use_container_width=True
            ):
              delete_entry(e_id)
              st.session_state.hc_msg = (
                  f"🗑️ {m_name} {e_yr} ની એન્ટ્રી ડિલીટ થઈ ગઈ."
              )
              st.rerun()

        if int(t_fix) == 0:
          if st.button(
              f"🗑️ {t_name} ડિલીટ કરો",
              key=f"del_t_{t_id}",
              use_container_width=True,
          ):
            _, m_del = delete_non_fixed_tenant(t_id)
            st.session_state.hc_msg = m_del
            st.rerun()

  with tab_rojmel:
    st.markdown("### 📓 રોજમેળ / પર્સનલ ડાયરી (આવક & ખર્ચ)")
    tot_avk = sum(float(r[2]) for r in rojmel_rows if str(r[1]) == "આવક")
    tot_khr = sum(float(r[2]) for r in rojmel_rows if str(r[1]) == "ખર્ચ")
    bal_hand = tot_avk - tot_khr
    bal_col = "#15803d" if bal_hand >= 0 else "#dc2626"

    st.markdown(
        f"""
            <div class="ok-summary-box">
                <div class="ok-sum-row">
                    <span class="ok-sum-lbl">કુલ આવક (+)</span>
                    <span class="ok-sum-paid">₹{tot_avk:,.2f}</span>
                </div>
                <div class="ok-sum-row">
                    <span class="ok-sum-lbl">કુલ ખર્ચ (-)</span>
                    <span class="ok-sum-due">₹{tot_khr:,.2f}</span>
                </div>
                <div class="ok-sum-row">
                    <span class="ok-sum-lbl">ચોખ્ખી બચત / બેલેન્સ</span>
                    <span style="font-size:16px; font-weight:900; color:{bal_col} !important;">₹{bal_hand:,.2f}</span>
                </div>
            </div>
            """,
        unsafe_allow_html=True,
    )

    with st.form("rojmel_form", clear_on_submit=True):
      rc1, rc2, rc3 = st.columns(3)
      r_type = rc1.selectbox("પ્રકાર *:", ["ખર્ચ", "આવક"])
      r_amt = rc2.number_input("રકમ (₹) *:", min_value=0.0, step=50.0)
      r_dt = rc3.text_input("તારીખ:", value=today.strftime("%d/%m/%Y"))
      r_md = st.selectbox("માધ્યમ:", PAY_MODES)
      r_det = st.text_input(
          "વિગત / નોંધ:",
          placeholder="દા.ત. ઘરખર્ચ, પેટ્રોલ, આવક, અન્ય...",
      )
      if st.form_submit_button(
          "✅ રોજમેળ એન્ટ્રી સેવ કરો", use_container_width=True
      ):
        if r_amt > 0:
          add_rojmel_entry(r_type, r_amt, r_dt, r_md, r_det)
          st.session_state.hc_msg = f"✅ {r_type} (₹{r_amt:,.0f}) ડાયરીમાં સેવ થઈ."
          st.rerun()
        else:
          st.error("રકમ 0 કરતા વધુ લખો.")

    if not rojmel_rows:
      st.caption("હજી કોઈ રોજમેળ એન્ટ્રી નથી.")
    else:
      for rid, rty, ram, rdt, rmd, rdet in rojmel_rows:
        sign = "+" if str(rty) == "આવક" else "-"
        t_col = "#15803d" if str(rty) == "આવક" else "#dc2626"
        det_part = f"<br>📝 {rdet}" if rdet else ""
        st.markdown(
            f"""
                <div class="ok-entry-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <b>{rty}</b> • 📅 {rdt} • ({rmd})
                        <span style="font-weight:900; color:{t_col} !important;">{sign}₹{float(ram):,.2f}</span>
                    </div>
                    {det_part}
                </div>
                """,
            unsafe_allow_html=True,
        )
        if st.button("🗑️ Delete", key=f"del_rml_{rid}"):
          delete_rojmel_entry(rid)
          st.session_state.hc_msg = "🗑️ રોજમેળ એન્ટ્રી ડિલીટ થઈ ગઈ."
          st.rerun()

  with tab_pct:
    st.markdown("### 📈 % વાળા ગ્રાહકોનો હિસાબ")
    with st.form("pct_form", clear_on_submit=True):
      pc1, pc2 = st.columns(2)
      c_nm = pc1.text_input("ગ્રાહકનું નામ *:")
      c_ph = pc2.text_input("મોબાઈલ નંબર:")
      pc3, pc4, pc5 = st.columns(3)
      p_amt = pc3.number_input("મૂળ રકમ (₹) *:", min_value=0.0, step=1000.0)
      p_rt = pc4.number_input(
          "ટકા / દર (%):", min_value=0.0, step=0.25, value=2.0
      )
      rec_a = pc5.number_input("મળેલ રકમ (₹):", min_value=0.0, step=100.0)
      c_dt = st.text_input("તારીખ:", value=today.strftime("%d/%m/%Y"))
      c_rm = st.text_input("નોંધ:")
      if st.form_submit_button(
          "✅ % ગ્રાહક એન્ટ્રી સેવ કરો", use_container_width=True
      ):
        if c_nm.strip():
          add_pct_customer(c_nm, c_ph, p_amt, p_rt, rec_a, c_dt, c_rm)
          st.session_state.hc_msg = f"✅ '{c_nm.strip()}' ની % એન્ટ્રી સેવ થઈ."
          st.rerun()
        else:
          st.error("ગ્રાહકનું નામ લખો.")

    if not pct_rows:
      st.caption("હજી કોઈ % ગ્રાહકની એન્ટ્રી નથી.")
    else:
      for pid, pnm, pph, pam, prt, pcalc, prec, pdt, prm in pct_rows:
        ph_part = f" • 📞 {pph}" if pph else ""
        rm_part = f"<br>📝 {prm}" if prm else ""
        st.markdown(
            f"""
                <div class="ok-entry-card">
                    <b>👤 {pnm}</b> • 📅 {pdt}{ph_part}<br>
                    મૂળ: <b>₹{pam:,.0f}</b> • દર: <b>{prt:g}%</b> • ગણતરી: <b>₹{pcalc:,.2f}</b> • મળેલ: <b>₹{prec:,.2f}</b>{rm_part}
                </div>
                """,
            unsafe_allow_html=True,
        )
        if st.button("🗑️ Delete", key=f"del_pct_{pid}"):
          delete_pct_customer(pid)
          st.session_state.hc_msg = "🗑️ % એન્ટ્રી ડિલીટ થઈ ગઈ."
          st.rerun()

  with tab_add_t:
    st.markdown("### ➕ વધારાના ભાડુઆત ઉમેરો (એક જ વાર)")
    st.caption(
        "અહીંથી ભાડુઆત ઉમેર્યા પછી તરત જ '📄 CSV / DOCX / PDF' ટેબમાંથી ફાઈલ"
        " ડાઉનલોડ કરી લો."
    )
    with st.form("add_t_once", clear_on_submit=True):
      a_name = st.text_input("ભાડુઆતનું નામ *:")
      a_unit = st.text_input("રૂમ / મકાન નંબર *:")
      a_phone = st.text_input("મોબાઈલ:")
      a_rent = st.number_input("માસિક ભાડું (₹) *:", min_value=0.0, step=100.0)
      a_dep = st.number_input("ડિપોઝીટ (₹):", min_value=0.0, step=500.0)
      a_dt = st.text_input("તારીખ:", value=today.strftime("%d/%m/%Y"))
      a_note = st.text_input("નોંધ:")
      if st.form_submit_button(
          "✅ ભાડુઆત સેવ કરો (1 જ વાર)", use_container_width=True
      ):
        ok_t, msg_t = add_tenant_once(
            a_name, a_phone, a_unit, a_rent, a_dep, a_dt, a_note
        )
        st.session_state.hc_msg = msg_t
        st.rerun()

  with tab_backup:
    st.markdown("### 📄 CSV / DOCX / PDF ડાઉનલોડ & CSV રિસ્ટોર")

    st.download_button(
        label="📥 CSV બેકઅપ ડાઉનલોડ કરો (.csv)",
        data=build_csv(tenants, all_entries),
        file_name="RAMAVAT_HOME_CARE_BACKUP.csv",
        mime="text/csv",
        use_container_width=True,
    )

    docx_bytes, docx_err = build_docx(tenants, all_entries, pct_rows, rojmel_rows)
    if docx_bytes:
      st.download_button(
          label="📝 DOCX રિપોર્ટ ડાઉનલોડ કરો (.docx)",
          data=docx_bytes,
          file_name="RAMAVAT_HOME_CARE_REPORT.docx",
          mime=(
              "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
          ),
          use_container_width=True,
      )
    else:
      st.caption(f"DOCX નોંધ: {docx_err}")

    pdf_bytes, pdf_err = build_pdf(tenants, all_entries)
    if pdf_bytes:
      st.download_button(
          label="📕 PDF રિપોર્ટ ડાઉનલોડ કરો (.pdf)",
          data=pdf_bytes,
          file_name="RAMAVAT_HOME_CARE_REPORT.pdf",
          mime="application/pdf",
          use_container_width=True,
      )
    else:
      st.caption(f"PDF નોંધ: {pdf_err}")

    st.divider()
    up_f = st.file_uploader("CSV બેકઅપ ફાઈલ અપલોડ કરીને રિસ્ટોર કરો:", type=["csv"])
    if up_f and st.button("✅ CSV ડેટા રિસ્ટોર કરો", use_container_width=True):
      n_r = restore_csv(up_f.read())
      st.session_state.hc_msg = f"✅ {n_r} એન્ટ્રી રિસ્ટોર થઈ ગઈ!"
      st.rerun()


if __name__ == "__main__":
  st.set_page_config(page_title="RAMAVAT HOME CARE", layout="wide")
  run_home_care()
