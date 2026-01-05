import streamlit as st

def calculate_m_score(dsri, gmi, aqi, sgi, depi, sgai, lvgi, tata):
    """
    Calculates the Beneish M-Score using the standard 8-variable model.
    """
    m_score = (-4.84 + (0.92 * dsri) + (0.528 * gmi) + (0.404 * aqi) + 
               (0.892 * sgi) + (0.115 * depi) - (0.172 * sgai) + 
               (4.037 * tata) - (0.327 * lvgi))
    return m_score

def main():
    st.set_page_config(page_title="Beneish M-Score Detector", layout="wide")
    
    st.title("📊 Financial Fraud Detection: Beneish M-Score")
    st.markdown("""
    This app uses the **Beneish (rule) model**, identified as the best performing model in the evaluation 
    (F1-score: 0.645, ROC-AUC: 0.904), to detect potential earnings manipulation.
    """)

    st.sidebar.header("Input Financial Indices")
    st.sidebar.info("Enter the pre-calculated indices for the company.")

    # Input fields for the 8 variables
    col1, col2 = st.columns(2)
    
    with col1:
        dsri = st.number_input("DSRI (Days Sales in Receivables Index)", value=1.0, step=0.01, help="Ratio of receivables to sales vs. prior year.")
        gmi = st.number_input("GMI (Gross Margin Index)", value=1.0, step=0.01, help="Ratio of prior year gross margin to current year.")
        aqi = st.number_input("AQI (Asset Quality Index)", value=1.0, step=0.01, help="Ratio of non-current assets (other than PP&E) to total assets.")
        sgi = st.number_input("SGI (Sales Growth Index)", value=1.0, step=0.01, help="Ratio of current year sales to prior year sales.")

    with col2:
        depi = st.number_input("DEPI (Depreciation Index)", value=1.0, step=0.01, help="Ratio of prior year depreciation rate to current year.")
        sgai = st.number_input("SGAI (SGA Expenses Index)", value=1.0, step=0.01, help="Ratio of current year SGA expenses to sales vs. prior year.")
        lvgi = st.number_input("LVGI (Leverage Index)", value=1.0, step=0.01, help="Ratio of total debt to total assets vs. prior year.")
        tata = st.number_input("TATA (Total Accruals to Total Assets)", value=0.0, step=0.01, help="Total accruals calculated as the change in working capital.")

    if st.button("Calculate M-Score"):
        m_score = calculate_m_score(dsri, gmi, aqi, sgi, depi, sgai, lvgi, tata)
        
        st.divider()
        st.subheader(f"M-Score Result: {m_score:.4f}")
        
        # Standard threshold is -1.78. Scores higher than this suggest manipulation.
        threshold = -1.78
        
        if m_score > threshold:
            st.error("🚨 **Potential Manipulator Detected**")
            st.write(f"The score is above the threshold of {threshold}, indicating a high probability of earnings manipulation.")
        else:
            st.success("✅ **Non-Manipulator**")
            st.write(f"The score is below the threshold of {threshold}, indicating a low probability of earnings manipulation.")

        # Display Metrics based on the document evaluation
        st.info(f"**Model Context:** According to project results, this model achieved a Recall of 1.00, "
                f"ensuring no manipulators are missed, despite a trade-off in precision.")

if __name__ == "__main__":
    main()
    