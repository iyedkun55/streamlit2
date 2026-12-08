import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import pickle


st.set_page_config(page_title="my_app", page_icon="✨", 
                 #  layout="wide"
                 )
st.title("welcome to my app !")

# File uploader
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"]) 

if uploaded_file is not None:
   st.session_state["df"]  = pd.read_csv(uploaded_file)
   st.success("Dataframe loaded successfully!")


   # Utiliser le DataFrame sauvegardé fe sesion_state
if "df" in st.session_state:
   df = st.session_state["df"]
   #---checkbox to show data 
   if st.checkbox("Show Data"):
      st.dataframe(df)  # Display the dataframe

 # --- Basic information ----
   st.write("Shape of the dataframe:", df.shape)
   st.write("Columns in the dataframe:", df.columns.tolist())


# Sidebar Filters
   st.sidebar.header("Filters")


    #choose nb of rows to display
   num_rows = st.sidebar.slider("Select number of rows to display", min_value=1, max_value=len(df), value=min(5, len(df)))
# Select columns

   num_columns =st.sidebar.multiselect("Select columns ",
                                options=df.columns.tolist(),
                                default=df.columns.tolist())
   st.write(df[:num_rows][num_columns])  # Display the selected number of rows and columns


   with st.expander("Summary Statistics"):
        st.write(df.describe())
   with st.expander("More Info"):
        st.write("Data Types:",df.dtypes)
        st.write("Missing Values:",df.isnull().sum().sum())
        #prcetage pf missing values
        st.write("Percentage of Missing Values:", round(df.isnull().sum().sum()/df.shape[0]*100,2),"%")
        #duplicate rows
        st.write("Duplicate Rows:", df.duplicated().sum())
        #unique values
        st.write("Unique Values per Column:", df.nunique())
   with st.expander("Data"):
        st.write(df.head())




   st.subheader("Visualization")
   tab1,tab2,tab3,tab4=st.tabs(["Scatter Plot","Histogram","Box Plot","others"])
   with tab1:
        #creates a dropdown list.
        col1, col2 = st.columns(2)
        numric_data = df.select_dtypes(include ="number").columns
        with col1:
            x_col = st.selectbox("Select X-axis", numric_data)
        #ensures the dropdown lists all columns in the dataset.
        with col2:
            y_col = st.selectbox("Select Y-axis", numric_data)

        #Creating a Scatter Plot
        fig_scatter = px.scatter(df, x=x_col, y=y_col, title="Scatter Plot")
        # Displaying the Plot
        st.plotly_chart(fig_scatter)
        with st.expander("show correlation"):
            corr =df[[x_col,y_col]].corr().iloc[0, 1]
            st.metric(label=f'correlation between {x_col} & {y_col}',value=round(corr,2))

            st.caption("1- perfect positive , 0 = no link  ,-1=perfect negative ")


            #create a heatmap ------------------
            corr_matrix = df.select_dtypes(include="number").corr()
            fig = px.imshow(corr_matrix, text_auto='.2f',color_continuous_scale="RdBu_r",
    title="Correlation Heatmap")
            st.plotly_chart(fig)




        #--
    #---------creating a Histogram------------
   with tab2:   
        hist_col = st.selectbox("Select column for histogram", df.columns)
        bins = st.slider("Number of bins", min_value=5, max_value=100, value=20)
        # color
        color =st.color_picker("choose a color","#BF175D")
        # Create histogram

        fig_hist = px.histogram(df,x=hist_col,nbins=bins, title=f"Histogram of {hist_col}"
                                ,color_discrete_sequence=[color])
        fig_hist.update_traces(opacity=0.75, marker_line_width=1, marker_line_color="black")
        st.plotly_chart(fig_hist)



   with tab3:
        col=st.selectbox("Select column for box plot", df.select_dtypes(include="number").columns)
        fig_box= px.box(df,y=col, title=f"Box Plot of {col}" )
        st.plotly_chart(fig_box)
   with tab4:
        cat_col = st.selectbox("Choose a column", df.columns)

        counts = df[cat_col].value_counts().reset_index()
        counts.columns = [cat_col, "Count"]
  #add radio button to choose between bar chart and pie chart
        chart_type = st.radio("Choose chart type", ("Bar Chart", "Pie Chart"))
        if chart_type == "Bar Chart":
           st.plotly_chart(px.bar(counts, x=cat_col, y="Count"))
        elif chart_type == "Pie Chart":
           fig_pie = px.pie(counts, names=cat_col, values="Count", title=f"Pie Chart of {cat_col}")
           st.plotly_chart(fig_pie)
        else:
           st.write("Please select a chart type.")

   #cretae histogram
   

     

 
st.title("👩🏻‍⚕️diabetes prediction App")



model =pickle.load(open("random_forest_model.pkl","rb"))
st.subheader("Enter Patient Data")


col1,col2 =st.columns(2)

with col1:
   preg = st.number_input("Pregnancies", min_value=0, max_value=25, value=1, help="Number of times pregnant")
   glucose = st.number_input("Glucose Level", min_value=0, max_value=300, value=120, help="Blood sugar level")
   bp = st.number_input("Blood Pressure", min_value=0, max_value=200, value=70, help="Diastolic blood pressure")
   skin = st.number_input("Skin Thickness", min_value=0, max_value=100, value=20, help="Triceps skin fold thickness")
   insulin = st.number_input("Insulin", min_value=0, max_value=900, value=80, help="2-hour serum insulin level")
with col2:
   bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=25.0, help="Body Mass Index")
   dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5, help="Family history likelihood")
   age = st.number_input("Age", min_value=1, max_value=120, value=30)

# Prepare data in model format 
st.subheader("Patient information⚕️")
input_data = pd.DataFrame({
'Pregnancies': [preg],
'Glucose': [glucose],
'BloodPressure': [bp],
'SkinThickness': [skin],
#'Insulin': [insulin],
'BMI': [bmi],
'DiabetesPedigreeFunction': [dpf],
'Age': [age]
})
st.write(input_data)


    #add important features 
st.subheader("Important Features for Diabetes Prediction")
importances = model.feature_importances_
features =input_data.columns
    #crete a dataframe for feature importance
feature_importance_df = pd.DataFrame({
        'Feature': features,
        'Importance': importances
    }).sort_values(by='Importance', ascending=False)
#st.write(feature_importance_df)
with st.expander("⚕️Important Features"):
        #display feature importance
        fig_importance = px.bar(
            feature_importance_df,
            x='Importance',
            y='Feature',
            orientation='h',
            title='Feature Importance',
            color='Importance',
            color_continuous_scale='Viridis')
        
        st.plotly_chart(fig_importance)

# Prediction button:
if st.button("Predict"):
   prediction = model.predict(input_data)[0]
   
   if prediction == 1:
        st.error("🩸 The model predicts: Diabetes Detected")
   else:
        st.success("✅ The model predicts: No Diabetes")

#display prob 
prob =model.predict_proba(input_data)
st.write(prob)
st.metric(label="prob of diabetes ",value =f"{prob[0][1]:.2f}")
st.progress(int(prob[0][1]*100),text="diabetes probability")

        # risk level interpretation
st.subheader("Risk Level Interpretation")
if prob[0][1] < 0.2:
 st.success("Low Risk of Diabetes")
elif 0.2 <= prob[0][1] < 0.5:
 st.warning("Moderate Risk of Diabetes")
else:
 st.error("High Risk of Diabetes")