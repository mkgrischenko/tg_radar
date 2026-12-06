import streamlit as st

# Настройка страницы
st.set_page_config(page_title="TG Radar", layout="wide")

# Если пользователь еще не авторизован
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("Добро пожаловать в TG Radar")
    st.subheader("Вход в систему")
    
    with st.form("login_form"):
        api_id = st.text_input("API ID", help="Получите на my.telegram.org")
        api_hash = st.text_input("API HASH", type="password")
        submit = st.form_submit_button("Войти")
        
        if submit:
            if not api_id or not api_hash:
                st.error("Ошибка: Заполните все поля.")
            elif not api_id.isdigit():
                st.error("Ошибка: API ID должен состоять только из цифр.")
            else:
                st.session_state.authenticated = True
                st.session_state.api_id = api_id
                st.success("API успешно подключено!")
                st.rerun()
else:
    st.sidebar.title("TG Radar")
    st.sidebar.write(f"Профиль: Пользователь\n\n*(API ID: {st.session_state.api_id})*")
    st.sidebar.divider()
    
    menu = st.sidebar.radio(
        "Навигация",
        ["Главная", "Парсер и дедлайны", "Нейросеть", "Напоминалка", "Графики"]
    )
    
    if menu == "Главная":
        st.title("Главная панель")
        st.info("Выберите раздел в меню слева.")
    elif menu == "Парсер и дедлайны":
        st.title("📅 Дедлайны")
        st.write("Здесь будет список найденных дат.")
    elif menu == "Нейросеть":
        st.title("🧠 Нейросеть")
        st.write("Здесь будет анализ заданий.")
    elif menu == "Напоминалка":
        st.title("🔔 Напоминалка")
        st.write("Здесь будут настройки уведомлений.")
    elif menu == "Графики":
        st.title("📊 Статистика")
        st.write("Здесь будут графики активности.")
        
    if st.sidebar.button("Выйти"):
        st.session_state.authenticated = False
        st.rerun()