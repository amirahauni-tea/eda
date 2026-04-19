import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io

st.set_page_config(page_title="Analyze Your Data", page_icon="📊",layout="wide")
st.title("👨🏿‍💻 Analyze Your Data")
st.write("📂 Upload A **CSV** or An **Excel** File To Explore Data Interactivity")

# for uploading file
uploaded_file = st.file_uploader("Upload A CSV or Excel File",type=["csv","xlsx"])

if uploaded_file is not None:
    try:
        # Detect file type using file name
        file_name = uploaded_file.name

        if file_name.endswith(".csv"):
            data = pd.read_csv(uploaded_file)   # cannot put ' '/" ", pd.read_csv(" ") will read as link/file

        elif file_name.endswith(".xlsx"):
            data = pd.read_excel(uploaded_file)

        else:
            st.error("Unsupported file type")
            st.stop()
          
    except Exception as e:
        st.error("Could Not Read Excel / CSV File. Please Check The File Format")
        st.exception(e)
        st.stop()

    st.success("✅ File Uploaded Successfully!")
    st.write("#### Preview of Data")
    # converting boolean columns [True/False] as str
    bool_cols = data.select_dtypes(include=['bool']).columns  # select bool columns
    data[bool_cols]= data[bool_cols].astype('str')  # update selected columns 
    st.dataframe(data.head())

    st.write("### 📃 Data Overview")
    st.write("Number of Rows : ",data.shape[0])
    st.write("Number of Columns : ",data.shape[1])
    st.write("Number of Missing Values : ",data.isnull().sum().sum())
    st.write("Number of Duplicate Records : ",data.duplicated().sum())

    st.write("### 📜 Complete Summary of Dataset")
    buffer = io.StringIO()  # get data into console
    data.info(buf=buffer)   # read data from console
    i = buffer.getvalue()
    st.text(i)              # use st.text --> preserved data format

    st.write("### 📑 Statistical Summary of Dataset")
    st.dataframe(data.describe())   # st.dataframe = show data in table

    st.write("### 📑 Statistical Summary For Non-Numerical Features of Dataset")
    non_numeric_cols = data.select_dtypes(include=['object', 'bool'])

    if not non_numeric_cols.empty:
        st.dataframe(non_numeric_cols.describe())
    else:
        st.info("ℹ️ No non-numerical columns found in this dataset.")    

    st.write("### ✂️ Select The Desired Columns For Analysis")
    selected_columns = st.multiselect("Choose Columns",data.columns.tolist())

    if selected_columns:
        st.dataframe(data[selected_columns].head())
    else:
        st.info("No Columns Selected. Showing Full Dataset")
        st.dataframe(data.head())

    st.write("### Data Visualization")
    st.write("Select **Columns** For Data Visualization")
    columns = data.columns.tolist()
    x_axis = st.selectbox("Select Column For X-Axis",options=columns)
    y_axis = st.selectbox("Select Column For Y-Axis",options=columns)

    # Creating Buttons For Diff Diff Charts
    col1,col2,col3 = st.columns(3)

    with col1:
        line_btn = st.button("Click Here To Generate The Line Graph")
    with col2:
        scatter_btn = st.button("Click Here To Generate The Scatter Plot")
    with col3:
        bar_btn = st.button("Click Here To Generate The Bar Graph")

    if line_btn:
        st.write("### Showing A Line Graph")
        fig,ax = plt.subplots()
        ax.plot(data[x_axis],data[y_axis])
        ax.set_xlabel(x_axis)
        ax.set_ylabel(y_axis)
        ax.set_title(f"Line Graph of {x_axis} Vs {y_axis}")
        st.pyplot(fig)  # show the graph
    
    if scatter_btn:
        st.write("### Showing A Scatter Plot")
        fig,ax = plt.subplots()
        ax.scatter(data[x_axis],data[y_axis])
        ax.set_xlabel(x_axis)
        ax.set_ylabel(y_axis)
        ax.set_title(f"Scatter Plot of {x_axis} Vs {y_axis}")
        st.pyplot(fig)  # show the graph

    if bar_btn:
        st.write("### Showing A Bar Graph ")
        fig,ax = plt.subplots()
        ax.bar(data[x_axis],data[y_axis])
        ax.set_xlabel(x_axis)
        ax.set_ylabel(y_axis)
        ax.set_title(f"Bar Graph of {x_axis} Vs {y_axis}")
        st.pyplot(fig)  # show the graph
