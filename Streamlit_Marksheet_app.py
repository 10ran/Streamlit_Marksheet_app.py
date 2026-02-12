import streamlit as st
st.title("Student Marksheet App")
st.write("Enter marks for 5 subjects:")
marks = []

for i in range(5):
    m = st.number_input(
        f"Enter marks for Subject {i+1}:",
        min_value=0,
        max_value=100,
        step=1,
        key=f"sub_{i}"
    )
    marks.append(m)

if st.button("Generate Marksheet"):
    total = sum(marks)
    percentage = total / 5

    # Determine grade
    if percentage < 50:
        grade = "F"
    elif percentage < 60:
        grade = "D"
    elif percentage < 70:
        grade = "C"
    elif percentage < 80:
        grade = "B"
    elif percentage < 90:
        grade = "A"
    else:
        grade = "A+"

    st.subheader("----- Marksheet -----")
    st.write("Marks:", marks)
    st.write("Total:", total)
    st.write("Percentage:", f"{percentage:.2f}%")
    st.write("Grade:", grade)

    # Pass/Fail status
    if grade == "F":
        st.error("Result: FAIL ")
    else:
        st.success("Result: PASS ")