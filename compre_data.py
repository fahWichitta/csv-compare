import streamlit as st
import pandas as pd

st.set_page_config(page_title="CSV Compare Tool")

st.title("CSV Compare Tool")

# =====================================
# UPLOAD FILES
# =====================================

source_file = st.file_uploader(
    "เลือกไฟล์ต้นทาง (Source CSV)",
    type=["csv"]
)

target_file = st.file_uploader(
    "เลือกไฟล์ปลายทาง (Target CSV)",
    type=["csv"]
)

# =====================================
# PROCESS
# =====================================

if source_file and target_file:

    source_df = pd.read_csv(source_file)
    target_df = pd.read_csv(target_file)

    st.subheader("ข้อมูลไฟล์")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Source Rows:", len(source_df))
        st.write("Source Columns:", len(source_df.columns))

    with col2:
        st.write("Target Rows:", len(target_df))
        st.write("Target Columns:", len(target_df.columns))

    # =====================================
    # CHECK COLUMN
    # =====================================

    if list(source_df.columns) != list(target_df.columns):

        st.error("Column ไม่ตรงกัน")

        source_cols = set(source_df.columns)
        target_cols = set(target_df.columns)

        st.write("Only in SOURCE:")
        st.write(list(source_cols - target_cols))

        st.write("Only in TARGET:")
        st.write(list(target_cols - source_cols))

    else:

        # =====================================
        # NORMALIZE
        # =====================================

        source_df = source_df.fillna("").astype(str)
        target_df = target_df.fillna("").astype(str)

        max_rows = max(len(source_df), len(target_df))

        source_df = source_df.reindex(range(max_rows)).fillna("")
        target_df = target_df.reindex(range(max_rows)).fillna("")

        # =====================================
        # COMPARE
        # =====================================

        differences = []

        for row_idx in range(max_rows):

            for col in source_df.columns:

                source_value = source_df.at[row_idx, col]
                target_value = target_df.at[row_idx, col]

                if source_value != target_value:

                    differences.append({
                        "row_number": row_idx + 1,
                        "column_name": col,
                        "source_value": source_value,
                        "target_value": target_value
                    })

        # =====================================
        # RESULT
        # =====================================

        if differences:

            st.error(f"พบข้อมูลต่างกัน {len(differences)} จุด")

            diff_df = pd.DataFrame(differences)

            st.dataframe(diff_df)

            csv = diff_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Difference CSV",
                data=csv,
                file_name="data_difference.csv",
                mime="text/csv"
            )

        else:

            st.success("ข้อมูลตรงกันทั้งหมด ✅")