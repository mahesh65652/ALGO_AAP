import datetime
import sqlite3
import urllib.parse
import streamlit as st


def run_ramavat_bazar():
  today = datetime.date.today()

  # --- GimBooks Inspired Clean UI CSS ---
  st.markdown(
      """
        <style>
        html, body, .stApp {
            background-color: #f4f6fb !important;
            color: #0f172a !important;
            font-family: 'Segoe UI', Roboto, sans-serif;
            overflow-x: hidden !important;
        }
        h1, h2, h3, h4, h5, h6, p, span, label, div {
            color: #0f172a !important;
        }
        .gb-header {
            background: linear-gradient(135deg, #facc15 0%, #eab308 100%);
            padding: 16px 18px;
            border-radius: 16px;
            margin-bottom: 14px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 4px solid #0f172a;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.12);
        }
        .gb-brand {
            font-size: 20px;
            font-weight: 900;
            color: #0f172a !important;
        }
        .gb-sub {
            font-size: 12.5px;
            color: #1e293b !important;
            font-weight: 700;
            margin-top: 2px;
        }
        .gb-pill {
            background: #0f172a;
            color: #facc15 !important;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 900;
            white-space: nowrap;
        }
        .gb-card {
            background-color: #ffffff;
            border: 1.5px solid #cbd5e1;
            border-radius: 14px;
            padding: 14px;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
        }
        .gb-metric-title {
            font-size: 13px;
            font-weight: 800;
            color: #475569 !important;
        }
        .gb-metric-val {
            font-size: 22px;
            font-weight: 900;
            color: #0f172a !important;
            margin-top: 4px;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
            background-color: #ffffff;
            padding: 6px;
            border-radius: 12px;
            border: 1px solid #cbd5e1;
            margin-bottom: 10px;
            overflow-x: auto;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 9px !important;
            font-weight: 900 !important;
            font-size: 13px !important;
            padding: 8px 12px !important;
            color: #0f172a !important;
        }
        .stTabs [aria-selected="true"] {
            background-color: #0f172a !important;
            color: #facc15 !important;
        }
        .stTabs [aria-selected="true"] p,
        .stTabs [aria-selected="true"] span {
            color: #facc15 !important;
        }
        .stButton > button, .stFormSubmitButton > button {
            background-color: #0f172a !important;
            color: #ffffff !important;
            font-weight: 900 !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 42px !important;
        }
        .stButton > button p, .stFormSubmitButton > button p,
        .stButton > button span, .stFormSubmitButton > button span {
            color: #ffffff !important;
            font-weight: 900 !important;
        }
        .wa-share-btn {
            display: block;
            text-align: center;
            background-color: #16a34a;
            color: #ffffff !important;
            padding: 9px 10px;
            border-radius: 10px;
            font-weight: 900;
            font-size: 13px;
            text-decoration: none;
            margin-top: 8px;
        }
        .inv-box {
            background: #ffffff;
            border: 2px solid #0f172a;
            border-radius: 10px;
            padding: 14px;
            margin-top: 8px;
        }
        </style>
        """,
      unsafe_allow_html=True,
  )

  DB_FILE = "ramavat_billing.db"

  def get_conn():
    return sqlite3.connect(DB_FILE)

  def init_db():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
                CREATE TABLE IF NOT EXISTS parties (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT DEFAULT '',
                    gstin TEXT DEFAULT '',
                    address TEXT DEFAULT '',
                    party_type TEXT DEFAULT 'Customer'
                )
            """)
      c.execute("""
                CREATE TABLE IF NOT EXISTS inventory (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    item_name TEXT NOT NULL,
                    hsn TEXT DEFAULT '',
                    rate REAL NOT NULL DEFAULT 0,
                    gst_pct REAL NOT NULL DEFAULT 18,
                    stock_qty REAL NOT NULL DEFAULT 0
                )
            """)
      c.execute("""
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    doc_type TEXT NOT NULL,
                    doc_no TEXT NOT NULL,
                    doc_date TEXT NOT NULL,
                    party_name TEXT NOT NULL,
                    party_phone TEXT DEFAULT '',
                    party_gstin TEXT DEFAULT '',
                    item_name TEXT NOT NULL,
                    qty REAL NOT NULL DEFAULT 1,
                    rate REAL NOT NULL DEFAULT 0,
                    taxable REAL NOT NULL DEFAULT 0,
                    gst_pct REAL NOT NULL DEFAULT 0,
                    cgst REAL NOT NULL DEFAULT 0,
                    sgst REAL NOT NULL DEFAULT 0,
                    total REAL NOT NULL DEFAULT 0
                )
            """)

  init_db()

  def build_whatsapp_bill(
      doc_type, doc_no, doc_date, party, phone, item, qty, rate, cgst, sgst, total
  ):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    text = (
        f"*RAMAVAT BILLING - {doc_type.upper()}*\n"
        f"નંબર: {doc_no} | તારીખ: {doc_date}\n"
        f"પાર્ટી: {party}\n"
        f"-------------------\n"
        f"આઈટમ: {item}\n"
        f"જથ્થો: {qty} x ₹{rate:,.2f}\n"
        f"CGST: ₹{cgst:,.2f} | SGST: ₹{sgst:,.2f}\n"
        f"*કુલ રકમ: ₹{total:,.2f}*\n"
        f"-------------------\n"
        f"આભાર!"
    )
    enc = urllib.parse.quote(text)
    return (
        f"https://api.whatsapp.com/send?phone={digits}&text={enc}"
        if digits
        else f"https://api.whatsapp.com/send?text={enc}"
    )

  # --- Header ---
  with get_conn() as conn:
    c = conn.cursor()
    c.execute(
        "SELECT COALESCE(SUM(total), 0) FROM documents WHERE doc_type='Invoice'"
    )
    total_sales = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM documents")
    total_docs = c.fetchone()[0]

  st.markdown(
      f"""
        <div class="gb-header">
            <div>
                <div class="gb-brand">🧾 RAMAVAT BILLING</div>
                <div class="gb-sub">GST Invoice • Quotation • Inventory • Reports</div>
            </div>
            <div class="gb-pill">કુલ બિલ: {total_docs}</div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  # --- Top Summary Cards ---
  m1, m2 = st.columns(2)
  with m1:
    st.markdown(
        f"""
            <div class="gb-card">
                <div class="gb-metric-title">💰 કુલ વેચાણ (Invoices)</div>
                <div class="gb-metric-val">₹{total_sales:,.2f}</div>
            </div>
            """,
        unsafe_allow_html=True,
    )
  with m2:
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("SELECT COUNT(*) FROM inventory")
      inv_cnt = c.fetchone()[0]
    st.markdown(
        f"""
            <div class="gb-card">
                <div class="gb-metric-title">📦 સ્ટોક આઈટમ્સ (Inventory)</div>
                <div class="gb-metric-val">{inv_cnt}</div>
            </div>
            """,
        unsafe_allow_html=True,
    )

  # --- Main Tabs ---
  tab_inv, tab_stock, tab_party, tab_docs, tab_rep = st.tabs([
      "🧾 બિલ / કોટેશન",
      "📦 Inventory",
      "👥 Parties",
      "📂 બધા બિલ",
      "📊 Reports & GST",
  ])

  # 1. CREATE INVOICE / QUOTATION
  with tab_inv:
    st.markdown("### ➕ નવું Invoice / Quotation બનાવો")
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("SELECT name, phone, gstin FROM parties ORDER BY name")
      parties_list = c.fetchall()
      c.execute(
          "SELECT id, item_name, rate, gst_pct, stock_qty FROM inventory ORDER BY item_name"
      )
      items_list = c.fetchall()

    with st.form("create_doc_form", clear_on_submit=True):
      c1, c2 = st.columns(2)
      doc_type = c1.selectbox(
          "ડોક્યુમેન્ટ પ્રકાર:",
          ["Invoice", "Quotation", "Purchase", "Delivery Challan"],
      )
      doc_no = c2.text_input(
          "બિલ / કોટેશન નંબર:",
          value=f"{doc_type[:3].upper()}-{total_docs + 101}",
      )

      party_names = ["-- નવું નામ લખો --"] + [p[0] for p in parties_list]
      sel_party = st.selectbox("પાર્ટી પસંદ કરો:", party_names)
      p_name_manual = st.text_input(
          "અથવા પાર્ટીનું નામ લખો:", placeholder="દા.ત. રામ એન્ટરપ્રાઈઝ"
      )
      c3, c4 = st.columns(2)
      p_phone = c3.text_input("મોબાઈલ / WhatsApp નંબર:", placeholder="10 અંક")
      p_gstin = c4.text_input("GSTIN (જો હોય તો):", placeholder="24XXXXX...")

      item_names = ["-- નવી આઈટમ લખો --"] + [
          f"{it[1]} (₹{it[2]} | GST {it[3]}% | Stock: {it[4]})"
          for it in items_list
      ]
      sel_item = st.selectbox("આઈટમ પસંદ કરો:", item_names)
      i_name_manual = st.text_input("અથવા આઈટમનું નામ લખો:")

      c5, c6, c7 = st.columns(3)
      qty = c5.number_input("જથ્થો (Qty):", min_value=1.0, value=1.0, step=1.0)
      rate = c6.number_input("ભાવ (Rate ₹):", min_value=0.0, value=0.0, step=10.0)
      gst_pct = c7.selectbox("GST (%):", [0, 5, 12, 18, 28], index=3)

      if st.form_submit_button("✅ સેવ કરો અને બિલ બનાવો", use_container_width=True):
        final_party = (
            sel_party if sel_party != "-- નવું નામ લખો --" else p_name_manual.strip()
        )
        final_phone = p_phone.strip()
        final_gstin = p_gstin.strip()

        if sel_party != "-- નવું નામ લખો --":
          for p in parties_list:
            if p[0] == sel_party:
              final_phone = final_phone or p[1]
              final_gstin = final_gstin or p[2]

        inv_id = None
        if sel_item != "-- નવી આઈટમ લખો --":
          idx = item_names.index(sel_item) - 1
          inv_id, final_item, inv_rate, inv_gst, _ = items_list[idx]
          if rate == 0:
            rate = float(inv_rate)
          gst_pct = float(inv_gst)
        else:
          final_item = i_name_manual.strip()

        if not final_party or not final_item:
          st.error("❌ કૃપા કરીને પાર્ટી અને આઈટમનું નામ લખો.")
        else:
          taxable = qty * rate
          cgst = taxable * (gst_pct / 200.0)
          sgst = taxable * (gst_pct / 200.0)
          grand_total = taxable + cgst + sgst
          dt_str = today.strftime("%d/%m/%Y")

          with get_conn() as conn:
            c = conn.cursor()
            c.execute(
                """
                            INSERT INTO documents
                            (doc_type, doc_no, doc_date, party_name, party_phone, party_gstin,
                             item_name, qty, rate, taxable, gst_pct, cgst, sgst, total)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                (
                    doc_type,
                    doc_no,
                    dt_str,
                    final_party,
                    final_phone,
                    final_gstin,
                    final_item,
                    qty,
                    rate,
                    taxable,
                    gst_pct,
                    cgst,
                    sgst,
                    grand_total,
                ),
            )
            # Auto-update stock on Invoice/Purchase
            if inv_id is not None:
              if doc_type == "Invoice":
                c.execute(
                    "UPDATE inventory SET stock_qty = stock_qty - ? WHERE id = ?",
                    (qty, inv_id),
                )
              elif doc_type == "Purchase":
                c.execute(
                    "UPDATE inventory SET stock_qty = stock_qty + ? WHERE id = ?",
                    (qty, inv_id),
                )
          st.success(
              f"✅ {doc_type} #{doc_no} બની ગયું! કુલ રકમ: ₹{grand_total:,.2f}"
          )
          st.rerun()

  # 2. INVENTORY
  with tab_stock:
    st.markdown("### 📦 નવી આઈટમ / સ્ટોક ઉમેરો")
    with st.form("add_inv_form", clear_on_submit=True):
      c1, c2 = st.columns(2)
      in_name = c1.text_input("આઈટમનું નામ *:")
      in_hsn = c2.text_input("HSN / SAC કોડ:")
      c3, c4, c5 = st.columns(3)
      in_rate = c3.number_input("વેચાણ ભાવ (₹):", min_value=0.0, step=10.0)
      in_gst = c4.selectbox("GST %:", [0, 5, 12, 18, 28], index=3, key="inv_gst")
      in_qty = c5.number_input("હાલનો સ્ટોક:", min_value=0.0, step=1.0)
      if st.form_submit_button("➕ સ્ટોકમાં ઉમેરો", use_container_width=True):
        if in_name.strip():
          with get_conn() as conn:
            conn.execute(
                "INSERT INTO inventory (item_name, hsn, rate, gst_pct, stock_qty) VALUES (?, ?, ?, ?, ?)",
                (in_name.strip(), in_hsn.strip(), in_rate, in_gst, in_qty),
            )
          st.success(f"✅ '{in_name}' સ્ટોકમાં ઉમેરાઈ ગઈ.")
          st.rerun()

    st.markdown("#### 📋 હાલનો સ્ટોક")
    with get_conn() as conn:
      rows = conn.execute(
          "SELECT id, item_name, hsn, rate, gst_pct, stock_qty FROM inventory ORDER BY id DESC"
      ).fetchall()
    for r in rows:
      st.markdown(
          f"""
                <div class="gb-card">
                    <b>{r[1]}</b> (HSN: {r[2] or '-'})<br>
                    ભાવ: ₹{r[3]:,.2f} • GST: {r[4]}% • <b>સ્ટોક: {r[5]}</b>
                </div>
                """,
          unsafe_allow_html=True,
      )

  # 3. PARTIES / LEDGERS
  with tab_party:
    st.markdown("### 👥 નવી પાર્ટી (ગ્રાહક / વેપારી)")
    with st.form("add_party_form", clear_on_submit=True):
      c1, c2 = st.columns(2)
      pt_name = c1.text_input("પાર્ટીનું નામ *:")
      pt_type = c2.selectbox("પ્રકાર:", ["Customer", "Supplier"])
      c3, c4 = st.columns(2)
      pt_phone = c3.text_input("મોબાઈલ નંબર:")
      pt_gst = c4.text_input("GSTIN:")
      pt_addr = st.text_input("સરનામું:")
      if st.form_submit_button("➕ પાર્ટી સેવ કરો", use_container_width=True):
        if pt_name.strip():
          with get_conn() as conn:
            conn.execute(
                "INSERT INTO parties (name, phone, gstin, address, party_type) VALUES (?, ?, ?, ?, ?)",
                (
                    pt_name.strip(),
                    pt_phone.strip(),
                    pt_gst.strip(),
                    pt_addr.strip(),
                    pt_type,
                ),
            )
          st.success(f"✅ '{pt_name}' સેવ થઈ ગઈ.")
          st.rerun()

    with get_conn() as conn:
      prows = conn.execute(
          "SELECT name, party_type, phone, gstin FROM parties ORDER BY id DESC"
      ).fetchall()
    for p in prows:
      st.markdown(
          f"""
                <div class="gb-card">
                    <b>{p[0]}</b> ({p[1]})<br>
                    📞 {p[2] or '-'} • GSTIN: {p[3] or '-'}
                </div>
                """,
          unsafe_allow_html=True,
      )

  # 4. ALL DOCUMENTS (VIEW & WHATSAPP SHARE)
  with tab_docs:
    f_type = st.selectbox(
        "ફિલ્ટર:",
        ["બધું", "Invoice", "Quotation", "Purchase", "Delivery Challan"],
    )
    with get_conn() as conn:
      if f_type == "બધું":
        docs = conn.execute(
            "SELECT * FROM documents ORDER BY id DESC"
        ).fetchall()
      else:
        docs = conn.execute(
            "SELECT * FROM documents WHERE doc_type = ? ORDER BY id DESC",
            (f_type,),
        ).fetchall()

    if not docs:
      st.info("હજી કોઈ બિલ કે કોટેશન નથી.")
    else:
      for d in docs:
        (
            d_id,
            d_type,
            d_no,
            d_dt,
            d_party,
            d_ph,
            d_gstin,
            d_item,
            d_qty,
            d_rate,
            d_tax,
            d_gp,
            d_cgst,
            d_sgst,
            d_tot,
        ) = d
        st.markdown(
            f"""
                    <div class="inv-box">
                        <b>🧾 {d_type} #{d_no}</b> &nbsp;|&nbsp; 📅 {d_dt}<br>
                        <b>પાર્ટી:</b> {d_party} {f'({d_gstin})' if d_gstin else ''}<br>
                        <b>આઈટમ:</b> {d_item} — {d_qty} x ₹{d_rate:,.2f}<br>
                        Taxable: ₹{d_tax:,.2f} | CGST: ₹{d_cgst:,.2f} | SGST: ₹{d_sgst:,.2f}<br>
                        <b style="font-size:17px;">કુલ રકમ: ₹{d_tot:,.2f}</b>
                    </div>
                    """,
            unsafe_allow_html=True,
        )
        wa_url = build_whatsapp_bill(
            d_type,
            d_no,
            d_dt,
            d_party,
            d_ph,
            d_item,
            d_qty,
            d_rate,
            d_cgst,
            d_sgst,
            d_tot,
        )
        c_b1, c_b2 = st.columns([2, 1])
        c_b1.markdown(
            f'<a href="{wa_url}" target="_blank" class="wa-share-btn">💬 WhatsApp પર બિલ મોકલો</a>',
            unsafe_allow_html=True,
        )
        if c_b2.button("🗑️ Delete", key=f"del_doc_{d_id}", use_container_width=True):
          with get_conn() as conn:
            conn.execute("DELETE FROM documents WHERE id = ?", (d_id,))
          st.rerun()

  # 5. REPORTS & GST (GSTR-1 SUMMARY)
  with tab_rep:
    st.markdown("### 📊 GST Sales Report (GSTR-1 Summary)")
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
                SELECT COALESCE(SUM(taxable),0), COALESCE(SUM(cgst),0),
                       COALESCE(SUM(sgst),0), COALESCE(SUM(total),0)
                FROM documents WHERE doc_type = 'Invoice'
            """
      )
      s_tax, s_cgst, s_sgst, s_tot = c.fetchone()

    st.markdown(
        f"""
            <div class="gb-card">
                <b>કુલ Taxable Value:</b> ₹{s_tax:,.2f}<br>
                <b>કુલ CGST:</b> ₹{s_cgst:,.2f}<br>
                <b>કુલ SGST:</b> ₹{s_sgst:,.2f}<br>
                <b style="font-size:18px;">કુલ GST Sales: ₹{s_tot:,.2f}</b>
            </div>
            """,
        unsafe_allow_html=True,
    )

    st.markdown("#### 👥 Party-wise Sales")
    with get_conn() as conn:
      pw = conn.execute(
          """
                SELECT party_name, COUNT(*), SUM(total)
                FROM documents WHERE doc_type = 'Invoice'
                GROUP BY party_name ORDER BY SUM(total) DESC
            """
      ).fetchall()
    for row in pw:
      st.markdown(
          f"""
                <div class="gb-card">
                    <b>{row[0]}</b> — બિલ: {row[1]} — <b>₹{row[2]:,.2f}</b>
                </div>
                """,
          unsafe_allow_html=True,
      )


if __name__ == "__main__":
  run_ramavat_bazar()
