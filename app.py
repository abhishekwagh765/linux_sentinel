import streamlit as st
import audit

st.set_page_config(
    page_title="Linux Security Audit Tool",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Linux Security Audit Tool")

st.markdown("### Linux Security Assessment Dashboard")

st.write(
    """
This tool performs basic Linux security and system health checks.

Click the button below to start the audit.
"""
)

if st.button("Run Security Audit"):

    # ----------------------------
    # System Information
    # ----------------------------

    st.header("🖥️ System Information")

    st.write("**Hostname**")
    st.code(audit.get_hostname())

    st.write("**Operating System**")
    st.code(audit.get_os())

    st.write("**Kernel Version**")
    st.code(audit.get_kernel())

    st.write("**Architecture**")
    st.code(audit.get_architecture())

    st.write("**System Uptime**")
    st.code(audit.get_uptime())

    st.divider()

    # ----------------------------
    # Resource Usage
    # ----------------------------

    st.header("📊 Resource Usage")

    cpu = audit.get_cpu_usage()
    st.metric("CPU Usage", cpu)

    st.subheader("Memory Usage")
    st.table(audit.get_memory_usage())

    st.subheader("Disk Usage")
    st.table(audit.get_disk_usage())

    st.divider()

    # ----------------------------
    # Logged-in Users
    # ----------------------------

    st.header("👤 Logged-in Users")

    st.code(audit.get_logged_users())
