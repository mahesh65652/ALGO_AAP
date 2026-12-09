import datetime
import sqlite3
import urllib.parse
import streamlit as st


def run_ramavat_marketing():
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
            background-color: #dbeafe !important;
            color: #1e3a8a !important;
        }
        div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #0f172a !important;
        }

        /* File Uploader */
        div[data-testid="stFileUploader"] section {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border: 2px dashed #1d4ed8 !important;
            border-radius: 14px !important;
        }

        /* OLX-inspired Clean Header */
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
            letter-spacing: 0.3px;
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

        /* Listing Card */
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

        /* Inputs & Buttons */
        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff !important;
            color: #0f172a !important;
            font-size: 15px !important;
            font-weight: 800 !important;
            border: 1.5px solid #94a3b8 !important;
            border-radius: 10px !important;
        }
        .stButton > button, .stFormSubmitButton > button {
            background-color: #002f34 !important;
            color: #ffffff !important;
            font-weight: 900 !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 42px !important;
            opacity: 1 !important;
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
                    post_date TEXT NOT NULL DEFAULT ''
                )
            """)

  init_db()

  def create_post(
      category, title, price, location, phone, description, photo_file
  ):
    blob = photo_file.getvalue() if photo_file is not None else None
    with get_conn() as conn:
      c = conn.cursor()
      c.execute(
          """
                INSERT INTO posts
                (category, title, price, location, phone, description, photo_blob, post_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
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
          ),
      )

  def list_posts(cat_filter="બધું", query=""):
    with get_conn() as conn:
      c = conn.cursor()
      if cat_filter and cat_filter != "બધું":
        c.execute(
            """
                    SELECT id, category, title, price, location, phone, description, photo_blob, post_date
                    FROM posts WHERE category = ? ORDER BY id DESC
                """,
            (cat_filter,),
        )
      else:
        c.execute("""
                    SELECT id, category, title, price, location, phone, description, photo_blob, post_date
                    FROM posts ORDER BY id DESC
                """)
      rows = c.fetchall()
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

  def remove_post(post_id):
    with get_conn() as conn:
      c = conn.cursor()
      c.execute("DELETE FROM posts WHERE id = ?", (int(post_id),))

  def build_whatsapp_share(category, title, price, location, phone, desc):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    text_body = (
        f"*RAMAVAT_MARKETING* [{category}]\n"
        f"*{title}*\n"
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

  all_p = list_posts("બધું", "")
  st.markdown(
      f"""
        <div class="rm-header">
            <div>
                <div class="rm-brand">📢 RAMAVAT_MARKETING</div>
                <div class="rm-sub">પોસ્ટ બનાવો • ફોટો & વિગત • WhatsApp પર શેર કરો</div>
            </div>
            <div class="rm-pill">પોસ્ટ: {len(all_p)}</div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  if st.session_state.rm_msg:
    st.success(st.session_state.rm_msg)
    st.session_state.rm_msg = ""

  tab_view, tab_make = st.tabs(["📰 પોસ્ટ જુઓ", "➕ પોસ્ટ બનાવો"])

  with tab_make:
    st.markdown("### ➕ નવી પોસ્ટ બનાવો")
    with st.form("make_post_form", clear_on_submit=True):
      p_cat = st.selectbox("કેટેગરી *:", CATEGORIES[1:])
      p_title = st.text_input(
          "શીર્ષક / નામ *:",
          placeholder="દા.ત. 2 BHK મકાન, પ્લોટ, ગાડી, બાઈક...",
      )
      p_price = st.number_input("કિંમત (₹):", min_value=0.0, step=1000.0)
      p_loc = st.text_input("સ્થળ / વિસ્તાર:", placeholder="દા.ત. સુરત / ગામ")
      p_phone = st.text_input(
          "WhatsApp / મોબાઈલ નંબર:", placeholder="10 અંક"
      )
      p_desc = st.text_area(
          "વિગત / ડિસ્ક્રિપ્શન:",
          height=140,
          placeholder="માપ, મોડેલ, દસ્તાવેજ કે અન્ય વિગત લખો...",
      )
      p_photo = st.file_uploader(
          "ફોટો અપલોડ કરો:", type=["jpg", "jpeg", "png", "webp"]
      )

      if st.form_submit_button(
          "✅ પોસ્ટ બનાવો અને સેવ કરો", use_container_width=True
      ):
        if p_title.strip():
          create_post(
              p_cat, p_title, p_price, p_loc, p_phone, p_desc, p_photo
          )
          st.session_state.rm_msg = (
              f"✅ '{p_title.strip()}' પોસ્ટ બની ગઈ! '📰 પોસ્ટ જુઓ' માંથી"
              " WhatsApp પર શેર કરી શકો છો."
          )
          st.rerun()
        else:
          st.error("❌ કૃપા કરીને શીર્ષક લખો.")

  with tab_view:
    c_f1, c_f2 = st.columns([1, 2])
    f_cat = c_f1.selectbox("કેટેગરી:", CATEGORIES, key="rm_filter_cat")
    f_q = c_f2.text_input("શોધો:", placeholder="નામ, સ્થળ કે વિગત...")

    posts = list_posts(f_cat, f_q)
    if not posts:
      st.info("હજી કોઈ પોસ્ટ નથી. '➕ પોસ્ટ બનાવો' ટેબમાંથી પોસ્ટ બનાવો.")
    else:
      for i in range(0, len(posts), 2):
        row_posts = posts[i : i + 2]
        cols = st.columns(2)
        for idx, p in enumerate(row_posts):
          p_id, p_cat, p_tit, p_pr, p_loc, p_ph, p_desc, p_blob, p_dt = p
          with cols[idx]:
            st.markdown('<div class="rm-card">', unsafe_allow_html=True)
            if p_blob:
              st.image(p_blob, use_container_width=True)
            st.markdown(
                f"""
                            <div class="rm-price">₹{p_pr:,.0f}</div>
                            <div class="rm-title">{p_tit}</div>
                            <div class="rm-meta">🏷️ {p_cat} {(' • 📍 ' + p_loc) if p_loc else ''} • 📅 {p_dt}</div>
                            {('<div class="rm-desc">' + p_desc + '</div>') if p_desc else ''}
                            """,
                unsafe_allow_html=True,
            )
            wa_url = build_whatsapp_share(
                p_cat, p_tit, p_pr, p_loc, p_ph, p_desc
            )
            st.markdown(
                f'<a href="{wa_url}" target="_blank" class="wa-share-btn">💬 WhatsApp પર શેર કરો</a>',
                unsafe_allow_html=True,
            )
            if st.button(
                "🗑️ Delete", key=f"rm_del_{p_id}", use_container_width=True
            ):
              remove_post(p_id)
              st.session_state.rm_msg = "🗑️ પોસ્ટ ડિલીટ થઈ ગઈ."
              st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
