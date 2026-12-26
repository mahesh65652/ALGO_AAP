import datetime
import sqlite3
import urllib.parse
import streamlit as st


def run_ramavat_bazar():
  today = datetime.date.today()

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
        .rm-header {
            background: linear-gradient(135deg, #002f34 0%, #0b4f56 100%);
            padding: 15px 16px;
            border-radius: 16px;
            margin-bottom: 12px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 4px solid #23e5db;
            box-shadow: 0 6px 18px rgba(0, 47, 52, 0.22);
        }
        .rm-header div, .rm-header span {
            color: #ffffff !important;
        }
        .rm-brand {
            font-size: 20px;
            font-weight: 900;
            color: #ffffff !important;
        }
        .rm-sub {
            font-size: 12.5px;
            color: #a5f3fc !important;
            font-weight: 700;
            margin-top: 2px;
        }
        .rm-pill {
            background: #23e5db;
            color: #002f34 !important;
            padding: 5px 11px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 900;
            white-space: nowrap;
        }
        .rm-card {
            background-color: #ffffff;
            border: 1.5px solid #cbd5e1;
            border-radius: 14px;
            padding: 10px;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
        }
        .rm-price {
            font-size: 18px;
            font-weight: 900;
            color: #002f34 !important;
            margin-top: 7px;
        }
        .rm-title {
            font-size: 14px;
            font-weight: 800;
            color: #1e293b !important;
            margin-top: 2px;
        }
        .rm-meta {
            font-size: 12px;
            color: #475569 !important;
            font-weight: 700;
            margin-top: 4px;
        }
        .rm-desc {
            background-color: #f8fafc;
            border-left: 3px solid #002f34;
            border-radius: 8px;
            padding: 7px 9px;
            margin-top: 6px;
            font-size: 12.5px;
            color: #0f172a !important;
            white-space: pre-line;
        }
        .badge-avail {
            display: inline-block;
            background: #dcfce7;
            color: #166534 !important;
            font-weight: 900;
            font-size: 11.5px;
            padding: 2px 8px;
            border-radius: 999px;
        }
        .badge-hold {
            display: inline-block;
            background: #fef9c3;
            color: #854d0e !important;
            font-weight: 900;
            font-size: 11.5px;
            padding: 2px 8px;
            border-radius: 999px;
        }
        .badge-sold {
            display: inline-block;
            background: #fee2e2;
            color: #991b1b !important;
            font-weight: 900;
            font-size: 11.5px;
            padding: 2px 8px;
            border-radius: 999px;
        }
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
            font-size: 13.5px !important;
            padding: 8px 12px !important;
            color: #002f34 !important;
        }
        .stTabs [aria-selected="true"] {
            background-color: #002f34 !important;
            color: #ffffff !important;
        }
        .stTabs [aria-selected="true"] p,
        .stTabs [aria-selected="true"] span {
            color: #ffffff !important;
        }
        .stButton > button, .stFormSubmitButton > button {
            background-color: #002f34 !important;
            color: #ffffff !important;
            font-weight: 900 !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 40px !important;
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
        </style>
        """,
      unsafe_allow_html=True,
  )

  CATEGORIES = ["બધું", "મકાન / જમીન", "દુકાન", "ગાડી", "બાઈક", "અન્ય"]
  STATUS_OPTIONS = ["ચાલુ (Available)", "ટોકન / હોલ્ડ", "વેચાઈ ગયું (Sold)"]
  DB_FILE = "ramavat_marketing.db"

  def get_conn():
    return sqlite3.connect(DB_FILE)

  def init_db():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
                CREATE TABLE IF NOT EXISTS posts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    title TEXT NOT NULL,
                    price REAL NOT NULL DEFAULT 0,
                    location TEXT NOT NULL DEFAULT '',
                    phone TEXT NOT NULL DEFAULT '',
                    description TEXT NOT NULL DEFAULT '',
                    photo_blob BLOB,
                    post_date TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'ચાલુ (Available)'
                )
            """)
      # Safe migration for existing DB
      cols = [row[1] for row in c.execute("PRAGMA table_info(posts)").fetchall()]
      if "status" not in cols:
        c.execute(
            "ALTER TABLE posts ADD COLUMN status TEXT NOT NULL DEFAULT 'ચાલુ (Available)'"
        )

      c.execute("""
                CREATE TABLE IF NOT EXISTS inquiries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    post_id INTEGER NOT NULL,
                    buyer_name TEXT NOT NULL,
                    buyer_phone TEXT DEFAULT '',
                    offer_price REAL DEFAULT 0,
                    note TEXT DEFAULT '',
                    created_date TEXT NOT NULL
                )
            """)

  init_db()

  def create_post(
      category, title, price, location, phone, description, photo_file, status
  ):
    blob = photo_file.getvalue() if photo_file is not None else None
    with get_conn() as conn:
      conn.execute(
          """
                INSERT INTO posts
                (category, title, price, location, phone, description, photo_blob, post_date, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
          (
              str(category).strip(),
              str(title).strip(),
              float(price or 0),
              str(location or "").strip(),
              str(phone or "").strip(),
              str(description or "").strip(),
              blob,
              today.strftime("%d/%m/%Y"),
              status,
          ),
      )

  def list_posts(cat_filter="બધું", status_filter="બધું", query=""):
    with get_conn() as conn:
      c = conn.cursor()
      sql = (
          "SELECT id, category, title, price, location, phone, description,"
          " photo_blob, post_date, status FROM posts WHERE 1=1"
      )
      params = []
      if cat_filter and cat_filter != "બધું":
        sql += " AND category = ?"
        params.append(cat_filter)
      if status_filter and status_filter != "બધું":
        sql += " AND status = ?"
        params.append(status_filter)
      sql += " ORDER BY id DESC"
      rows = c.execute(sql, params).fetchall()

    q = str(query or "").strip().lower()
    if not q:
      return rows
    return [
        r
        for r in rows
        if q in str(r[1]).lower()
        or q in str(r[2]).lower()
        or q in str(r[4]).lower()
        or q in str(r[6]).lower()
    ]

  def update_status(post_id, new_status):
    with get_conn() as conn:
      conn.execute(
          "UPDATE posts SET status = ? WHERE id = ?", (new_status, int(post_id))
      )

  def remove_post(post_id):
    with get_conn() as conn:
      conn.execute("DELETE FROM inquiries WHERE post_id = ?", (int(post_id),))
      conn.execute("DELETE FROM posts WHERE id = ?", (int(post_id),))

  def add_inquiry(post_id, buyer_name, buyer_phone, offer_price, note):
    with get_conn() as conn:
      conn.execute(
          """
                INSERT INTO inquiries (post_id, buyer_name, buyer_phone, offer_price, note, created_date)
                VALUES (?, ?, ?, ?, ?, ?)
            """,
          (
              int(post_id),
              buyer_name.strip(),
              buyer_phone.strip(),
              float(offer_price or 0),
              note.strip(),
              today.strftime("%d/%m/%Y"),
          ),
      )

  def get_inquiries(post_id):
    with get_conn() as conn:
      return conn.execute(
          """
                SELECT id, buyer_name, buyer_phone, offer_price, note, created_date
                FROM inquiries WHERE post_id = ? ORDER BY id DESC
            """,
          (int(post_id),),
      ).fetchall()

  def build_whatsapp_share(
      category, title, price, location, phone, desc, status
  ):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    text_body = (
        f"*RAMAVAT_MARKETING* [{category}]\n"
        f"*{title}* ({status})\n"
        f"કિંમત: ₹{price:,.0f}\n"
        f"{f'સ્થળ: {location}\n' if location else ''}"
        f"{f'વિગત:\n{desc}\n' if desc else ''}"
        f"{f'સંપર્ક: {phone}' if phone else ''}"
    ).strip()
    enc = urllib.parse.quote(text_body)
    return (
        f"https://api.whatsapp.com/send?phone={digits}&text={enc}"
        if digits
        else f"https://api.whatsapp.com/send?text={enc}"
    )

  if "rm_msg" not in st.session_state:
    st.session_state.rm_msg = ""

  all_p = list_posts("બધું", "બધું", "")
  active_cnt = sum(1 for r in all_p if r[9] == "ચાલુ (Available)")
  sold_cnt = sum(1 for r in all_p if r[9] == "વેચાઈ ગયું (Sold)")

  st.markdown(
      f"""
        <div class="rm-header">
            <div>
                <div class="rm-brand">📢 RAMAVAT_MARKETING</div>
                <div class="rm-sub">લે-વેચ પોસ્ટ • ઓફર / ઈન્ક્વાયરી • WhatsApp શેર</div>
            </div>
            <div class="rm-pill">ચાલુ: {active_cnt} | સોલ્ડ: {sold_cnt}</div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  if st.session_state.rm_msg:
    st.success(st.session_state.rm_msg)
    st.session_state.rm_msg = ""

  tab_view, tab_make = st.tabs(["📰 પોસ્ટ અને ડીલ્સ", "➕ નવી પોસ્ટ મૂકો"])

  with tab_make:
    st.markdown("### ➕ નવી લે-વેચ પોસ્ટ બનાવો")
    with st.form("make_post_form", clear_on_submit=True):
      p_cat = st.selectbox("કેટેગરી *:", CATEGORIES[1:])
      p_status = st.selectbox("સ્થિતિ:", STATUS_OPTIONS)
      p_title = st.text_input(
          "શીર્ષક / નામ *:",
          placeholder="દા.ત. 2 BHK મકાન, પ્લોટ, દુકાન, ગાડી, બાઈક...",
      )
      p_price = st.number_input("કિંમત (₹):", min_value=0.0, step=10000.0)
      p_loc = st.text_input("સ્થળ / વિસ્તાર:", placeholder="દા.ત. સુરત / ગામ")
      p_phone = st.text_input(
          "માલિક / સંપર્ક નંબર:", placeholder="10 અંક"
      )
      p_desc = st.text_area(
          "વિગત / ડિસ્ક્રિપ્શન:",
          height=130,
          placeholder="માપ, મોડેલ, દસ્તાવેજ, કમિશન કે અન્ય વિગત...",
      )
      p_photo = st.file_uploader(
          "ફોટો અપલોડ કરો:", type=["jpg", "jpeg", "png", "webp"]
      )

      if st.form_submit_button(
          "✅ પોસ્ટ બનાવો અને સેવ કરો", use_container_width=True
      ):
        if p_title.strip():
          create_post(
              p_cat,
              p_title,
              p_price,
              p_loc,
              p_phone,
              p_desc,
              p_photo,
              p_status,
          )
          st.session_state.rm_msg = f"✅ '{p_title.strip()}' પોસ્ટ સેવ થઈ ગઈ."
          st.rerun()
        else:
          st.error("❌ કૃપા કરીને શીર્ષક લખો.")

  with tab_view:
    c_f1, c_f2, c_f3 = st.columns([1, 1, 1.5])
    f_cat = c_f1.selectbox("કેટેગરી:", CATEGORIES, key="rm_filter_cat")
    f_stat = c_f2.selectbox(
        "સ્થિતિ:", ["બધું"] + STATUS_OPTIONS, key="rm_filter_stat"
    )
    f_q = c_f3.text_input("શોધો:", placeholder="નામ, સ્થળ કે વિગત...")

    posts = list_posts(f_cat, f_stat, f_q)
    if not posts:
      st.info("કોઈ પોસ્ટ મળી નથી.")
    else:
      for i in range(0, len(posts), 2):
        row_posts = posts[i : i + 2]
        cols = st.columns(2)
        for idx, p in enumerate(row_posts):
          p_id, p_cat, p_tit, p_pr, p_loc, p_ph, p_desc, p_blob, p_dt, p_st = p
          with cols[idx]:
            st.markdown('<div class="rm-card">', unsafe_allow_html=True)
            if p_blob:
              st.image(p_blob, use_container_width=True)

            badge_cls = (
                "badge-avail"
                if "ચાલુ" in p_st
                else ("badge-hold" if "હોલ્ડ" in p_st else "badge-sold")
            )
            st.markdown(
                f"""
                            <span class="{badge_cls}">{p_st}</span>
                            <div class="rm-price">₹{p_pr:,.0f}</div>
                            <div class="rm-title">{p_tit}</div>
                            <div class="rm-meta">🏷️ {p_cat} {(' • 📍 ' + p_loc) if p_loc else ''} • 📅 {p_dt}</div>
                            {('<div class="rm-desc">' + p_desc + '</div>') if p_desc else ''}
                            """,
                unsafe_allow_html=True,
            )

            # Quick Status Change
            cur_idx = (
                STATUS_OPTIONS.index(p_st) if p_st in STATUS_OPTIONS else 0
            )
            new_st = st.selectbox(
                "સ્થિતિ બદલો:",
                STATUS_OPTIONS,
                index=cur_idx,
                key=f"st_{p_id}",
                label_visibility="collapsed",
            )
            if new_st != p_st:
              update_status(p_id, new_st)
              st.rerun()

            wa_url = build_whatsapp_share(
                p_cat, p_tit, p_pr, p_loc, p_ph, p_desc, p_st
            )
            st.markdown(
                f'<a href="{wa_url}" target="_blank" class="wa-share-btn">💬 WhatsApp પર શેર કરો</a>',
                unsafe_allow_html=True,
            )

            # Buyer Inquiry / Offer Tracker
            inqs = get_inquiries(p_id)
            with st.expander(f"🤝 ઓફર / પૂછપરછ ({len(inqs)})"):
              for inq in inqs:
                st.write(
                    f"• **{inq[1]}** ({inq[2] or '-'}) — ઓફર:"
                    f" ₹{inq[3]:,.0f} ({inq[5]})"
                )
                if inq[4]:
                  st.caption(inq[4])

              with st.form(f"inq_form_{p_id}", clear_on_submit=True):
                b_name = st.text_input("ગ્રાહકનું નામ *")
                b_phone = st.text_input("મોબાઈલ")
                b_offer = st.number_input("ઓફર કિંમત (₹)", min_value=0.0, step=10000.0)
                b_note = st.text_input("નોંધ")
                if st.form_submit_button("➕ ઓફર નોંધો"):
                  if b_name.strip():
                    add_inquiry(p_id, b_name, b_phone, b_offer, b_note)
                    st.rerun()

            if st.button(
                "🗑️ Delete", key=f"rm_del_{p_id}", use_container_width=True
            ):
              remove_post(p_id)
              st.session_state.rm_msg = "🗑️ પોસ્ટ ડિલીટ થઈ ગઈ."
              st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
  run_ramavat_bazar()

import datetime
import sqlite3
import urllib.parse
import streamlit as st


def run_ramavat_bazar():
  today = datetime.date.today()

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
        .rm-header {
            background: linear-gradient(135deg, #002f34 0%, #0b4f56 100%);
            padding: 15px 16px;
            border-radius: 16px;
            margin-bottom: 12px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 4px solid #23e5db;
            box-shadow: 0 6px 18px rgba(0, 47, 52, 0.22);
        }
        .rm-header div, .rm-header span {
            color: #ffffff !important;
        }
        .rm-brand {
            font-size: 20px;
            font-weight: 900;
            color: #ffffff !important;
        }
        .rm-sub {
            font-size: 12.5px;
            color: #a5f3fc !important;
            font-weight: 700;
            margin-top: 2px;
        }
        .rm-pill {
            background: #23e5db;
            color: #002f34 !important;
            padding: 5px 11px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 900;
            white-space: nowrap;
        }
        .rm-card {
            background-color: #ffffff;
            border: 1.5px solid #cbd5e1;
            border-radius: 14px;
            padding: 10px;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
        }
        .rm-price {
            font-size: 18px;
            font-weight: 900;
            color: #002f34 !important;
            margin-top: 7px;
        }
        .rm-title {
            font-size: 14px;
            font-weight: 800;
            color: #1e293b !important;
            margin-top: 2px;
        }
        .rm-meta {
            font-size: 12px;
            color: #475569 !important;
            font-weight: 700;
            margin-top: 4px;
        }
        .rm-desc {
            background-color: #f8fafc;
            border-left: 3px solid #002f34;
            border-radius: 8px;
            padding: 7px 9px;
            margin-top: 6px;
            font-size: 12.5px;
            color: #0f172a !important;
            white-space: pre-line;
        }
        .badge-avail {
            display: inline-block;
            background: #dcfce7;
            color: #166534 !important;
            font-weight: 900;
            font-size: 11.5px;
            padding: 2px 8px;
            border-radius: 999px;
        }
        .badge-hold {
            display: inline-block;
            background: #fef9c3;
            color: #854d0e !important;
            font-weight: 900;
            font-size: 11.5px;
            padding: 2px 8px;
            border-radius: 999px;
        }
        .badge-sold {
            display: inline-block;
            background: #fee2e2;
            color: #991b1b !important;
            font-weight: 900;
            font-size: 11.5px;
            padding: 2px 8px;
            border-radius: 999px;
        }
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
            font-size: 13.5px !important;
            padding: 8px 12px !important;
            color: #002f34 !important;
        }
        .stTabs [aria-selected="true"] {
            background-color: #002f34 !important;
            color: #ffffff !important;
        }
        .stTabs [aria-selected="true"] p,
        .stTabs [aria-selected="true"] span {
            color: #ffffff !important;
        }
        .stButton > button, .stFormSubmitButton > button {
            background-color: #002f34 !important;
            color: #ffffff !important;
            font-weight: 900 !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 40px !important;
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
        .upi-pay-btn {
            display: block;
            text-align: center;
            background-color: #0f766e;
            color: #ffffff !important;
            padding: 8px 10px;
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

  CATEGORIES = ["બધું", "મકાન / જમીન", "દુકાન", "ગાડી", "બાઈક", "અન્ય"]
  STATUS_OPTIONS = ["ચાલુ (Available)", "ટોકન / હોલ્ડ", "વેચાઈ ગયું (Sold)"]
  DB_FILE = "ramavat_marketing.db"

  def get_conn():
    return sqlite3.connect(DB_FILE)

  def init_db():
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("""
                CREATE TABLE IF NOT EXISTS posts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    title TEXT NOT NULL,
                    price REAL NOT NULL DEFAULT 0,
                    location TEXT NOT NULL DEFAULT '',
                    phone TEXT NOT NULL DEFAULT '',
                    description TEXT NOT NULL DEFAULT '',
                    photo_blob BLOB,
                    post_date TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'ચાલુ (Available)',
                    upi_id TEXT NOT NULL DEFAULT '',
                    token_amount REAL NOT NULL DEFAULT 0
                )
            """)
      cols = [row[1] for row in c.execute("PRAGMA table_info(posts)").fetchall()]
      if "status" not in cols:
        c.execute(
            "ALTER TABLE posts ADD COLUMN status TEXT NOT NULL DEFAULT 'ચાલુ (Available)'"
        )
      if "upi_id" not in cols:
        c.execute(
            "ALTER TABLE posts ADD COLUMN upi_id TEXT NOT NULL DEFAULT ''"
        )
      if "token_amount" not in cols:
        c.execute(
            "ALTER TABLE posts ADD COLUMN token_amount REAL NOT NULL DEFAULT 0"
        )

      c.execute("""
                CREATE TABLE IF NOT EXISTS inquiries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    post_id INTEGER NOT NULL,
                    buyer_name TEXT NOT NULL,
                    buyer_phone TEXT DEFAULT '',
                    offer_price REAL DEFAULT 0,
                    note TEXT DEFAULT '',
                    created_date TEXT NOT NULL
                )
            """)

  init_db()

  def create_post(
      category,
      title,
      price,
      location,
      phone,
      description,
      photo_file,
      status,
      upi_id="",
      token_amount=0.0,
  ):
    blob = photo_file.getvalue() if photo_file is not None else None
    with get_conn() as conn:
      conn.execute(
          """
                INSERT INTO posts
                (category, title, price, location, phone, description, photo_blob, post_date, status, upi_id, token_amount)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
          (
              str(category).strip(),
              str(title).strip(),
              float(price or 0),
              str(location or "").strip(),
              str(phone or "").strip(),
              str(description or "").strip(),
              blob,
              today.strftime("%d/%m/%Y"),
              status,
              str(upi_id or "").strip(),
              float(token_amount or 0),
          ),
      )

  def list_posts(cat_filter="બધું", status_filter="બધું", query=""):
    with get_conn() as conn:
      c = conn.cursor()
      sql = (
          "SELECT id, category, title, price, location, phone, description,"
          " photo_blob, post_date, status, upi_id, token_amount FROM posts WHERE 1=1"
      )
      params = []
      if cat_filter and cat_filter != "બધું":
        sql += " AND category = ?"
        params.append(cat_filter)
      if status_filter and status_filter != "બધું":
        sql += " AND status = ?"
        params.append(status_filter)
      sql += " ORDER BY id DESC"
      rows = c.execute(sql, params).fetchall()

    q = str(query or "").strip().lower()
    if not q:
      return rows
    return [
        r
        for r in rows
        if q in str(r[1]).lower()
        or q in str(r[2]).lower()
        or q in str(r[4]).lower()
        or q in str(r[6]).lower()
    ]

  def update_status(post_id, new_status):
    with get_conn() as conn:
      conn.execute(
          "UPDATE posts SET status = ? WHERE id = ?", (new_status, int(post_id))
      )

  def remove_post(post_id):
    with get_conn() as conn:
      conn.execute("DELETE FROM inquiries WHERE post_id = ?", (int(post_id),))
      conn.execute("DELETE FROM posts WHERE id = ?", (int(post_id),))

  def add_inquiry(post_id, buyer_name, buyer_phone, offer_price, note):
    with get_conn() as conn:
      conn.execute(
          """
                INSERT INTO inquiries (post_id, buyer_name, buyer_phone, offer_price, note, created_date)
                VALUES (?, ?, ?, ?, ?, ?)
            """,
          (
              int(post_id),
              buyer_name.strip(),
              buyer_phone.strip(),
              float(offer_price or 0),
              note.strip(),
              today.strftime("%d/%m/%Y"),
          ),
      )

  def get_inquiries(post_id):
    with get_conn() as conn:
      return conn.execute(
          """
                SELECT id, buyer_name, buyer_phone, offer_price, note, created_date
                FROM inquiries WHERE post_id = ? ORDER BY id DESC
            """,
          (int(post_id),),
      ).fetchall()

  def build_upi_uri(upi_id, payee_name="RAMAVAT_MARKETING", amount=0.0, note=""):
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

  def build_whatsapp_share(
      category, title, price, location, phone, desc, status, upi_id=""
  ):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    text_body = (
        f"*RAMAVAT_MARKETING* [{category}]\n"
        f"*{title}* ({status})\n"
        f"કિંમત: ₹{price:,.0f}\n"
        f"{f'સ્થળ: {location}\n' if location else ''}"
        f"{f'વિગત:\n{desc}\n' if desc else ''}"
        f"{f'UPI ID: {upi_id}\n' if upi_id else ''}"
        f"{f'સંપર્ક: {phone}' if phone else ''}"
    ).strip()
    enc = urllib.parse.quote(text_body)
    return (
        f"https://api.whatsapp.com/send?phone={digits}&text={enc}"
        if digits
        else f"https://api.whatsapp.com/send?text={enc}"
    )

  if "rm_msg" not in st.session_state:
    st.session_state.rm_msg = ""

  all_p = list_posts("બધું", "બધું", "")
  active_cnt = sum(1 for r in all_p if r[9] == "ચાલુ (Available)")
  sold_cnt = sum(1 for r in all_p if r[9] == "વેચાઈ ગયું (Sold)")

  st.markdown(
      f"""
        <div class="rm-header">
            <div>
                <div class="rm-brand">📢 RAMAVAT_MARKETING</div>
                <div class="rm-sub">લે-વેચ પોસ્ટ • ઓફર / ઈન્ક્વાયરી • UPI QR • WhatsApp શેર</div>
            </div>
            <div class="rm-pill">ચાલુ: {active_cnt} | સોલ્ડ: {sold_cnt}</div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  if st.session_state.rm_msg:
    st.success(st.session_state.rm_msg)
    st.session_state.rm_msg = ""

  tab_view, tab_make = st.tabs(["📰 પોસ્ટ અને ડીલ્સ", "➕ નવી પોસ્ટ મૂકો"])

  with tab_make:
    st.markdown("### ➕ નવી લે-વેચ પોસ્ટ બનાવો")
    with st.form("make_post_form", clear_on_submit=True):
      p_cat = st.selectbox("કેટેગરી *:", CATEGORIES[1:])
      p_status = st.selectbox("સ્થિતિ:", STATUS_OPTIONS)
      p_title = st.text_input(
          "શીર્ષક / નામ *:",
          placeholder="દા.ત. 2 BHK મકાન, પ્લોટ, દુકાન, ગાડી, બાઈક...",
      )
      p_price = st.number_input("કિંમત (₹):", min_value=0.0, step=10000.0)
      p_loc = st.text_input("સ્થળ / વિસ્તાર:", placeholder="દા.ત. સુરત / ગામ")
      p_phone = st.text_input(
          "માલિક / સંપર્ક નંબર:", placeholder="10 અંક"
      )
      c_u1, c_u2 = st.columns(2)
      p_upi = c_u1.text_input(
          "UPI ID (વૈકલ્પિક):", placeholder="દા.ત. name@okaxis / 9876543210@ybl"
      )
      p_token = c_u2.number_input(
          "ટોકન / એડવાન્સ રકમ (₹):", min_value=0.0, step=1000.0
      )
      p_desc = st.text_area(
          "વિગત / ડિસ્ક્રિપ્શન:",
          height=130,
          placeholder="માપ, મોડેલ, દસ્તાવેજ, કમિશન કે અન્ય વિગત...",
      )
      p_photo = st.file_uploader(
          "ફોટો અપલોડ કરો:", type=["jpg", "jpeg", "png", "webp"]
      )

      if st.form_submit_button(
          "✅ પોસ્ટ બનાવો અને સેવ કરો", use_container_width=True
      ):
        if p_title.strip():
          create_post(
              p_cat,
              p_title,
              p_price,
              p_loc,
              p_phone,
              p_desc,
              p_photo,
              p_status,
              upi_id=p_upi,
              token_amount=p_token,
          )
          st.session_state.rm_msg = f"✅ '{p_title.strip()}' પોસ્ટ સેવ થઈ ગઈ."
          st.rerun()
        else:
          st.error("❌ કૃપા કરીને શીર્ષક લખો.")

  with tab_view:
    c_f1, c_f2, c_f3 = st.columns([1, 1, 1.5])
    f_cat = c_f1.selectbox("કેટેગરી:", CATEGORIES, key="rm_filter_cat")
    f_stat = c_f2.selectbox(
        "સ્થિતિ:", ["બધું"] + STATUS_OPTIONS, key="rm_filter_stat"
    )
    f_q = c_f3.text_input("શોધો:", placeholder="નામ, સ્થળ કે વિગત...")

    posts = list_posts(f_cat, f_stat, f_q)
    if not posts:
      st.info("કોઈ પોસ્ટ મળી નથી.")
    else:
      for i in range(0, len(posts), 2):
        row_posts = posts[i : i + 2]
        cols = st.columns(2)
        for idx, p in enumerate(row_posts):
          (
              p_id,
              p_cat,
              p_tit,
              p_pr,
              p_loc,
              p_ph,
              p_desc,
              p_blob,
              p_dt,
              p_st,
              p_upi,
              p_tok,
          ) = p
          with cols[idx]:
            st.markdown('<div class="rm-card">', unsafe_allow_html=True)
            if p_blob:
              st.image(p_blob, use_container_width=True)

            badge_cls = (
                "badge-avail"
                if "ચાલુ" in p_st
                else ("badge-hold" if "હોલ્ડ" in p_st else "badge-sold")
            )
            st.markdown(
                f"""
                            <span class="{badge_cls}">{p_st}</span>
                            <div class="rm-price">₹{p_pr:,.0f}</div>
                            <div class="rm-title">{p_tit}</div>
                            <div class="rm-meta">🏷️ {p_cat} {(' • 📍 ' + p_loc) if p_loc else ''} • 📅 {p_dt}</div>
                            {('<div class="rm-desc">' + p_desc + '</div>') if p_desc else ''}
                            """,
                unsafe_allow_html=True,
            )

            # Quick Status Change
            cur_idx = (
                STATUS_OPTIONS.index(p_st) if p_st in STATUS_OPTIONS else 0
            )
            new_st = st.selectbox(
                "સ્થિતિ બદલો:",
                STATUS_OPTIONS,
                index=cur_idx,
                key=f"st_{p_id}",
                label_visibility="collapsed",
            )
            if new_st != p_st:
              update_status(p_id, new_st)
              st.rerun()

            # UPI ID & QR Code
            with st.expander("💳 UPI ID & QR પેમેન્ટ"):
              upi_input = st.text_input(
                  "UPI ID:", value=p_upi or "", key=f"upi_in_{p_id}"
              )
              amt_default = float(p_tok) if (p_tok and p_tok > 0) else 0.0
              pay_amt = st.number_input(
                  "રકમ (₹, 0 = ખુલ્લી રકમ):",
                  min_value=0.0,
                  value=amt_default,
                  step=500.0,
                  key=f"upi_amt_{p_id}",
              )
              if upi_input.strip():
                upi_uri = build_upi_uri(
                    upi_input.strip(),
                    payee_name="RAMAVAT_MARKETING",
                    amount=pay_amt,
                    note=f"{p_tit} (#{p_id})",
                )
                qr_url = build_qr_image_url(upi_uri, size=220)
                st.image(qr_url, caption=f"UPI: {upi_input.strip()}", width=220)
                st.code(upi_input.strip(), language=None)
                st.markdown(
                    f'<a href="{upi_uri}" class="upi-pay-btn">📲 UPI App માં ખોલો</a>',
                    unsafe_allow_html=True,
                )
              else:
                st.caption("QR જોવા માટે ઉપર UPI ID દાખલ કરો.")

            wa_url = build_whatsapp_share(
                p_cat, p_tit, p_pr, p_loc, p_ph, p_desc, p_st, upi_id=p_upi
            )
            st.markdown(
                f'<a href="{wa_url}" target="_blank" class="wa-share-btn">💬 WhatsApp પર શેર કરો</a>',
                unsafe_allow_html=True,
            )

            # Buyer Inquiry / Offer Tracker
            inqs = get_inquiries(p_id)
            with st.expander(f"🤝 ઓફર / પૂછપરછ ({len(inqs)})"):
              for inq in inqs:
                st.write(
                    f"• **{inq[1]}** ({inq[2] or '-'}) — ઓફર:"
                    f" ₹{inq[3]:,.0f} ({inq[5]})"
                )
                if inq[4]:
                  st.caption(inq[4])

              with st.form(f"inq_form_{p_id}", clear_on_submit=True):
                b_name = st.text_input("ગ્રાહકનું નામ *")
                b_phone = st.text_input("મોબાઈલ")
                b_offer = st.number_input(
                    "ઓફર કિંમત (₹)", min_value=0.0, step=10000.0
                )
                b_note = st.text_input("નોંધ")
                if st.form_submit_button("➕ ઓફર નોંધો"):
                  if b_name.strip():
                    add_inquiry(p_id, b_name, b_phone, b_offer, b_note)
                    st.rerun()

            if st.button(
                "🗑️ Delete", key=f"rm_del_{p_id}", use_container_width=True
            ):
              remove_post(p_id)
              st.session_state.rm_msg = "🗑️ પોસ્ટ ડિલીટ થઈ ગઈ."
              st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
  run_ramavat_bazar()
