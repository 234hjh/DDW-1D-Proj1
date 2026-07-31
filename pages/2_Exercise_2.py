import streamlit as st
from library import create_string, my_sort

st.set_page_config(
    page_title="Exercise 2"
)

st.header("Exercise 2")


def sort_numbers():
    # TODO: Task 1
    # 1. Read input
    numbers_str = st.session_state.numbers
    # 2. Convert to list of ints
    array_int = [int(x.strip()) for x in numbers_str.split(',')]
    # 3. Sort
    my_sort(array_int)
    # 4. Convert back to string using your library function
    result_str = create_string(array_int)
    # 5. Store the result (Fix line 27 here!)
    st.session_state['sorted_numbers'] = result_str


def clear():
    st.session_state['numbers'] = ""
    st.session_state['sorted_numbers'] = ""

if 'numbers' not in st.session_state:
    st.session_state.numbers = ""

if 'sorted_numbers' not in st.session_state:
    st.session_state.sorted_numbers = ""

st.text_input("Enter integers separated by comma:", key="numbers")

# Sort Button
st.button("Sort", on_click=sort_numbers)

# Display result
if 'sorted_numbers' in st.session_state:
    st.write(f"Sorted Numbers: {st.session_state.sorted_numbers}")

# Clear Button
def clear():
    st.session_state.numbers = ""
    st.session_state.sorted_numbers = ""

st.button("Clear", on_click=clear)