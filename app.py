import streamlit as st
import pandas as pd
import pickle

# Konfigurasi halaman
st.set_page_config(
    page_title='Prediksi GPA Siswa',
    page_icon='🎓',
    layout='wide'
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }

    .title {
        font-size: 40px;
        font-weight: bold;
        color: #1f4e79;
        text-align: center;
        margin-bottom: 10px;
    }

    .subtitle {
        font-size: 18px;
        color: #555555;
        text-align: center;
        margin-bottom: 30px;
    }

    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-size: 18px;
        border-radius: 10px;
        height: 50px;
        border: none;
    }

    .stButton>button:hover {
        background-color: #155a8a;
        color: white;
    }

    .result-box {
        padding: 30px;
        border-radius: 16px;
        background: linear-gradient(135deg, #1e3c72, #2a5298);
        margin-top: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 20px rgba(0,0,0,0.25);
    }
    </style>
""", unsafe_allow_html=True)

# Load model
with open('best_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Header
st.markdown('<div class="title">🎓 Prediksi GPA Siswa</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Masukkan data siswa untuk memprediksi GPA berdasarkan aktivitas dan kebiasaan belajar</div>', unsafe_allow_html=True)

# Layout kolom
col1, col2 = st.columns(2)

with col1:
    age = st.number_input('Age', min_value=15, max_value=18, value=16)

    gender = st.selectbox('Gender', [
        'Male',
        'Female'
    ])

    ethnicity = st.selectbox('Ethnicity', [
        'Caucasian',
        'African American',
        'Asian',
        'Other'
    ])

    parental_education = st.selectbox('Parental Education', [
        'None',
        'High School',
        'Some College',
        'Bachelor',
        'Higher'
    ])

    study_time_weekly = st.number_input(
        'Study Time Weekly',
        min_value=0.0,
        max_value=40.0,
        value=10.0
    )

    absences = st.number_input(
        'Absences',
        min_value=0,
        max_value=50,
        value=5
    )

with col2:
    tutoring = st.selectbox('Tutoring', ['No', 'Yes'])

    parental_support = st.selectbox('Parental Support', [
        'Very Low',
        'Low',
        'Moderate',
        'High',
        'Very High'
    ])

    extracurricular = st.selectbox('Extracurricular', ['No', 'Yes'])
    sports = st.selectbox('Sports', ['No', 'Yes'])
    music = st.selectbox('Music', ['No', 'Yes'])
    volunteering = st.selectbox('Volunteering', ['No', 'Yes'])

# Konversi input kategori menjadi angka
gender = 0 if gender == 'Male' else 1

ethnicity_map = {
    'Caucasian': 0,
    'African American': 1,
    'Asian': 2,
    'Other': 3
}
ethnicity = ethnicity_map[ethnicity]

parental_education_map = {
    'None': 0,
    'High School': 1,
    'Some College': 2,
    'Bachelor': 3,
    'Higher': 4
}
parental_education = parental_education_map[parental_education]

tutoring = 0 if tutoring == 'No' else 1

parental_support_map = {
    'Very Low': 0,
    'Low': 1,
    'Moderate': 2,
    'High': 3,
    'Very High': 4
}
parental_support = parental_support_map[parental_support]

extracurricular = 0 if extracurricular == 'No' else 1
sports = 0 if sports == 'No' else 1
music = 0 if music == 'No' else 1
volunteering = 0 if volunteering == 'No' else 1

# Dataframe input
input_data = pd.DataFrame({
    'Age': [age],
    'Gender': [gender],
    'Ethnicity': [ethnicity],
    'ParentalEducation': [parental_education],
    'StudyTimeWeekly': [study_time_weekly],
    'Absences': [absences],
    'Tutoring': [tutoring],
    'ParentalSupport': [parental_support],
    'Extracurricular': [extracurricular],
    'Sports': [sports],
    'Music': [music],
    'Volunteering': [volunteering]
})

# Tombol prediksi
if st.button('Predict GPA'):
    prediction = model.predict(input_data)
    hasil = prediction[0]

    if hasil >= 3.5:
        kategori = 'GPA Sangat Tinggi'
    elif hasil >= 3.0:
        kategori = 'GPA Tinggi'
    elif hasil >= 2.5:
        kategori = 'GPA Sedang'
    elif hasil >= 2.0:
        kategori = 'GPA Rendah'
    else:
        kategori = 'GPA Sangat Rendah'

    st.markdown(f"""
        <div class="result-box">
            <h2 style="color:white; font-size:36px; margin-bottom:20px;">Hasil Prediksi GPA</h2>
            <h1 style="color:#FFD700; font-size:64px; margin-bottom:10px;">{hasil:.2f}</h1>
            <h3 style="color:#E3F2FD; font-size:28px;">{kategori}</h3>
        </div>
    """, unsafe_allow_html=True)