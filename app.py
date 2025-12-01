import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")

st.title("🧮 Scientific Calculator")

# User number input
num = st.number_input("Enter a number", value=0.0)

# Operation selection
operation = st.selectbox(
    "Select operation",
    [
        "Square",
        "Square Root",
        "Cube",
        "Log (base 10)",
        "Natural Log (ln)",
        "Sin",
        "Cos",
        "Tan",
        "Factorial",
        "Convert to Radians",
        "Convert to Degrees",
    ]
)

if st.button("Calculate"):

    result = None

    try:
        if operation == "Square":
            result = num ** 2

        elif operation == "Square Root":
            result = math.sqrt(num)

        elif operation == "Cube":
            result = num ** 3

        elif operation == "Log (base 10)":
            result = math.log10(num)

        elif operation == "Natural Log (ln)":
            result = math.log(num)

        elif operation == "Sin":
            result = math.sin(math.radians(num))

        elif operation == "Cos":
            result = math.cos(math.radians(num))

        elif operation == "Tan":
            result = math.tan(math.radians(num))

        elif operation == "Factorial":
            result = math.factorial(int(num))

        elif operation == "Convert to Radians":
            result = math.radians(num)

        elif operation == "Convert to Degrees":
            result = math.degrees(num)

        st.success(f"Result: {result}")

    except Exception as e:
        st.error(f"Error: {e}")
