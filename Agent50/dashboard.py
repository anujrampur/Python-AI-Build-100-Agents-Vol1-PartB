import streamlit as st
from assistant_core import handle_request, get_stats

st.set_page_config(page_title="Agent 50 Personal Super Assistant",page_icon="🤖",layout="centered")
st.title("🤖 Personal Super Assistant")
st.caption("Capstone: planning, notes, safe calculation, guardrails, logs")
request=st.text_area("What do you want your assistant to do?",placeholder="Try: Create a checklist for my book publishing")
if st.button("Ask Assistant",type="primary",use_container_width=True):
    if not request.strip():
        st.warning("Please enter a request.")
    else:
        result=handle_request(request)
        if result["status"]=="completed":
            st.success(result["reply"])
        elif result["status"]=="approval_required":
            st.warning(result["reply"])
        else:
            st.error(result["reply"])
        st.json({"intent":result["intent"],"status":result["status"]})
st.divider()
st.subheader("Monitoring")
st.metric("Total runs",get_stats()["runs"])
st.json(get_stats())
