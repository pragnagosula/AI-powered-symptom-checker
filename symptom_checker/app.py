# app.py
import streamlit as st
from main import process_symptoms

st.set_page_config(page_title="AI Symptom Checker", page_icon="🩺")

st.title("🩺 AI-Powered Symptom Checker")

# Add disclaimer
st.warning("⚠️ **Disclaimer**: This tool is for informational purposes only and should not replace professional medical advice. Always consult with a healthcare provider for proper diagnosis and treatment.")

# Input section
st.subheader("Describe Your Symptoms")
user_input = st.text_area(
    "Please describe your symptoms in detail:",
    placeholder="E.g., I have been experiencing headaches for the past 3 days, along with fever and fatigue...",
    height=150
)

if st.button("🔍 Analyze Symptoms", type="primary"):
    if user_input.strip():
        with st.spinner("🔄 Analyzing your symptoms..."):
            try:
                result = process_symptoms(user_input)
                
                # Display results
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📋 Summary of Symptoms")
                    st.info(result.get("summary", "No summary available"))
                    
                    st.subheader("👨‍⚕️ Recommended Specialist")
                    st.success(result.get("specialist", "General Practitioner"))
                
                with col2:
                    st.subheader("🔍 Possible Conditions")
                    conditions = result.get("conditions", [])
                    
                    if not conditions or conditions == ["No conditions found"]:
                        st.write("No specific conditions identified.")
                    elif isinstance(conditions, list):
                        for i, condition in enumerate(conditions, 1):
                            st.write(f"{i}. {condition}")
                    else:
                        st.write(conditions)
                
                # Additional recommendations
                st.subheader("💡 Next Steps")
                st.markdown("""
                - **Consult a healthcare professional** for proper diagnosis
                - **Monitor your symptoms** and note any changes
                - **Seek immediate care** if symptoms worsen or become severe
                - **Keep a symptom diary** to share with your doctor
                """)
                
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")
                st.info("Please try again or contact support if the issue persists.")
    else:
        st.warning("⚠️ Please describe your symptoms before analyzing.")

# Sidebar with additional information
with st.sidebar:
    st.header("ℹ️ About This Tool")
    st.markdown("""
    This AI-powered symptom checker uses advanced language models to analyze symptom descriptions and provide:
    
    - Summary of reported symptoms
    - Possible conditions to consider
    - Recommended medical specialist
    
    **Remember**: This is not a medical diagnosis!
    """)
    
    st.header("🚨 When to Seek Immediate Care")
    st.markdown("""
    Seek emergency medical attention if you experience:
    - Chest pain or difficulty breathing
    - Severe headache or vision changes
    - High fever (>103°F/39.4°C)
    - Signs of stroke or heart attack
    - Severe abdominal pain
    """)
    
    st.header("📞 Emergency Contacts")
    st.markdown("""
    - **Emergency**: 911 (US)
    - **Poison Control**: 1-800-222-1222
    - **Crisis Hotline**: 988
    """)