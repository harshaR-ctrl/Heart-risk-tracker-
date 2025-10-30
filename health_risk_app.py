import streamlit as st
import pandas as pd
import joblib

# ---- Modern Neutral-Dark Dashboard CSS ----
dashboard_css = '''
<style>
body {
    background: linear-gradient(120deg, #22293b 0%, #3a5063 100%) !important;
}
[data-testid="stAppViewContainer"], .stApp, .main, .block-container {
   background: #212635 !important;
}
h1, .stTitle {
    color: #00dfb4 !important;
    font-family: 'Segoe UI', 'Roboto', Arial, sans-serif;
    text-shadow: 0 2px 10px #021b1d88;
    letter-spacing: 0.5px;
}
.stMarkdown, .stCaption, .caption, .stText, *, body, html {
    color: #eceff4 !important;
    font-family: 'Segoe UI', 'Roboto', Arial, sans-serif;
    font-size: 1.09rem !important;
    font-weight: 500;
}
.stButton>button {
    background: linear-gradient(94deg, #00c6a7 0%, #007991 100%);
    color: #fff;
    font-weight: 600;
    border-radius: 10px;
    box-shadow: 0 1px 10px #021b1df7;
    font-size: 1.08rem;
    margin: 4px 0;
    outline: none !important;
    border: none !important;
    transition: background 0.28s, box-shadow 0.18s;
}
.stButton>button:hover {
    background: linear-gradient(95deg, #007991 0%, #00c6a7 100%);
    color: #fff;
    box-shadow: 0 2px 16px #00dfb499;
}
.stSidebar, section[data-testid="stSidebar"] {
    background: linear-gradient(145deg, #283144 0%, #232d39 100%) !important;
    border-right: 2px solid #00dfb449;
}
.chat-card {
    background: #273041;
    border-radius: 14px;
    box-shadow: 0 2px 18px #00dfb433;
    margin-bottom: 16px;
    padding: 15px 22px 12px;
    color: #eceff4;
}
.emph {
    color: #00dfb4; font-weight:600;
}
hr {border-color:#05273344;}
.section-card {
  background: #263043bb;
  border-radius: 16px;
  box-shadow: 0 2px 16px #00484f55;
  padding: 2rem 2rem 1.5rem 2rem;
  margin-bottom: 2rem;
  margin-top: 1.25rem;
}
::-webkit-scrollbar-thumb { background: #00dfb4; border-radius:8px;} 
::-webkit-scrollbar { background: #22293b; }
label, .stNumberInput label, .stSelectbox label {color: #a7b7c7 !important; font-size:1rem; font-weight:600;}
</style>
'''
st.markdown(dashboard_css, unsafe_allow_html=True)

# Load model and encoders
def load_all():
    clf = joblib.load("health_risk_rf_model.pkl")
    encoders = joblib.load("feature_encoders.pkl")
    y_enc = joblib.load("label_encoder_y.pkl")
    return clf, encoders, y_enc

clf, encoders, label_encoder_y = load_all()

# ---- Sidebar Previous Chats ----
st.sidebar.title("💬 Previous Chats")
if 'messages' not in st.session_state:
    st.session_state['messages'] = []
if 'bmi_prefill' not in st.session_state:
    st.session_state['bmi_prefill'] = 22.0
if 'weight_prefill' not in st.session_state:
    st.session_state['weight_prefill'] = 70.0
if 'height_prefill' not in st.session_state:
    st.session_state['height_prefill'] = 170.0

def format_user(req):
    emj = {
        'age': '🎂', 'exercise': '🏃', 'sleep': '😴', 'sugar_intake': '🍭', 'smoking': '🚬', 'alcohol': '🍷',
        'married': '💍', 'profession': '💼', 'bmi': '🩺', 'weight': '⚖️', 'height': '📏'
    }
    pretty = []
    for k, v in req.items():
        pretty.append(f"{emj.get(k,k)} <span class='emph'>{k.replace('_',' ').capitalize()}</span>: {v}")
    return '<br/>'.join(pretty)

for i, (req, resp) in enumerate(st.session_state['messages']):
    st.sidebar.markdown(
        f"<div class='chat-card'><b>🧑‍💼 You:</b><br/>{format_user(req)}<br/><b>🤖 Bot:</b><br/>{resp}</div>",
        unsafe_allow_html=True
    )

# ---- Main Title ----
st.markdown('<div style="margin-bottom:0.4rem"></div>', unsafe_allow_html=True)
st.title("🩺 Lifestyle & Health Risk Assistant")
st.caption("A professional tool for advanced risk tracking and health conversation.")

