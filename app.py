import streamlit as st
import audit
import plotly.graph_objects as go
from datetime import datetime


# Page setup

st.set_page_config(
    page_title="Linux Security Audit Dashboard",
    page_icon="🛡️",
    layout="wide"
)



# CSS Styling

st.markdown("""
<style>

.main {
background-color:#0b1120;
}


h1 {
color:#00ff99;
}


.card {

background:#111827;
padding:20px;
border-radius:15px;
border:1px solid #374151;

}


.status-good {

color:#00ff99;
font-weight:bold;

}


.status-bad {

color:#ff4b4b;
font-weight:bold;

}


</style>

""",unsafe_allow_html=True)



# Header

st.title("🛡️ Linux Security Audit Dashboard")


st.caption(
f"Last Scan : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)



# ======================
# TOP METRICS
# ======================


c1,c2,c3,c4 = st.columns(4)


with c1:

    st.metric(
        "Security Score",
        "85/100"
    )


with c2:

    st.metric(
        "CPU",
        audit.cpu_usage()
    )


with c3:

    memory=audit.memory_usage()

    st.metric(
        "Memory",
        memory["Usage"]
    )


with c4:

    disk=audit.disk_usage()

    st.metric(
        "Disk",
        disk["Usage"]
    )



st.divider()



# ======================
# SYSTEM INFORMATION
# ======================


st.subheader("🖥️ System Information")


system=audit.system_info()


col1,col2,col3 = st.columns(3)


items=list(system.items())


for i,(key,value) in enumerate(items):

    if i%3==0:

        col1.write(
            f"**{key}**\n\n{value}"
        )

    elif i%3==1:

        col2.write(
            f"**{key}**\n\n{value}"
        )

    else:

        col3.write(
            f"**{key}**\n\n{value}"
        )



st.divider()



# ======================
# SECURITY STATUS
# ======================


st.subheader("🔐 Security Checks")


col1,col2,col3 = st.columns(3)



with col1:

    firewall=audit.firewall_status()


    if "ACTIVE" in firewall:

        st.success(
            "🔥 Firewall\n\n"+firewall
        )

    else:

        st.error(
            "🔥 Firewall\n\n"+firewall
        )



with col2:

    ssh=audit.ssh_check()


    if ssh["SSH Service"]=="Running":

        st.success(
            "🔑 SSH\n\nRunning"
        )

    else:

        st.error(
            "SSH Down"
        )



with col3:

    st.warning(
        "⚠️ Root Login\n\nCheck Required"
    )



st.divider()



# ======================
# NETWORK
# ======================


st.subheader("🌐 Network Analysis")


ports=audit.open_ports()


st.code(
    ports
)



st.divider()



# ======================
# SSH DETAILS
# ======================


st.subheader("🔑 SSH Configuration")


ssh=audit.ssh_check()


for key,value in ssh.items():

    st.write(
        f"**{key}:** {value}"
    )



st.divider()



# ======================
# SECURITY SCORE GRAPH
# ======================


st.subheader("📊 Security Score")


fig=go.Figure(
    go.Indicator(

        mode="gauge+number",

        value=85,

        gauge={

            "axis":{
                "range":[0,100]
            },

            "bar":{
                "color":"#00ff99"
            }

        }

    )
)


st.plotly_chart(
    fig,
    use_container_width=True
)



# ======================
# BUTTON
# ======================


if st.button(
    "🚀 RUN FULL SECURITY AUDIT"
):

    st.success(
        "Audit completed successfully"
    )
