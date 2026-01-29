# Escalation Matrix Application

A simple Streamlit web application that displays an escalation matrix with contact details for different support levels.

## Overview

This application provides an interactive interface to view contact information for different levels of support staff. Users can click on buttons representing different escalation levels to view the corresponding contact details.

## Features

- **Interactive Button Grid**: Four buttons representing different escalation levels (Level 1, Level 2, Level 3, and Management)
- **Dynamic Contact Display**: Clicking a button displays the contact information for that level
- **Session State Management**: Remembers which button was clicked during the session
- **Clean UI**: Organized layout with clear separation between the button grid and contact details

## How It Works

1. **Data Structure**: The application uses a dictionary to store contact information for four support levels
2. **Button Grid**: Creates a 4-column layout with one button per column
3. **Interactivity**: When a button is clicked, it triggers the `select_level()` function
4. **State Management**: Uses Streamlit's session state to remember which level was selected
5. **Display**: Shows the contact details below the buttons when a level is selected

## Installation

1. Install Python (3.7 or higher)
2. Install Streamlit:
   ```bash
   pip install streamlit
   ```

## Usage

Run the application using:
```bash
streamlit run escalation_matrix.py
```

The application will open in your default web browser.

## Contact Information Included

- **Level 1 Support**: Support Engineer - Alice Smith
- **Level 2 Support**: Senior Engineer - Bob Johnson
- **Level 3 Support**: Team Lead - Charlie Brown
- **Management**: Manager - David Lee

Each contact includes:
- Role
- Name
- Email address
- Phone number

## Code Structure

- **Lines 1-3**: Import Streamlit and set page title
- **Lines 6-31**: Define escalation data dictionary
- **Lines 34-35**: Initialize session state
- **Lines 39-40**: Define level selection function
- **Lines 44-56**: Create button grid interface
- **Lines 59-71**: Display contact details based on selection

## Customization

To add or modify escalation levels:
1. Edit the `escalation_data` dictionary
2. Add or modify entries with the required fields (Role, Name, Email, Phone)
3. Adjust the `st.columns()` parameter if you add more/fewer levels

## Technologies Used

- **Python**: Programming language
- **Streamlit**: Web application framework for creating interactive dashboards