# ---- BMI Calculator Section ----
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader('BMI Calculator')
st.write('Calculate your BMI and use the value below.')
bmi_weight = st.number_input('Weight for BMI (kg)', min_value=10.0, max_value=200.0, value=st.session_state['weight_prefill'], key='side_weight', step=0.5, format="%.1f")
bmi_height = st.number_input('Height for BMI (cm)', min_value=50.0, max_value=250.0, value=st.session_state['height_prefill'], key='side_height', step=1.0, format="%.0f")
if st.button('Calculate BMI 🩺'):
    bmi_val = bmi_weight / ((bmi_height/100)**2)
    st.success(f'Your BMI is: {bmi_val:.2f}')
    st.session_state['bmi_prefill'] = round(bmi_val, 2)
    st.session_state['weight_prefill'] = bmi_weight
    st.session_state['height_prefill'] = bmi_height
st.markdown('</div>', unsafe_allow_html=True)

# ---- User Input Form Card ----
st.markdown('<div class="section-card">', unsafe_allow_html=True)
def user_input():
    age = st.number_input('🎂 Age', min_value=1, max_value=120, value=30)
    weight = st.number_input('⚖️ Weight (kg)', min_value=10.0, max_value=200.0, value=st.session_state['weight_prefill'], key='main_weight', step=0.5, format="%.1f")
    height = st.number_input('📏 Height (cm)', min_value=50.0, max_value=250.0, value=st.session_state['height_prefill'], key='main_height', step=1.0, format="%.0f")
    exercise = st.selectbox('🏃 Exercise Level', ['none', 'low', 'medium', 'high'])
    sleep = st.number_input('😴 Average Sleep per Night (hours)', min_value=0.0, max_value=15.0, value=7.0)
    sugar_intake = st.selectbox('🍭 Sugar Intake', ['low', 'medium', 'high'])
    smoking = st.selectbox('🚬 Smoking', ['no', 'yes'])
    alcohol = st.selectbox('🍷 Alcohol', ['no', 'yes'])
    married = st.selectbox('💍 Married', ['no', 'yes'])
    profession = st.selectbox('💼 Profession', ['office_worker', 'teacher', 'artist', 'farmer', 'driver', 'engineer', 'doctor', 'student'])
    bmi = st.number_input('🩺 BMI', min_value=10.0, max_value=60.0, value=st.session_state['bmi_prefill'])
    # Do not update session state for weight/height from here, so BMI calculator is always synced to both sections
    return {
        'age': age, 'weight': weight, 'height': height, 'exercise': exercise, 'sleep': sleep, 'sugar_intake': sugar_intake,
        'smoking': smoking, 'alcohol': alcohol, 'married': married, 'profession': profession, 'bmi': bmi
    }
with st.form(key='user_form'):
    user_inputs = user_input()
    submitted = st.form_submit_button("Submit & Predict 🩺")
st.markdown('</div>', unsafe_allow_html=True)

if submitted:
    prompts = [
        "Here's your data review:",
        "Running assessment — let's see your risk level!",
        "Advanced prediction in progress..."
    ]
    input_df = pd.DataFrame([user_inputs])
    for col, enc in encoders.items():
        if col in input_df.columns:
            input_df[col] = enc.transform(input_df[col].astype(str))
    pred = clf.predict(input_df[clf.feature_names_in_])
    pred_label = label_encoder_y.inverse_transform(pred)[0]
    tip = "" if pred_label.lower() == 'low' else "<b>Tip:</b> For improved results, maintain balanced nutrition and regular exercise."
    msg = f"{prompts[len(st.session_state['messages'])%len(prompts)]} <br/><b style='color:#00dfb4;font-size:20px'>Risk: {pred_label.upper()}</b>.<br/>{tip}"
    st.session_state['messages'].append((user_inputs, msg))

# ---- Display last chat in main window as Card ----
if st.session_state['messages']:
    req, resp = st.session_state['messages'][-1]
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown(f"##### 🧑‍💼 <span class='emph'>Your Input:</span>", unsafe_allow_html=True)
    st.markdown(format_user(req), unsafe_allow_html=True)
    st.markdown(f"---\n🤖 <span class='emph'>Assistant Response:</span><br/>{resp}", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="section-card"><b style="color:#00dfb4">Start your session by entering details above for a professional risk assessment.</b></div>', unsafe_allow_html=True)
