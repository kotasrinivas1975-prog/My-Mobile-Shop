import streamlit as st
from pathlib import Path
from urllib.parse import quote
SHOP = "My Mobile Shop"
PHONE = ""  # Enter country code and phone digits, e.g. 91 followed by 10 digits
ADDRESS = ""  # Enter actual shop address
ROOT = Path(__file__).parent
st.set_page_config(page_title=SHOP, page_icon="📱", layout="wide")
st.markdown("""<style>
.stApp {background: #101426; color: #f4f5ff;}
[data-testid="stHeader"] {background: transparent;}
h1,h2,h3,p {color: #f4f5ff;}
[data-testid="stImage"] img {border-radius: 14px;}
</style>""", unsafe_allow_html=True)
st.title(SHOP)
st.caption("Smartphones • Accessories • Festive enquiries")
st.image(str(ROOT/"images/hero.jpg"), use_container_width=True)
st.header("Christmas & New Year 2027")
for col, name, title in zip(st.columns(2), ["christmas","newyear"], ["Christmas specials","New Year specials"]):
    with col:
        st.image(str(ROOT/f"images/{name}.jpg"), use_container_width=True)
        st.subheader(title)
        st.write("Contact the shop for confirmed prices and availability.")
st.header("Explore our catalogue")
items = [("latest","Latest smartphones"),("premium","Premium mobiles"),("budget","Budget mobiles"),("accessories","Accessories"),("repair","Repair enquiries"),("store","Store concept"),("brands","Brands to enquire about")]
for start in range(0,len(items),2):
    for col,(name,title) in zip(st.columns(2),items[start:start+2]):
        with col:
            st.image(str(ROOT/f"images/{name}.jpg"), use_container_width=True)
            st.subheader(title)
st.header("Contact us")
if PHONE:
    st.link_button("WhatsApp enquiry",f"https://wa.me/{PHONE}?text="+quote("Hello, I would like to enquire about mobile offers."))
    st.write("Call: "+PHONE)
if ADDRESS:
    st.write(ADDRESS)
    st.link_button("Google Maps","https://www.google.com/maps/search/?api=1&query="+quote(ADDRESS))
if not PHONE or not ADDRESS:
    st.info("Shop owner: update PHONE and ADDRESS in app.py before publishing.")
st.caption("Illustrative images. Confirm products, services and offers with the shop.")
