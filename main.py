import streamlit as st
import pandas as pd

# ================================
# Dados
# ================================
ips = pd.DataFrame([
    {"IP": "192.168.0.55", "Origem": "Brasil", "Ataque": "SSH Brute Force", "Honeypot": "Honeypot-SSH-01", "Data/Hora": "16/09/2025 14:32"},
    {"IP": "10.10.10.45", "Origem": "EUA", "Ataque": "SQL Injection", "Honeypot": "Honeypot-HTTP-01", "Data/Hora": "16/09/2025 14:35"},
    {"IP": "172.20.5.77", "Origem": "Rússia", "Ataque": "Port Scan", "Honeypot": "Honeypot-DB-01", "Data/Hora": "16/09/2025 14:40"}
])

honeypots = pd.DataFrame([
    {"Nome": "Honeypot-SSH-01", "Tipo": "SSH", "Status": "Online"},
    {"Nome": "Honeypot-HTTP-01", "Tipo": "HTTP", "Status": "Offline"},
    {"Nome": "Honeypot-DB-01", "Tipo": "MySQL", "Status": "Online"}
])

logs = {
    "Honeypot-SSH-01": [
        "[14:32] Tentativa de login malicioso no IP 192.168.0.55",
        "[14:33] Honeypot SSH respondeu a conexão suspeita"
    ],
    "Honeypot-HTTP-01": [
        "[14:35] IP 10.10.10.45 tentou SQL Injection e foi bloqueado automaticamente"
    ],
    "Honeypot-DB-01": [
        "[14:40] Scanner detectado no IP 172.20.5.77"
    ]
}

# ================================
# Layout da Aplicação
# ================================
st.set_page_config(page_title="Painel de Segurança", layout="wide")
st.sidebar.title("📌 Navegação")
menu = st.sidebar.radio("Escolha a seção:", ["IPs Maliciosos", "Logs", "Honeypots", "Criar VM com Honeypot", "Chat de Criação de VMs"])

# Página: IPs Maliciosos
if menu == "IPs Maliciosos":
    st.title("🚨 IPs Maliciosos Detectados")
    st.dataframe(ips, use_container_width=True)

# Página: Logs por Honeypot (GRID com 2 por linha)
elif menu == "Logs":
    st.title("📜 Logs de Atividade por Honeypot")

    hp_items = list(logs.items())
    cols_per_row = 2

    for i in range(0, len(hp_items), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, col in enumerate(cols):
            idx = i + j
            if idx < len(hp_items):
                honeypot_name, entries = hp_items[idx]
                with col:
                    st.subheader(f"🔹 {honeypot_name} ({len(entries)} eventos)")
                    processed_lines = []
                    for line in entries:
                        l = line
                        if "SQL Injection" in line:
                            l = l.replace("SQL Injection", "SQL Injection 🚨").replace("bloqueado", "bloqueado 🔒")
                        elif "Brute Force" in line or "login malicioso" in line.lower():
                            l = l + " ⚠️"
                        elif "Scanner" in line or "Port Scan" in line:
                            l = l + " 🔍"
                        processed_lines.append(l)
                    log_text = "  ".join(processed_lines) if len(processed_lines) == 1 else "\n".join(processed_lines)
                    st.code(log_text, language="bash")
                    st.write("")

# Página: Honeypots
elif menu == "Honeypots":
    st.title("🛡️ Gerenciamento de Honeypots")
    st.dataframe(honeypots, use_container_width=True)

# Página: Criar VM com Honeypot
elif menu == "Criar VM com Honeypot":
    st.title("🆕 Criar Nova VM com Honeypot")
    if "new_vm" not in st.session_state:
        st.session_state.new_vm = False
    if not st.session_state.new_vm:
        if st.button("Criar Nova VM com Honeypot"):
            st.session_state.new_vm = True
    if st.session_state.new_vm:
        tipo_honeypot = st.selectbox("Selecione o tipo de Honeypot", ["SSH", "HTTP", "MySQL"])
        nome_vm = st.text_input("Nome da VM")
        if st.button("Confirmar Criação"):
            st.success(f"VM {nome_vm} com Honeypot {tipo_honeypot} sendo criada!")
            st.session_state.new_vm = False  # Reseta após criação

# Página: Chat de Criação de VMs
elif menu == "Chat de Criação de VMs":
    st.title("💬 Chat de Criação de VMs")
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    prompt = st.chat_input("Digite sua solicitação...")
    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        st.chat_message("user").write(prompt)
        if "Criar VM" in prompt and "Honeypot" in prompt:
            if "SSH" in prompt:
                response = "VM com Honeypot SSH sendo criada."
                st.chat_message("assistant").write(response)
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            elif "HTTP" in prompt:
                response = "VM com Honeypot HTTP sendo criada."
                st.chat_message("assistant").write(response)
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            elif "MySQL" in prompt:
                response = "VM com Honeypot MySQL sendo criada."
                st.chat_message("assistant").write(response)
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            else:
                response = "Especifique o tipo de Honeypot (SSH, HTTP ou MySQL)."
                st.chat_message("assistant").write(response)
                st.session_state.chat_history.append({"role": "assistant", "content": response})
        else:
            response = "Por favor, especifique 'Criar VM com Honeypot' e o tipo desejado (ex.: SSH)."
            st.chat_message("assistant").write(response)
            st.session_state.chat_history.append({"role": "assistant", "content": response})