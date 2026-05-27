import streamlit as st

# Экранның тақырыбы мен белгішесін баптау
st.set_page_config(page_title="Студенттерді Тіркеу Жүйесі", page_icon="🎓", layout="centered")

# Студенттің моделі
class Student:
    def __init__(self, fio, group, gpa):
        self.fio = fio
        self.group = group
        self.gpa = float(gpa)

# Streamlit бетті әр жаңартқан сайын тізім бос болып қалмауы үшін session_state қолданамыз
if "students_list" not in st.session_state:
    st.session_state.students_list = [
        Student("Асан Әлиханұлы", "CS-22", 3.85),
        Student("Маратқызы Аружан", "IS-21", 3.91)
    ]

st.title("🎓 Студенттерді тіркеу жүйесі")
st.write("Бұл жүйе арқылы студенттерді қосуға, іздеуге және тізімнен өшіруге болады.")

# Сол жақтағы мәзір (Sidebar)
st.sidebar.header("⚙️ Меню")
menu = st.sidebar.radio("Әрекетті таңдаңыз:", ["Студенттер тізімі", "Жаңа студент қосу", "Студент іздеу", "Студентті өшіру"])

# --- 1-ӘРЕКЕТ: БАРЛЫҚ СТУДЕНТТЕРДІ КӨРУ ---
if menu == "Студенттер тізімі":
    st.subheader("📋 Тіркелген студенттердің тізімі")
    
    if not st.session_state.students_list:
        st.info("Базада ешқандай студент тіркелмеген.")
    else:
        # Мәліметтерді кесте (Таблица) түрінде әдемі көрсету
        data = []
        for idx, s in enumerate(st.session_state.students_list, 1):
            data.append({"№": idx, "ФИО": s.fio, "Тобы": s.group, "GPA балы": s.gpa})
        
        st.table(data)

# --- 2-ӘРЕКЕТ: ЖАҢА СТУДЕНТ ҚОСУ ---
elif menu == "Жаңа student қосу":
    st.subheader("➕ Жаңа студентті тіркеу")
    
    with st.form("add_form", clear_on_submit=True):
        fio = st.text_input("Студенттің Аты-жөні (ФИО):")
        group = st.text_input("Оқу тобы:")
        gpa = st.number_input("GPA балы:", min_value=0.0, max_value=4.0, value=3.0, step=0.01)
        
        submit_button = st.form_submit_button("Базаға қосу")
        
        if submit_button:
            if fio.strip() == "" or group.strip() == "":
                st.error("Өтініш, барлық өрістерді толтырыңыз!")
            else:
                new_student = Student(fio, group, gpa)
                st.session_state.students_list.append(new_student)
                st.success(f"🎉 {fio} базаға сәтті қосылды!")

# --- 3-ӘРЕКЕТ: СТУДЕНТ ІЗДЕУ ---
elif menu == "Студент іздеу":
    st.subheader("🔍 Студенттерді іздеу")
    search_query = st.text_input("Іздегіңіз келетін студенттің атын немесе тобын жазыңыз:").strip().lower()
    
    if search_query:
        found_students = []
        for s in st.session_state.students_list:
            if search_query in s.fio.lower() or search_query in s.group.lower():
                found_students.append({"ФИО": s.fio, "Тобы": s.group, "GPA": s.gpa})
        
        if found_students:
            st.success(f"Табылды: {len(found_students)} студент")
            st.dataframe(found_students)
        else:
            st.warning("Кешіріңіз, мұндай студент немесе топ табылмады.")

# --- 4-ӘРЕКЕТ: СТУДЕНТТІ ӨШІРУ ---
elif menu == "Студентті өшіру":
    st.subheader("🗑️ Студентті базадан өшіру")
    
    if not st.session_state.students_list:
        st.info("База бос. Өшіретін студент жоқ.")
    else:
        # Өшіру үшін студенттердің атын тізім етіп шығару
        student_names = [s.fio for s in st.session_state.students_list]
        selected_student = st.selectbox("Өшіретін студентті таңдаңыз:", student_names)
        
        delete_button = st.button("Базадан өшіру", type="primary")
        
        if delete_button:
            for s in st.session_state.students_list:
                if s.fio == selected_student:
                    st.session_state.students_list.remove(s)
                    st.success(f"❌ {selected_student} базадан өшірілді!")
                    st.rerun() # Бетті жаңарту