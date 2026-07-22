import streamlit as st

st.header("Emotion Text Classification")
text = st.text_input("Enter the text")

st. text(text)
with open ("vector.pkl","rb+")
    vector = pickle.load(file)
    encoder = {0 : 'anger',
           1: 'disgust',
           2: 'fear',
           3: 'joy',
           4: 'love',
           5: 'neutral',
           6: 'sadness',
           7: 'surprise'}

    st.header("Emotion Text Classification")
    text = st.text_input("Enter the text")
    bn =st.button("Click Here")
    if bn and text:
        result = model.predict(vector.transform([text]))
        st.text(encoder[result[0]]) 
