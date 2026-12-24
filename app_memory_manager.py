import streamlit as st

from langchain_core.documents import Document


# Maximum conversation exchanges retained
MAX_MEMORY_SIZE = 30


# ======================================
# INITIALIZE SESSION MEMORY
# ======================================

def initialize_memory():

    if "private_memory" not in st.session_state:

        st.session_state.private_memory = []


# ======================================
# SAVE MEMORY
# ======================================

def save_memory(user_message, ai_response):

    initialize_memory()

    st.session_state.private_memory.append({

        "user": user_message,

        "ai": ai_response

    })

    # Limit memory size

    st.session_state.private_memory = (
        st.session_state.private_memory[-MAX_MEMORY_SIZE:]
    )


# ======================================
# LOAD SESSION MEMORIES
# ======================================

def load_memories():

    initialize_memory()

    return st.session_state.private_memory.copy()


# ======================================
# RETRIEVE RECENT MEMORY
# ======================================

def retrieve_memory(query):

    initialize_memory()

    recent_memories = (
        st.session_state.private_memory[-5:]
    )

    results = []

    for memory in recent_memories:

        memory_text = f"""
USER:
{memory["user"]}

AI:
{memory["ai"]}
"""

        results.append(
            Document(page_content=memory_text)
        )

    return results


# ======================================
# CLEAR SESSION MEMORY
# ======================================

def clear_memory():

    st.session_state.private_memory = []