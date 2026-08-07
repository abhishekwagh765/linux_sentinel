import streamlit as st
import audit
import plotly.graph_objects as go


# -------------------------
# Page Configuration
# -------------------------

st.set_page_config(
    page_title="Linux Security Audit",
    page_icon="🛡️",
    layout="wide"
)


# -------------------------
# Custom CSS
# -------------------------

st.markdown("""
<style>

body {
    background-color:#0e1117;
}


.card {

    background-color:#161b22;
    padding:20px;
    border-radius:15px;
    border:1px solid #30363d;
    text-align:center;

}


.title {

    color:#00ff99;
    font-size:35px;
    font-weight:bold;

}


</style>

""",unsafe_allow_html=True)



# -------------------------
# Header
# -------------------------

st.markdown(
    "<div class='title'>🛡️ Linux Security Audit Platform</div>",
    unsafe_allow_html=True
)


st.write(
    "Automated vulnerability and security configuration assessment"
)



# -------------------------
# Sidebar
# -------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Dashboard",
        "System Audit",
        "Network",
        "Security Checks"
    ]
)



# -------------------------
# Dashboard
# -------------------------

if page=="Dashboard":


    st.subheader("Security Overview")


    col1,col2,col3=st.columns(3)


    with col1:

        st.metric(
            "Security Score",
            "85/100"
        )


    with col2:

        st.metric(
            "Firewall",
            "Active"
        )


    with col3:

        st.metric(
            "Risk Level",
            "LOW"
        )



    st.subheader("System Resources")


    c1,c2,c3=st.columns(3)


    with c1:

        st.metric(
            "CPU",
            audit.cpu_usage()
        )


    with c2:

        mem=audit.memory_usage()

        st.metric(
            "RAM",
            mem["Usage"]
        )


    with c3:

        disk=audit.disk_usage()

        st.metric(
            "Disk",
            disk["Usage"]
        )



    # Gauge Chart


    fig=go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=85,
            title={
                "text":"Security Score"
            },
            gauge={
                "axis":{
                    "range":[0,100]
                },

                "bar":{
                    "color":"lime"
                }
            }
        )
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



# -------------------------
# System Audit
# -------------------------

elif page=="System Audit":


    st.header("🖥️ System Information")


    data=audit.system_info()


    for k,v in data.items():

        st.write(
            f"**{k}:** {v}"
        )



# -------------------------
# Network
# -------------------------

elif page=="Network":


    st.header("🌐 Network Analysis")


    if st.button("Scan Ports"):

        st.code(
            audit.open_ports()
        )



# -------------------------
# Security Checks
# -------------------------

elif page=="Security Checks":


    st.header("🔐 Security Configuration")


    col1,col2=st.columns(2)


    with col1:


        if st.button("Firewall Check"):


            st.success(
                audit.firewall_status()
            )



    with col2:


        if st.button("SSH Check"):


            result=audit.ssh_check()


            for k,v in result.items():

                st.write(
                    f"{k}: {v}"
                )
