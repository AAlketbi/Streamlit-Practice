import streamlit as st

st.title("Escalation Matrix and Contact Details")

# Define the escalation data
escalation_data = {
    'Level 1 Support': {
        'Role': 'Support Engineer',
        'Name': 'Alice Smith',
        'Email': 'alice.s@example.com',
        'Phone': '555-0101'
    },
    'Level 2 Support': {
        'Role': 'Senior Engineer',
        'Name': 'Bob Johnson',
        'Email': 'bob.j@example.com',
        'Phone': '555-0202'
    },
    'Level 3 Support': {
        'Role': 'Team Lead',
        'Name': 'Charlie Brown',
        'Email': 'charlie.b@example.com',
        'Phone': '555-0303'
    },
    'Management': {
        'Role': 'Manager',
        'Name': 'David Lee',
        'Email': 'david.l@example.com',
        'Phone': '555-0404'
    }
}

# Initialize session state for tracking the selected escalation level
if 'selected_level' not in st.session_state:
    st.session_state['selected_level'] = None


# Function to update the session state with selected level
def select_level(level):
    st.session_state['selected_level'] = level


# Display the button table
st.markdown("### Escalation Matrix")

# Create a grid of buttons using columns
cols = st.columns(4)
for idx, (level, details) in enumerate(escalation_data.items()):
    with cols[idx]:
        st.button(
            level,
            key=f"button_{level}",
            on_click=select_level,
            args=[level],
            use_container_width=True
        )

# Display the contact details when a button is clicked
st.markdown("---")
if st.session_state['selected_level']:
    level = st.session_state['selected_level']
    details = escalation_data[level]

    st.markdown("### Contact Information")
    st.markdown(f"**Escalation Level:** {level}")
    st.markdown(f"**Role:** {details['Role']}")
    st.markdown(f"**Name:** {details['Name']}")
    st.markdown(f"**Email:** {details['Email']}")
    st.markdown(f"**Phone:** {details['Phone']}")
else:
    st.info("Click a button above to see contact information.")
