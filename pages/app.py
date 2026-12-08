import pandas as pd
import numpy as np
import streamlit as st
st.title("Hello Streamlit!")
st.header("Welcome to Your First Streamlit App")
st.subheader("This is a simple example to get you started.")
st.text("Streamlit is an open-source app framework for Machine Learning and Data Science teams. and this is a simple description area")
st.text_area("You can write your own text here. This is a text area where you can input multiple lines of text.")

#display messages

st.success("This is a success message!")
st.error("This is an error message.")
st.info("This is an info message.")
# display code
st.code("""" x = 10 y= 20 print(x + y) """, language='python')

#DISPLAY 
st.markdown("This is a markdown text. You can use **bold**, *italic*, and other formatting options.")
st.markdown("~~iyed~~")
st.image("https://www.party-expert.com/cdn/shop/files/shenzhen-huiboxin-electronics-co-ltd-impulse-buying-italian-brainrot-strawberry-elephant-plush-10-inches-1-count-840482509796-1212989764.jpg?v=1786485905&width=1100", caption="This is an image of a cute plush toy.",width=100)
col1, col2 = st.columns(2)
with col1:st.metric(
label="Total Sales",
value="25,000 DT",
delta="15%"
)
with col2:st.metric(
label="Total customers",
value="5000",
delta="25%"
)
st.markdown("Display dataframe")
df=pd.DataFrame(np.random.randn(10, 5), columns=['A', 'B', 'C', 'D', 'E'])
st.dataframe(df.head(6))
st.line_chart(df)
st.metric("Average Value of A", round(df['A'].mean(), 2))
# ---------------------------------------------------
if st.checkbox("Show/Hide"):
    st.text("showing the widget")
status = st.radio("Select your status:", ("Active", "Inactive"))
if status=="Active":
    st.success("You are active!")
else:
    st.error("You are inactive!")   
color=  st.radio("Select your color:", ("white", "black"))
if color=="white":
    st.success("congrats you are white!")
else:
    st.error("well, well. you are black!")
hobby=st.selectbox("Hobbies", ["Reading", "Writing","Gaming", "Swimming", "Running"])
if hobby=="Gaming":
    st.write("You selected Gaming as your hobby!")
else:   
    st.write(f"You selected {hobby} as your hobby!")
hobbies = st.multiselect("Select Your Hobbies:", ['Gaming', 'Reading', 'Sports'])
st.write("You selected", len(hobbies), 'hobbies')
if st.button("Click Me!"):
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQcFVWkvVEXkN6itPllFbWXi_ttbAtw3WNQeXT8dR07Rw&s=1024", caption="You got chil guyed!")
#----------------------------------------------------------------------------------------------------------------
data = {

  "Name": ["Iyed", "iYed", "iyEd", "iyeD"],

  "Age": [22, 24, 21, 23],

  "Grade": [20, 12, 17, 14]
}
df = pd.DataFrame(data)
st.write("----")
#add subheader
st.subheader("Student Data")
st.write(df)
st.dataframe(
    df.style.highlight_max(
        subset=["Grade"], color="blue"
    )
)
st.divider()
name = st.text_input("Enter your name:")
if(st.button('Submit')):
   result = name.title()
   st.success(f"Hello, {result}!")
st.divider()
height = st.number_input("Enter your height (cm): ", min_value=0.0, format="%.2f")
weight = st.number_input("Enter your weight (kg): ", min_value=0.0, format="%.2f")

if st.button("Calculate BMI"):
    if height > 0 and weight > 0:
        bmi = weight / ((height / 100) ** 2)
        st.success(f"Your BMI is: {bmi:.2f}")
    else:
        st.error("Please enter valid height and weight values.")
    if bmi < 18.5:
        st.warning("You are underweight.")
    elif 18.5 <= bmi < 24.9:
        st.success("You have a normal weight.")
    elif 25 <= bmi < 29.9:
        st.warning("You are overweight.")
    else:
        st.error("You are obese.") 
st.markdown("## Display DataFrame")
df= pd.DataFrame(np.random.randn(50 ,3), columns=['A', 'B', 'C'])
a = st.sidebar.number_input("Choose nb lines", min_value=1, max_value=len(df))
st.dataframe(df.head(a))

st.line_chart(df)
st.metric("Average Value of A", round(df['A'].mean(), 2))

st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
# Video
st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1")
st.divider()
st.subheader("Map Example")
# Tunisia approximate coordinates (centered near Tunis)
tunisia_lat = 36.8 # latitude
tunisia_lon = 10.18 # longitude
# Create random data around Tunisia
map_data = pd.DataFrame(
np.random.randn(1000, 2) / [50, 50] + [tunisia_lat, tunisia_lon],
columns=['lat', 'lon']
)
# Display the map
st.map(map_data, zoom=6)
data = pd.DataFrame({
    'lat': [36.8, 35.82539, 36.50114],
    'lon': [10.18, 10.63699, 8.78024],
})
st.map(data, zoom=6)



