import streamlit as st
import pandas as pd

df = pd.DataFrame(
    {
        'name': ['Joel', 'Tim', 'John'],
        'age': [25, 30, 22],
        'city': ['New York', 'Los Angeles', 'Chicago']

    }

)


st.title ('Welcome to streamlit👋')
st.write('Hello World')