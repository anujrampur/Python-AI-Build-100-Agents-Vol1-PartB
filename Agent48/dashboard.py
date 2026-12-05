import os
import streamlit as st
import requests
from agent import process_task

st.set_page_config(page_title="Agent 48 Dashboard", page_icon="🤖", layout="centered")
st.title("🤖 Agent 48 — AI Agent Dashboard")
st.caption("A beginner-friendly UI for a deterministic demo agent.")

api_url = os.getenv("AGENT_API_URL", "").strip()
use_api = bool(api_url)

st.subheader("Configure your task")
task = st.selectbox("Select task", ["summarize", "plan", "explain"])
message = st.text_area("Your message", placeholder="What would you like the agent to do?", height=130)

if st.button("Run Agent", type="primary", use_container_width=True):
    if not message.strip():
        st.warning("Please enter a message before running the agent.")
    else:
        with st.spinner("Agent is working..."):
            try:
                if use_api:
                    response = requests.post(api_url, json={"message": message, "task": task}, timeout=10)
                    response.raise_for_status()
                    payload = response.json()
                    if not isinstance(payload, dict) or not isinstance(payload.get("reply"), str):
                        raise ValueError("The API returned an unexpected response format (missing string 'reply').")
                    result = payload["reply"]
                else:
                    result = process_task(message, task)
                st.success("Task completed")
                st.markdown("### Agent response")
                st.write(result)
            except requests.RequestException as exc:
                st.error(f"API connection error: {exc}")
            except ValueError as exc:
                st.error(str(exc))

st.divider()
st.markdown("**Mode:** " + ("FastAPI API" if use_api else "Local agent"))
st.caption("This demo uses deterministic templates, not a live LLM.")
