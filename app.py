import streamlit as st
from analyzer import review_code

st.set_page_config(page_title='Code Review Tool', page_icon='🧠')
st.title('AI-Based Code Review and Bug Detection')
st.write('Upload a Python file or paste code to find common bugs and risky patterns.')
upload = st.file_uploader('Upload Python file', type=['py'])
code = st.text_area('Paste Python code', height=260, value='def average(nums):\n    return sum(nums) / 0\n\npassword = "admin123"')
if upload:
    code = upload.getvalue().decode('utf-8', errors='replace')
if st.button('Review Code', type='primary'):
    result = review_code(code)
    st.metric('Issues found', len(result['issues']))
    if result['syntax_error']:
        st.error(result['syntax_error'])
    for item in result['issues']:
        with st.expander(f"{item['severity']}: {item['title']} (line {item['line']})"):
            st.write(item['description'])
            st.markdown('**Suggested fix:** ' + item['suggestion'])
    st.info(result['summary'])
    st.download_button('Download report', result['report'], 'code_review_report.md')
