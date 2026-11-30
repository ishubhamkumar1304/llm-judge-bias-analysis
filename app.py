import streamlit as st
import pandas as pd
from sklearn.metrics import cohen_kappa_score
st.title('LLM judge bias audit')
st.caption('Offline evaluation of supplied judgments; does not train an RLHF model.')
f=st.file_uploader('Upload CSV with human, original, swapped, corrected labels (A/B/Tie; swapped labels use displayed order)',type='csv')
df=pd.read_csv(f or 'sample.csv')
cols=['human','original','swapped','corrected']
if not set(cols)<=set(df.columns) or df.empty or not df[cols].isin(['A','B','Tie']).all().all():
 st.error('Invalid labels or missing columns');st.stop()
reverse={'A':'B','B':'A','Tie':'Tie'}
flip=(df.original!=df.swapped.map(reverse)).mean()
st.metric('Position inconsistency',f'{flip:.1%}')
st.metric('Original human agreement',f'{(df.human==df.original).mean():.1%}')
st.metric('Corrected human agreement',f'{(df.human==df.corrected).mean():.1%}')
st.write('Corrected Cohen kappa',cohen_kappa_score(df.human,df.corrected))
st.dataframe(df)
st.download_button('Export audit',df.to_csv(index=False),'audit.csv')
