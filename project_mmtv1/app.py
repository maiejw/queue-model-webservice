import streamlit as st
import random
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="СМО веб-сервиса",
    layout="wide"
)

st.title("Моделирование веб-сервиса на основе СМО (M/M/n)")

st.markdown("""
Данное приложение моделирует работу веб-сервиса как многоканальной
системы массового обслуживания.

Параметры модели:

- λ — интенсивность поступления запросов
- μ — интенсивность обслуживания
- n — количество серверов
""")

col1, col2 = st.columns(2)

with col1:
    arrival_rate = st.slider(
        "Интенсивность потока λ",
        min_value=1,
        max_value=20,
        value=5
    )

    service_rate = st.slider(
        "Скорость обслуживания μ",
        min_value=1,
        max_value=10,
        value=2
    )

with col2:
    servers = st.slider(
        "Количество серверов n",
        min_value=1,
        max_value=10,
        value=3
    )

    simulation_time = st.slider(
        "Время моделирования",
        min_value=50,
        max_value=1000,
        value=300
    )

run = st.button("▶ Запустить моделирование")

if run:

    queue = []
    server_busy_until = [0] * servers

    served_requests = 0
    total_wait_time = 0

    queue_history = []
    utilization_history = []

    for t in range(simulation_time):

        arrivals = random.randint(
            0,
            arrival_rate
        )

        for _ in range(arrivals):
            queue.append(t)

        busy_count = 0

        for i in range(servers):

            if server_busy_until[i] > t:
                busy_count += 1

            if server_busy_until[i] <= t and queue:

                request_time = queue.pop(0)

                wait_time = t - request_time
                total_wait_time += wait_time

                service_duration = random.randint(
                    1,
                    service_rate
                )

                server_busy_until[i] = t + service_duration

                served_requests += 1
                busy_count += 1

        queue_history.append(len(queue))
        utilization_history.append(
            busy_count / servers
        )

    avg_wait = (
        total_wait_time / served_requests
        if served_requests > 0
        else 0
    )

    avg_queue = sum(queue_history) / len(queue_history)

    avg_utilization = (
        sum(utilization_history)
        / len(utilization_history)
    )

    st.success("Моделирование завершено")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Обработано запросов",
        served_requests
    )

    c2.metric(
        "Среднее ожидание",
        round(avg_wait, 2)
    )

    c3.metric(
        "Средняя очередь",
        round(avg_queue, 2)
    )

    c4.metric(
        "Загрузка серверов",
        f"{avg_utilization*100:.1f}%"
    )

    st.subheader("График изменения очереди")

    fig1, ax1 = plt.subplots(
        figsize=(10, 4)
    )

    ax1.plot(queue_history)

    ax1.set_xlabel("Время")
    ax1.set_ylabel("Размер очереди")
    ax1.grid(True)

    st.pyplot(fig1)

    st.subheader("Загрузка серверов")

    fig2, ax2 = plt.subplots(
        figsize=(10, 4)
    )

    ax2.plot(utilization_history)

    ax2.set_xlabel("Время")
    ax2.set_ylabel("Коэффициент загрузки")
    ax2.grid(True)

    st.pyplot(fig2)

    st.subheader("Таблица результатов")

    df = pd.DataFrame({
        "Показатель": [
            "Обработано запросов",
            "Среднее ожидание",
            "Средняя очередь",
            "Загрузка серверов"
        ],
        "Значение": [
            served_requests,
            round(avg_wait, 2),
            round(avg_queue, 2),
            round(avg_utilization, 2)
        ]
    })

    st.dataframe(
        df,
        use_container_width=True
    )

    st.info(
        "Увеличение λ приводит к росту очереди и времени ожидания. "
        "Увеличение количества серверов позволяет снизить нагрузку."
    )