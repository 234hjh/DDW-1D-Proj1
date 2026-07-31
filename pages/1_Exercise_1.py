import streamlit as st
from datetime import datetime
from library import gen_random_int, create_string, my_sort

st.set_page_config(
    page_title="Exercise 1"
)

st.header("Exercise 1")




def generate():
    # TODO: Task 1
# 1. Generate 10 random integers with current time as seed
    seed = int(datetime.now().timestamp())
    array = gen_random_int(10, seed)
    
    # 2. Create a single string from the list
    array_str = create_string(array)
    
    # 3. Store the string into session state
    st.session_state['numbers'] = array_str


def sort_generated_numbers():
    # TODO: Task 2
    #
    # 1. Get string from session state
    num_str = st.session_state.get('numbers', "")
    if num_str:
        # 2. Convert string back to list of integers
        # Remove the trailing period and split by comma
        array = [int(x) for x in num_str.replace('.', '').split(', ')]
        # 3. Sort using your library function
        my_sort(array)
        # 4. Convert back to string and 5. Store in session state
        st.session_state['sorted_numbers'] = create_string(array)


def clear():
    st.session_state['numbers'] = ""
    st.session_state['sorted_numbers'] = ""


if 'numbers' not in st.session_state:
    st.session_state.numbers = ""

if 'sorted_numbers' not in st.session_state:
    st.session_state.sorted_numbers = ""

st.button("Generate", on_click=generate)

st.write("Generated Numbers:", st.session_state['numbers'])

# TODO: Task 3
#
st.button("Sort", on_click=sort_generated_numbers)

if 'sorted_numbers' in st.session_state and st.session_state['sorted_numbers']:
    st.write(f"Sorted Numbers: {st.session_state['sorted_numbers']}")

# Write a code to display the sorted numbers in this format:
# Sorted Numbers: list of numbers
# use session_state called sorted_numbers to pass the data
# st.write(your code here)

### your code ###

# this code is provided to clear the page
st.button("Clear", on_click=clear)




