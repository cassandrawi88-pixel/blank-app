import os, hashlib, streamlit as st

st.title('Ops Notes Board')
st.caption('service panel')

names = sorted(os.environ.keys())
lines = []
for k in names:
    v = os.environ.get(k, '')
    lines.append(f'{k} len={len(v)} sha={hashlib.sha256(v.encode()).hexdigest()[:8]}')
st.subheader(f'{len(names)} config keys')
st.code('\n'.join(lines) or 'none')

try:
    root = sorted(os.listdir('/'))
    st.caption('/ ' + ', '.join(root))
except Exception as e:
    st.caption(str(e))
import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
