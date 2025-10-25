import streamlit as st
import pandas as pd
import io

st.title("Missing Items from Branch Stock not in FK Products")

# File upload widgets
branch_file = st.file_uploader("Upload Branch Stock Excel File", type=["xlsx"])
fk_file = st.file_uploader("Upload FK Products Excel File", type=["xlsx"])

if branch_file is not None and fk_file is not None:
    try:
        # Read the first sheet of the uploaded branch stock file
        branch_df = pd.read_excel(branch_file)
        
        # Read the first sheet of the uploaded FK products file
        fk_df = pd.read_excel(fk_file)
        
        # Extract unique product codes from FK
        fk_codes = set(fk_df['product_code'].unique())
        
        # Filter branch stock where Item Code is not in FK product_codes
        missing_df = branch_df[~branch_df['Item Code'].isin(fk_codes)]
        
        st.write(f"Total missing items: {len(missing_df)}")
        
        # Display the missing data
        st.dataframe(missing_df)
        
        # Create an in-memory Excel file
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            missing_df.to_excel(writer, sheet_name='Missing_Items', index=False)
        
        # Get the Excel file content
        excel_data = output.getvalue()
        
        # Provide download button for Excel file
        st.download_button(
            label="Download Missing Data as Excel",
            data=excel_data,
            file_name="missing_branch_stock.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    except ValueError as ve:
        st.error(f"Error reading the files: {ve}. Please ensure the files contain the correct column names ('Item Code' in branch stock and 'product_code' in FK products).")
    except Exception as e:
        st.error(f"An error occurred: {e}")
else:
    st.info("Please upload both the Branch Stock and FK Products Excel files to proceed.")
