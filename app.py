import streamlit as st

# Настройка страницы (название вкладки и иконка)
st.set_page_config(page_title="Calcolatore Fidenza", page_icon="🏭")

# Стили для красоты (увеличим шрифт для удобства на телефоне)
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        height: 3em;
        font-size: 20px;
        background-color: #007bff;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("Calcolatore di Produzione 🛠️")

# Выбор модели (Меню)
modello = st.selectbox(
    "Seleziona il Modello:",
    ["Modello 370", "Modello 400", "Modello 470"]
)

# Ввод количества
quantita = st.number_input("Inserisci quantità (metri/pz):", min_value=0.0, step=1.0)

# Логика коэффициентов (здесь укажи свои реальные цифры)
if modello == "Modello 370":
    coefficiente = 1.2
elif modello == "Modello 400":
    coefficiente = 1.5
else:
    coefficiente = 1.8

# Кнопка расчета
if st.button("CALCOLA RISULTATO"):
    if quantita > 0:
        risultato = quantita * coefficiente
        st.success(f"### Risultato per {modello}: **{risultato:.2f}**")
        
        # Инфо-блок
        st.info(f"Coefficiente applicato: {coefficiente}")
        
        # Запись в историю (временно, пока открыта сессия)
        with open("log_produzione.txt", "a") as f:
            f.write(f"Modello: {modello}, Qta: {quantita}, Risultato: {risultato}\n")
    else:
        st.warning("Per favore, inserisci una quantità maggiore di 0")

st.caption("Sviluppato per ottimizzare il lavoro in officina | 2026")