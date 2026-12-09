import csv
import datetime
import io
import sqlite3
import urllib.parse
import streamlit as st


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

        /* Green Ledger Header (OkCredit-inspired clean style) */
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

        /* Summary Box (Net Balance / Due / Collected) */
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

        /* Tenant Row Card */
        .ok-tenant-card {
            background-color: #ffffff;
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

        /* Entry Box */
        .ok-entry-card {
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 12px;
            padding: 10px 12px;
            margin-bottom: 6px;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
            background-color: #ffffff;
            padding: 6px;
            border-radius: 12px;
            border: 1px solid #cbd5e1;
            margin-bottom: 10px;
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
        </style>
        """,
      unsafe_allow_html=True,
  )

  DB_FILE = "ramavat_home_care_ok.db"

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
                    pay_mode TEXT NOT NULL DEFAULT 'રોકડ',
                    remark TEXT NOT NULL DEFAULT '',
                    UNIQUE(tenant_id, entry_year, month_num),
                    FOREIGN KEY (tenant_id) REFERENCES tenants (id) ON DELETE CASCADE
                )
            """)

  init_db()

  def get_tenants():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
                SELECT id, tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes
                FROM tenants ORDER BY id ASC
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
                    (tenant_name, phone, unit_no, monthly_rent, deposit_amount, start_date, notes)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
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
          f"✅ '{t_name}' ({t_unit}) કાયમી લિસ્ટમાં ઉમેરાઈ ગયા (ફક્ત એક જ વાર).",
      )
    except sqlite3.IntegrityError:
      return (
          False,
          f"⚠️ '{t_name}' ({t_unit}) પહેલેથી એડ થયેલા છે! ભાડુઆત એક જ વાર એડ"
          " કરવાનો છે.",
      )

  def add_or_update_month_entry(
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
      allow_update_existing=False,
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
      if existing and not allow_update_existing:
        return (
            False,
            f"⚠️ {m_lbl} {entry_year} ની એન્ટ્રી પહેલેથી બનેલી છે! મહિનામાં એક"
            " જ એન્ટ્રી બને છે.",
        )

      if existing and allow_update_existing:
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
                str(pay_mode or "રોકડ"),
                str(remark or "").strip(),
                int(existing[0]),
            ),
        )
        return True, f"✅ {m_lbl} {entry_year} ની એન્ટ્રી અપડેટ થઈ ગઈ."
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
                str(pay_mode or "રોકડ"),
                str(remark or "").strip(),
            ),
        )
        return True, f"✅ {m_lbl} {entry_year} ની એન્ટ્રી સેવ થઈ ગઈ."

  def get_entries(tenant_id=None, year_filter=None):
    with get_conn() as conn:
      c = conn.cursor()
      if tenant_id and year_filter and year_filter != "બધા વર્ષો":
        c.execute(
            """
                    SELECT id, tenant_id, entry_year, month_num, entry_date, rent_amt, light_amt, water_amt,
                           paid_amt, due_amt, pay_mode, remark
                    FROM rent_entries WHERE tenant_id = ? AND entry_year = ?
                    ORDER BY entry_year DESC, month_num DESC, id DESC
                """,
            (int(tenant_id), int(year_filter)),
        )
      elif tenant_id:
        c.execute(
            """
                    SELECT id, tenant_id, entry_year, month_num, entry_date, rent_amt, light_amt, water_amt,
                           paid_amt, due_amt, pay_mode, remark
                    FROM rent_entries WHERE tenant_id = ?
                    ORDER BY entry_year DESC, month_num DESC, id DESC
                """,
            (int(tenant_id),),
        )
      elif year_filter and year_filter != "બધા વર્ષો":
        c.execute(
            """
                    SELECT id, tenant_id, entry_year, month_num, entry_date, rent_amt, light_amt, water_amt,
                           paid_amt, due_amt, pay_mode, remark
                    FROM rent_entries WHERE entry_year = ?
                    ORDER BY entry_year DESC, month_num DESC, id DESC
                """,
            (int(year_filter),),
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

  def delete_tenant(tenant_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          "DELETE FROM rent_entries WHERE tenant_id = ?", (int(tenant_id),)
      )
      c.execute("DELETE FROM tenants WHERE id = ?", (int(tenant_id),))

  def make_wa_link(
      phone, tenant_name, unit_no, m_lbl, yr_v, paid_v, due_v, total_v
  ):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    msg = (
        f"*RAMAVAT HOME CARE* - બિલ / હિસાબ ({m_lbl} {yr_v})\n"
        f"ભાડુઆત: {tenant_name} (રૂમ: {unit_no})\n"
        f"કુલ બિલ: ₹{total_v:,.0f}\n"
        f"જમા રકમ: ₹{paid_v:,.0f}\n"
        f"બાકી રકમ: ₹{due_v:,.0f}"
    )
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
        ok, _ = add_or_update_month_entry(
            tid,
            yr_v,
            m_v,
            row.get("તારીખ") or today.strftime("%d/%m/%Y"),
            float(row.get("ભાડું") or 0),
            float(row.get("લાઈટ") or 0),
            float(row.get("પાણી") or 0),
            float(row.get("જમા") or 0),
            row.get("માધ્યમ") or "રોકડ",
            row.get("નોંધ") or "",
            allow_update_existing=True,
        )
        if ok:
          cnt += 1
    return cnt

  if "hc_msg" not in st.session_state:
    st.session_state.hc_msg = ""

  tenants = get_tenants()
  all_entries = get_entries()
  tot_due = sum(e[9] for e in all_entries)
  tot_paid = sum(e[8] for e in all_entries)
  tot_dep = sum(t[5] for t in tenants)

  st.markdown(
      f"""
        <div class="ok-header">
            <div>
                <div class="ok-title">🧾 RAMAVAT HOME CARE</div>
                <div class="ok-sub">ભાડુઆત ખાતું • ભાડું / લાઈટ / પાણી • મહિનામાં 1 એન્ટ્રી</div>
            </div>
            <div class="ok-badge">ભાડુઆત: {len(tenants)}</div>
        </div>
        <div class="ok-summary-box">
            <div class="ok-sum-row">
                <span class="ok-sum-lbl">કુલ બાકી લેણું (Due)</span>
                <span class="ok-sum-due">₹{tot_due:,.2f}</span>
            </div>
            <div class="ok-sum-row">
                <span class="ok-sum-lbl">કુલ જમા મળેલ (Collected)</span>
                <span class="ok-sum-paid">₹{tot_paid:,.2f}</span>
            </div>
            <div class="ok-sum-row">
                <span class="ok-sum-lbl">કુલ ડિપોઝીટ (Deposit)</span>
                <span class="ok-sum-cf">₹{tot_dep:,.2f}</span>
            </div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  if st.session_state.hc_msg:
    st.info(st.session_state.hc_msg)
    st.session_state.hc_msg = ""

  tab_tenants, tab_add_tenant, tab_backup = st.tabs([
      "📒 ભાડુઆત & હિસાબ",
      "➕ ભાડુઆત એડ (1 જ વાર)",
      "☁️ બેકઅપ & રિસ્ટોર",
  ])

  with tab_tenants:
    if not tenants:
      st.warning(
          "હજી કોઈ ભાડુઆત એડ નથી. '➕ ભાડુઆત એડ (1 જ વાર)' ટેબમાં જઈને"
          " ભાડુઆત ઉમેરો."
      )
    else:
      for t in tenants:
        t_id, t_name, t_phone, t_unit, t_rent, t_dep, t_start, t_notes = t
        t_entries = get_entries(t_id, None)
        t_due_sum = sum(x[9] for x in t_entries)
        t_paid_sum = sum(x[8] for x in t_entries)

        st.markdown(
            f"""
                <div class="ok-tenant-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div class="ok-t-name">👤 {t_name} ({t_unit})</div>
                        <div style="font-weight:900; color:{'#dc2626' if t_due_sum > 0 else '#15803d'} !important;">
                            બાકી: ₹{t_due_sum:,.0f}
                        </div>
                    </div>
                    <div class="ok-t-meta">
                        માસિક ભાડું: ₹{t_rent:,.0f} • ડિપોઝીટ: ₹{t_dep:,.0f} • જમા: ₹{t_paid_sum:,.0f}
                        {(' • 📞 ' + t_phone) if t_phone else ''}
                    </div>
                </div>
                """,
            unsafe_allow_html=True,
        )

        with st.expander(f"📂 {t_name} ({t_unit}) નું ખાતું ખોલો / એન્ટ્રી કરો"):
          # New month entry (only 1 per month-year)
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
                "જમા રકમ (₹):",
                value=float(t_rent),
                step=100.0,
                key=f"pn_{t_id}",
            )

            m_mode = st.selectbox(
                "માધ્યમ:", ["રોકડ", "UPI / GPay", "બેંક / ચેક"], key=f"md_{t_id}"
            )
            rm_txt = st.text_input("નોંધ / વિગત:", key=f"rm_{t_id}")

            if st.form_submit_button(
                "✅ મહિનાની એન્ટ્રી સેવ કરો", use_container_width=True
            ):
              ok_e, msg_e = add_or_update_month_entry(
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
                  allow_update_existing=False,
              )
              st.session_state.hc_msg = msg_e
              st.rerun()

          st.divider()
          st.markdown("**📜 જૂની એન્ટ્રીઓ (Delete બટન સાથે)**")
          if not t_entries:
            st.caption("હજી કોઈ મહિનાની એન્ટ્રી નથી.")
          else:
            for e in t_entries:
              (
                  e_id,
                  _,
                  e_yr,
                  e_m,
                  e_dt,
                  e_r,
                  e_l,
                  e_w,
                  e_p,
                  e_d,
                  e_md,
                  e_rm,
              ) = e
              e_tot = e_r + e_l + e_w
              m_name = GUJARATI_MONTHS.get(e_m, str(e_m))
              st.markdown(
                  f"""
                                <div class="ok-entry-card">
                                    <b>{m_name} {e_yr}</b> • 📅 {e_dt} • ({e_md})<br>
                                    ભાડું: ₹{e_r:,.0f} + લાઈટ: ₹{e_l:,.0f} + પાણી: ₹{e_w:,.0f} = <b>કુલ ₹{e_tot:,.0f}</b><br>
                                    ✅ જમા: <b>₹{e_p:,.0f}</b> &nbsp;|&nbsp; ❌ બાકી: <b>₹{e_d:,.0f}</b>
                                    {('<br>📝 ' + e_rm) if e_rm else ''}
                                </div>
                                """,
                  unsafe_allow_html=True,
              )
              b_wa, b_del = st.columns([2, 1])
              wa_u = make_wa_link(
                  t_phone, t_name, t_unit, m_name, e_yr, e_p, e_d, e_tot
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

          with st.expander("🔒 આ ભાડુઆતને કાયમી ડિલીટ કરવો છે?"):
            if st.button(
                f"🗑️ {t_name} ({t_unit}) કાયમી ડિલીટ કરો",
                key=f"del_t_{t_id}",
                use_container_width=True,
            ):
              delete_tenant(t_id)
              st.session_state.hc_msg = f"'{t_name}' ડિલીટ થઈ ગયા."
              st.rerun()

  with tab_add_tenant:
    st.markdown("### ➕ નવા ભાડુઆત ઉમેરો (ફક્ત એક જ વાર)")
    st.caption(
        "યાદ રાખો: એક જ નામ અને રૂમ નંબર ફરીથી એડ નહીં થાય (એક જ વાર એડ"
        " કરવાનો)."
    )
    with st.form("add_tenant_once_form", clear_on_submit=True):
      a_name = st.text_input(
          "ભાડુઆતનું પૂરું નામ *:",
          placeholder="દા.ત. કિશોરભાઈ દેવજી ભાઈ કેરવાળીયા",
      )
      a_unit = st.text_input(
          "મકાન / રૂમ નંબર *:", placeholder="દા.ત. રૂમ નં. 2 / વિશ્વકર્મા સો."
      )
      a_phone = st.text_input("મોબાઈલ નંબર:", placeholder="10 અંક")
      a_rent = st.number_input(
          "માસિક ભાડું (₹) *:", min_value=0.0, step=100.0
      )
      a_dep = st.number_input("ડિપોઝીટ (₹):", min_value=0.0, step=500.0)
      a_dt = st.text_input("શરૂઆત તારીખ:", value=today.strftime("%d/%m/%Y"))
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
    st.markdown("### ☁️ બેકઅપ & રિસ્ટોર (CSV)")
    st.download_button(
        label="📥 બધો ડેટા CSV બેકઅપ ડાઉનલોડ કરો",
        data=build_csv(tenants, all_entries),
        file_name="RAMAVAT_HOME_CARE_BACKUP.csv",
        mime="text/csv",
        use_container_width=True,
    )
    up_file = st.file_uploader(
        "CSV બેકઅપ ફાઈલ અપલોડ કરીને રિસ્ટોર કરો:", type=["csv"]
    )
    if up_file and st.button("✅ ડેટા રિસ્ટોર કરો", use_container_width=True):
      n_rest = restore_csv(up_file.read())
      st.session_state.hc_msg = f"✅ {n_rest} એન્ટ્રી રિસ્ટોર થઈ ગઈ!"
      st.rerun()
