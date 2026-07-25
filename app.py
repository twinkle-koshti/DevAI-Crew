import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from agents.executor import run_devai_workflow

st.set_page_config(page_title="DevAI-Crew Engine", layout="wide", page_icon="💻")

# ──────────────────────────────────────────────────────────────────────────
# SESSION STATE — chat history
# ──────────────────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []  # each item: {"query": str, "script": str, "output": str}

# ──────────────────────────────────────────────────────────────────────────
# GLOBAL CSS — professional theme, fonts, chat bubbles, scrollable code panel
# (No position:fixed hacks — st.chat_input is natively docked by Streamlit)
# ──────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=JetBrains+Mono:wght@400;500&family=Inter:wght@400;500;600&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, sans-serif;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

        .stApp {
            background: radial-gradient(circle at top left, #141a24 0%, #0b0e14 65%);
        }

        /* Header */
        .devai-header {
            display: flex;
            align-items: center;
            gap: 14px;
            padding: 6px 0 18px 0;
            border-bottom: 1px solid #262c38;
            margin-bottom: 18px;
        }
        .devai-logo { font-size: 34px; filter: drop-shadow(0 0 6px rgba(37,99,235,0.5)); }
        .devai-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 24px;
            font-weight: 700;
            color: #f1f5f9;
            margin: 0;
        }
        .devai-subtitle { font-size: 13px; color: #64748b; margin-top: 2px; }

        /* Chat bubbles */
        div[data-testid="stChatMessage"] {
            background: #131722;
            border: 1px solid #232a38;
            border-radius: 14px;
            padding: 6px 4px;
            margin-bottom: 10px;
        }

        .devai-panel-header {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.6px;
            color: #94a3b8;
            margin: 4px 0 8px 0;
        }

        /* Scrollable code block */
        .devai-code-scroll {
            max-height: 420px;
            overflow-y: auto;
            border: 1px solid #262c38;
            border-radius: 12px;
        }
        .devai-code-scroll::-webkit-scrollbar { width: 8px; }
        .devai-code-scroll::-webkit-scrollbar-thumb { background: #334155; border-radius: 8px; }
        .devai-code-scroll pre, .devai-code-scroll code {
            font-family: 'JetBrains Mono', monospace !important;
            border-radius: 12px !important;
        }

        /* Output box */
        .devai-output-box {
            max-height: 420px;
            overflow-y: auto;
            border: 1px solid #262c38;
            border-radius: 12px;
            background: #0b0e14;
            padding: 14px 16px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 12.5px;
            color: #94e2d5;
            white-space: pre-wrap;
        }
        .devai-output-box::-webkit-scrollbar { width: 8px; }
        .devai-output-box::-webkit-scrollbar-thumb { background: #334155; border-radius: 8px; }

        /* Chat input box */
        [data-testid="stChatInput"] textarea {
            font-family: 'Inter', sans-serif !important;
            border-radius: 12px !important;
        }
        [data-testid="stChatInput"] {
            border-radius: 14px;
        }

        .stButton button, .stDownloadButton button {
            font-family: 'Space Grotesk', sans-serif;
            border-radius: 10px !important;
            font-weight: 700 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────────────────────────────────
# HEADER
# ──────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="devai-header">
        <div class="devai-logo">💻</div>
        <div>
            <p class="devai-title">DevAI-Crew: Autonomous Multi-Agent Software Engineer</p>
            <div class="devai-subtitle">Powered by CrewAI, Groq LPU Core &amp; Self-Healing Logic</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────────────────────────────────
# RENDER CHAT HISTORY
# ──────────────────────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(msg["query"])

    with st.chat_message("assistant", avatar="💻"):
        st.success("🏁 Workflow Completed Successfully! File saved inside the 'generated/' directory.")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="devai-panel-header">📝 Generated Python Code</div>', unsafe_allow_html=True)
            st.markdown('<div class="devai-code-scroll">', unsafe_allow_html=True)
            st.code(msg["script"], language="python")
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="devai-panel-header">🖥️ Runtime Terminal Output</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="devai-output-box">{msg["output"]}</div>', unsafe_allow_html=True)

        st.download_button(
            "⬇️ Download script",
            data=msg["script"],
            file_name="generated_script.py",
            mime="text/x-python",
            key=f"dl_{id(msg)}",
        )

# ──────────────────────────────────────────────────────────────────────────
# CHAT INPUT — natively docked at the bottom by Streamlit
# ──────────────────────────────────────────────────────────────────────────
query = st.chat_input("Enter your script requirement (e.g., 'Bubble sort using dynamic approach')")

if query:
    if query.strip():
        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(query)

        with st.chat_message("assistant", avatar="💻"):
            with st.spinner("Agents are actively collaborating, installing dependencies, and testing execution logs..."):
                # run_devai_workflow now returns two distinct strings
                final_python_script, execution_output = run_devai_workflow(query)

            st.success("🏁 Workflow Completed Successfully! File saved inside the 'generated/' directory.")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown('<div class="devai-panel-header">📝 Generated Python Code</div>', unsafe_allow_html=True)
                st.markdown('<div class="devai-code-scroll">', unsafe_allow_html=True)
                st.code(final_python_script, language="python")
                st.markdown("</div>", unsafe_allow_html=True)

            with col2:
                st.markdown('<div class="devai-panel-header">🖥️ Runtime Terminal Output</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="devai-output-box">{execution_output}</div>', unsafe_allow_html=True)

            st.download_button(
                "⬇️ Download script",
                data=final_python_script,
                file_name="generated_script.py",
                mime="text/x-python",
                key=f"dl_new_{len(st.session_state.messages)}",
            )

        st.session_state.messages.append(
            {"query": query, "script": final_python_script, "output": execution_output}
        )
    else:
        st.warning("Please enter a valid prompt requirement first.")