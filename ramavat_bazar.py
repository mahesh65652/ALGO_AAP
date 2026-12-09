import csv
import datetime
import hashlib
import io
import sqlite3
import urllib.parse
import streamlit as st


def run_ramavat_bazar():
  today = datetime.date.today()

  st.markdown(
      """
        <style>
        html, body, .stApp {
            background: linear-gradient(180deg, #faf5ff 0%, #f3e8ff 45%, #fff7ed 100%) !important;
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
            font-size: 15px !important;
        }
        li[role="option"]:hover,
        li[role="option"][aria-selected="true"] {
            background-color: #f3e8ff !important;
            color: #581c87 !important;
        }
        div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #0f172a !important;
        }

        /* File Uploader */
        div[data-testid="stFileUploader"] section {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border: 2px dashed #7e22ce !important;
            border-radius: 14px !important;
        }
        div[data-testid="stFileUploader"] small,
        div[data-testid="stFileUploader"] span,
        div[data-testid="stFileUploader"] label {
            color: #3b0764 !important;
            font-weight: 800 !important;
        }

        /* Top Royal Purple Header */
        .rb-header {
            background: linear-gradient(135deg, #4c1d95 0%, #6b21a8 55%, #7e22ce 100%);
            padding: 15px 16px;
            border-radius: 18px;
            margin-bottom: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 8px 20px rgba(88, 28, 135, 0.25);
            border-bottom: 4px solid #f59e0b;
        }
        .rb-header div, .rb-header span {
            color: #ffffff !important;
        }
        .rb-brand {
            font-size: 21px;
            font-weight: 900;
            color: #ffffff !important;
            letter-spacing: 0.4px;
        }
        .rb-sub {
            font-size: 12.5px;
            color: #fde68a !important;
            font-weight: 800;
            margin-top: 2px;
        }
        .rb-user-chip {
            background: #f59e0b;
            color: #1e1b4b !important;
            padding: 6px 11px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 900;
            white-space: nowrap;
        }

        /* Highlight Status Banner */
        .rb-banner {
            background: linear-gradient(90deg, #15803d 0%, #16a34a 100%);
            border-radius: 14px;
            padding: 10px 14px;
            font-size: 13.5px;
            font-weight: 900;
            color: #ffffff !important;
            margin-bottom: 10px;
            box-shadow: 0 4px 12px rgba(21, 128, 61, 0.22);
        }

        /* Category Pills */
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

        /* Post Card */
        .rb-card {
            background-color: #ffffff;
            border: 1.5px solid #e9d5ff;
            border-radius: 16px;
            padding: 10px;
            margin-bottom: 12px;
            box-shadow: 0 6px 16px rgba(88, 28, 135, 0.08);
        }
        .rb-tag-pill {
            display: inline-block;
            background: #6b21a8;
            color: #ffffff !important;
            font-size: 11px;
            font-weight: 900;
            padding: 3px 10px;
            border-radius: 999px;
            margin-top: 6px;
        }
        .rb-price {
            font-size: 18px;
            font-weight: 900;
            color: #15803d !important;
            margin-top: 6px;
        }
        .rb-title {
            font-size: 14.5px;
            font-weight: 900;
            color: #1e1b4b !important;
            margin-top: 2px;
        }
        .rb-meta {
            font-size: 12px;
            color: #334155 !important;
            font-weight: 700;
            margin-top: 3px;
            line-height: 1.35;
        }
        .rb-desc-box {
            background-color: #faf5ff;
            border-left: 4px solid #6b21a8;
            border-radius: 10px;
            padding: 8px 10px;
            margin-top: 7px;
            font-size: 12.5px;
            font-weight: 600;
            color: #1e1b4b !important;
            white-space: pre-line;
            line-height: 1.42;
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

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
            background-color: #ffffff;
            padding: 6px;
            border-radius: 14px;
            border: 1.5px solid #d8b4fe;
            margin-bottom: 10px;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 10px !important;
            font-weight: 900 !important;
            font-size: 13.5px !important;
            padding: 8px 10px !important;
            color: #4c1d95 !important;
        }
        .stTabs [aria-selected="true"] {
            background: #6b21a8 !important;
            color: #ffffff !important;
        }
        .stTabs [aria-selected="true"] p,
        .stTabs [aria-selected="true"] span {
            color: #ffffff !important;
        }

        /* Inputs & Action Buttons */
        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff !important;
            color: #0f172a !important;
            font-size: 15px !important;
            font-weight: 800 !important;
            border: 1.5px solid #9333ea !important;
            border-radius: 12px !important;
        }
        .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
            background: #6b21a8 !important;
            color: #ffffff !important;
            font-weight: 900 !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 44px !important;
            opacity: 1 !important;
            box-shadow: 0 4px 10px rgba(107, 33, 168, 0.22);
        }
        .stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p,
        .stButton > button span, .stFormSubmitButton > button span, .stDownloadButton > button span {
            color: #ffffff !important;
            font-weight: 900 !important;
        }
        .wa-link-btn {
            display: block;
            text-align: center;
            background: #16a34a;
            color: #ffffff !important;
            padding: 9px 10px;
            border-radius: 11px;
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
      "બધું": ("🛍️", "#6b21a8", "#f3e8ff"),
      "જમીન": ("🏞️", "#15803d", "#dcfce7"),
      "મકાન": ("🏠", "#1d4ed8", "#dbeafe"),
      "દુકાન": ("🏪", "#b45309", "#fef3c7"),
      "ગાડી": ("🚗", "#be123c", "#ffe4e6"),
  }
  DB_FILE = "ramavat_bazar.db"

  def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

  def hash_password(pw):
    return hashlib.sha256(str(pw or "").encode("utf-8")).hexdigest()

  def init_db():
    with get_conn() as conn:
      c = conn.cursor()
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

  init_db()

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
              str(owner_name or "RAMAVAT").strip(),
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

  def make_wa_share_url(
      phone, title, price, category="", location="", deal_type="", desc=""
  ):
    digits = "".join(ch for ch in str(phone or "") if ch.isdigit())
    if len(digits) == 10:
      digits = "91" + digits
    msg = (
        f"*RAMAVAT_BAZAR* {f'[{category}]' if category else ''}\n"
        f"*{title}*\n"
        f"કિંમત: ₹{price:,.0f}"
        f"{f' ({deal_type})' if deal_type else ''}\n"
        f"{f'વિસ્તાર: {location}\n' if location else ''}"
        f"{f'વિગત:\n{desc}\n' if desc else ''}"
        f"{f'સંપર્ક: {phone}' if phone else ''}"
    ).strip()
    enc = urllib.parse.quote(msg)
    return (
        f"https://api.whatsapp.com/send?phone={digits}&text={enc}"
        if digits
        else f"https://api.whatsapp.com/send?text={enc}"
    )

  if "rb_user" not in st.session_state:
    st.session_state.rb_user = None
  if "bazar_post_msg" not in st.session_state:
    st.session_state.bazar_post_msg = ""

  cur_user = st.session_state.rb_user
  user_chip_txt = f"👤 {cur_user[2]}" if cur_user else "✨ Direct Post"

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
            ✓ Direct Post Active • ફોટો & પૂર્ણ ડિસ્ક્રિપ્શન • WhatsApp Share
        </div>
        """,
      unsafe_allow_html=True,
  )

  if st.session_state.bazar_post_msg:
    st.success(st.session_state.bazar_post_msg)
    st.session_state.bazar_post_msg = ""

  tab_home, tab_post, tab_account = st.tabs([
      "🏠 Home",
      "➕ પોસ્ટ મૂકો",
      "👤 Account & Backup",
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
          c_ico, c_fg, c_bg = CAT_STYLES.get(ocat, ("📦", "#6b21a8", "#f3e8ff"))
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
                  " border-radius:12px; display:flex; align-items:center;"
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
                            <span class="rb-tag-pill" style="background:{c_fg};">{c_ico} {ocat}</span>{st_badge}
                            <div class="rb-price">₹{oprice:,.0f}</div>
                            <div class="rb-title">{otitle}</div>
                            <div class="rb-meta">📍 {oloc or '-'} • {odeal}<br>👤 {oname} ({odt})</div>
                            {desc_html}
                            """,
                unsafe_allow_html=True,
            )
            wa_share_link = make_wa_share_url(
                oph, otitle, oprice, ocat, oloc, odeal, odesc
            )
            st.markdown(
                f'<a href="{wa_share_link}" target="_blank" class="wa-link-btn">💬 WhatsApp Share</a>',
                unsafe_allow_html=True,
            )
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
    default_owner = cur_user[2] if cur_user else "RAMAVAT"
    default_phone = cur_user[3] if cur_user else ""
    default_oid = cur_user[0] if cur_user else 1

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
      p_owner = st.text_input("પોસ્ટ કરનારનું નામ:", value=default_owner)
      p_ph = st.text_input(
          "સંપર્ક મોબાઈલ (WhatsApp):", value=default_phone, placeholder="10 અંક"
      )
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
      submitted = st.form_submit_button(
          "✅ RAMAVAT_BAZAR માં પોસ્ટ કરો", use_container_width=True
      )

    if submitted:
      if p_title.strip() and p_price > 0:
        blob = p_img.getvalue() if p_img is not None else None
        fname = p_img.name if p_img is not None else ""
        add_listing(
            default_oid,
            p_owner,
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
        st.session_state.bazar_post_msg = (
            f"✅ '{p_title.strip()}' પોસ્ટ સફળતાપૂર્વક RAMAVAT_BAZAR માં ઉમેરાઈ"
            " ગઈ! '🏠 Home' ટેબમાં જુઓ."
        )
        st.rerun()
      else:
        st.error("❌ કૃપા કરીને શીર્ષક અને કિંમત (0 થી વધુ) લખો.")

  with tab_account:
    st.markdown("### 👤 વૈકલ્પિક લોગિન એકાઉન્ટ & CSV બેકઅપ")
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
