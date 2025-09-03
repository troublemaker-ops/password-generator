import string,secrets
import streamlit as st
st.title('Password Generator')
length=st.slider("please enter the length of password:",4,5,6,7,8,9,10,11,12,13,14,15)
strength=st.radio("please enter the strength of password(1/2/3):",
   [ "1.digit only (weak)","2.digit + letter (medium)","3.digit + letter +symbol (strong)"])
if st.button("Generate Password"):
    if strength.startswith("1"):
        character=string.digits
    elif strength.startswith("2"):
        character=string.ascii_letters+string.digits
    else:
        character=string.ascii_letters+string.digits+string.punctuation
    password=(''.join(secrets.choice(character) for _ in range(int(length))))

    st.success(password)
