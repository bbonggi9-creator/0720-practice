import streamlit as st
import pandas as pd
import numpy as np
import datetime

st.set_page_config(
    page_title='Streamlit UI Examples',
    page_icon=':sparkles:',
    layout='wide',
)

st.title('Streamlit UI Examples')
st.caption('A single-page showcase of common Streamlit elements and layouts.')

# -----------------------------------------------------------------------------
# Sidebar controls
st.sidebar.title('Quick controls')
selected_section = st.sidebar.radio(
    'Choose a section',
    ['Overview', 'User inputs', 'Charts & data', 'Media & layout']
)

agree = st.sidebar.checkbox('Show advanced help')
if agree:
    st.sidebar.info('This sidebar flags are only used to demonstrate interactive widgets.')

# -----------------------------------------------------------------------------
# Overview
if selected_section == 'Overview':
    st.header('Welcome to the demo page')
    st.write(
        'This page demonstrates several Streamlit elements in one place. You can interact with widgets, '
        'explore charts, check out tables, and see how layout blocks work.'
    )

    st.subheader('Why Streamlit?')
    st.markdown(
        '- Build interactive apps with pure Python\n'
        '- Use widgets to capture user input\n'
        '- Display charts, tables, media, and more\n'
    )

    st.info('Try the sections in the sidebar to see different element categories.')

    with st.expander('Example code pattern'):
        st.code(
            'import streamlit as st\n'
            'st.title("My Streamlit App")\n'
            'st.write("Hello world")\n'
            'st.button("Click me")',
            language='python',
        )

    st.metric('App elements included', 'Widgets, Charts, Media, Layout')
    st.metric('Interactive examples', 'Yes')
    st.metric('Page type', 'Single-page showcase')

# -----------------------------------------------------------------------------
# User inputs
elif selected_section == 'User inputs':
    st.header('Form controls and user inputs')

    st.subheader('Text and selection widgets')
    name = st.text_input('Your name', value='Streamlit user')
    mood = st.selectbox('Pick your mood', ['Happy', 'Curious', 'Busy', 'Inspired'])
    favorite_color = st.color_picker('Choose a favorite color', '#0d6efd')
    st.write(f'Hello **{name}**! You are feeling **{mood}** today.')

    st.write('### Example layout with columns')
    left, right = st.columns([2, 1])
    with left:
        age = st.slider('How old are you?', 10, 80, 30)
        newsletter = st.radio('Subscribe to newsletter?', ['Yes', 'No'])
    with right:
        st.write('Selected options:')
        st.write(f'- Age: {age}')
        st.write(f'- Newsletter: {newsletter}')
        st.write(f'- Color: `{favorite_color}`')

    st.subheader('File upload and date input')
    uploaded_file = st.file_uploader('Upload a file', type=['csv', 'txt', 'png'])
    event_date = st.date_input('Pick a date', datetime.date.today())

    if uploaded_file is not None:
        st.success('File uploaded successfully.')
        st.write('Filename:', uploaded_file.name)
    st.info('Pick a date to see the selected value update below.')
    st.write('Selected date:', event_date)

    st.write('### Submit form example')
    with st.form('feedback_form'):
        feedback = st.text_area('Share your feedback', 'This page is useful!')
        priority = st.slider('Priority', 1, 5, 3)
        submitted = st.form_submit_button('Submit feedback')
        if submitted:
            st.success('Thank you for your feedback!')
            st.write('Feedback:', feedback)
            st.write('Priority:', priority)

# -----------------------------------------------------------------------------
# Charts & data
elif selected_section == 'Charts & data':
    st.header('Charts and data visualization')

    st.subheader('Sample time series and data table')
    date_index = pd.date_range(start='2024-01-01', periods=12, freq='M')
    chart_data = pd.DataFrame({
        'Sales': np.random.randint(40, 120, size=12),
        'Profit': np.random.randint(10, 40, size=12),
    }, index=date_index)

    st.line_chart(chart_data)

    st.subheader('Bar chart with categories')
    category_data = pd.DataFrame({
        'Category': ['A', 'B', 'C', 'D'],
        'Value': [40, 70, 30, 90],
    })
    st.bar_chart(category_data.set_index('Category'))

    st.subheader('DataFrame display')
    sample_df = pd.DataFrame(
        {
            'Product': ['Notebook', 'Pen', 'Backpack', 'Headphones'],
            'Price': [12.5, 1.99, 45.0, 89.99],
            'Stock': [120, 350, 55, 25],
        }
    )
    st.dataframe(sample_df)

    st.subheader('Metrics')
    col1, col2, col3 = st.columns(3)
    col1.metric('Visitors', '8.4K', '+18%')
    col2.metric('Conversion rate', '5.2%', '0.4%')
    col3.metric('Revenue', '$36K', '+6%')

# -----------------------------------------------------------------------------
# Media & layout
else:
    st.header('Media, layout, and rich formatting')

    st.subheader('Image and media')
    st.image(
        'https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&w=1200&q=80',
        caption='Streamlit demo image',
        use_column_width=True,
    )

    st.subheader('Tabs and containers')
    tab1, tab2, tab3 = st.tabs(['Summary', 'Details', 'Notes'])
    with tab1:
        st.write('This tab gives an overview of the page components.')
    with tab2:
        st.write('Detail text can be placed here along with markup and widgets.')
        st.checkbox('Enable feature X')
    with tab3:
        st.write('Use tabs to organize content into multiple views.')

    st.subheader('Columns and card-style content')
    card1, card2 = st.columns(2)
    with card1:
        st.info('This is an info card.')
        st.write('Cards are useful to separate sections visually.')
    with card2:
        st.success('This is a success card.')
        st.write('You can show different messages in each column.')

    if agree:
        with st.expander('Advanced notes'):
            st.warning('This message only appears when advanced help is enabled.')
            st.markdown('Use expanders to hide optional details until the user wants them.')
