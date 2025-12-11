import streamlit as st
import system_module
import network_module

# Streamlit UI Module
def dashboard():
    st.title("System & Network Analyzer")
cpu = system_module.get_cpu_info()
st.metric("CPU Usage", f"{cpu['cpu_percent']}%")
mem = system_module.get_memory_info()
st.metric("Memory Usage", f"{mem['percent']}%")
st.write("Interfaces:", network_module.get_interfaces())
st.write("Connections:", network_module.get_connections())
