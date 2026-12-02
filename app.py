import streamlit as st
from observability.demo import generate
from observability.analytics import audit, anomalies, summarize, explain
from observability.access import allowed, require

st.set_page_config(page_title='AI Data Observability', layout='wide')
st.title('AI Data Observability')
st.caption('Independent portfolio demonstration | Synthetic data only')
role = st.sidebar.selectbox('Simulated role', ['Analyst','Viewer'])
st.sidebar.caption('Role selector demonstrates policy only; no authentication.')
pages = {'Overview':'overview','Financial audit':'audit','Anomaly detection':'anomalies','Insight assistant':'assistant'}
page = st.sidebar.radio('Workspace', [p for p,a in pages.items() if allowed(role,a)])
require(role,pages[page])
frame = generate()
if page == 'Overview':
    s = summarize(frame)
    a,b,c = st.columns(3)
    a.metric('Observations', s['observations']); b.metric('Mismatches', s['mismatches']); c.metric('Mean latency (s)', f"{s['mean_latency']:.2f}")
    st.line_chart(frame.pivot(index='timestamp',columns='pipeline',values='latency'))
    st.dataframe(frame, hide_index=True)
elif page == 'Financial audit':
    result = audit(frame)
    st.caption('Amounts in integer cents; differences are not losses.')
    st.dataframe(result[result.mismatch], hide_index=True)
elif page == 'Anomaly detection':
    result = anomalies(frame)
    st.caption('Isolation Forest flags are investigative candidates, not verified incidents.')
    st.metric('Flagged observations', int(result.anomaly.sum()))
    st.scatter_chart(result, x='records', y='latency', color='anomaly')
    st.dataframe(result[result.anomaly], hide_index=True)
else:
    st.caption('Deterministic, rule-based explanation; no LLM connected.')
    st.write(explain(frame))
