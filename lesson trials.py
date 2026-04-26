import streamlit as st

# Initialize session state for students
if "students" not in st.session_state:
    st.session_state.students = {
        "Alice": [85, 90, 78],
        "Bob": [70, 65, 80]
    }

def add_student(name, scores):
    st.session_state.students[name] = scores

def add_score(name, score):
    if name in st.session_state.students:
        st.session_state.students[name].append(score)
    else:
        st.error(f"Student {name} not found.")

def average_score(name):
    if name in st.session_state.students:
        average = sum(st.session_state.students[name]) / len(st.session_state.students[name])
        if average >= 60:
            st.success(f"Student {name} has Passed with an average score of {average:.2f}.")
        else:
            st.warning(f"Student {name} has an average score of {average:.2f}.")
        return average
    else:
        st.error(f"Student {name} not found.")
        return None

# Streamlit app
st.title("Student Management System")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Menu",
    ["Display Students", "Add Student", "Add Score", "Calculate Average"]
)

if menu == "Display Students":
    st.header("All Students")
    if st.session_state.students:
        for name, scores in st.session_state.students.items():
            st.write(f"**{name}**: {scores}")
    else:
        st.info("No students found.")

elif menu == "Add Student":
    st.header("Add New Student")
    name = st.text_input("Enter student name:")
    scores_input = st.text_input("Enter scores separated by space:")
    if st.button("Add Student"):
        if name and scores_input:
            try:
                scores = list(map(int, scores_input.split()))
                add_student(name, scores)
                st.success(f"Student {name} added successfully!")
            except ValueError:
                st.error("Please enter valid integer scores.")
        else:
            st.error("Please fill in all fields.")

elif menu == "Add Score":
    st.header("Add Score to Student")
    name = st.text_input("Enter student name:")
    score = st.number_input("Enter score to add:", min_value=0, step=1)
    if st.button("Add Score"):
        if name:
            add_score(name, score)
            if name in st.session_state.students:
                st.success(f"Score {score} added to {name}!")
        else:
            st.error("Please enter a student name.")

elif menu == "Calculate Average":
    st.header("Calculate Average Score")
    name = st.text_input("Enter student name:")
    if st.button("Calculate"):
        if name:
            avg = average_score(name)
        else:
            st.error("Please enter a student name.")    
