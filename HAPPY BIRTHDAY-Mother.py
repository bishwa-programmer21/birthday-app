import streamlit as st
import time

# Set page config
st.set_page_config(page_title="Mom's Birthday Surprise 🎂", page_icon="💖", layout="centered")

# --- CUSTOM CSS FOR UI IMPROVEMENT ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffe9f3 0%, #ffffff 100%);
    }
    .welcome-text {
        text-align: center; color: #FF1493; font-family: 'Arial';
        padding: 20px; border: 3px dashed #FF6B9D; border-radius: 15px;
        background-color: white; margin-bottom: 25px;
    }
    .quote-box {
        text-align: center; font-size: 1.5rem; font-weight: bold;
        padding: 20px; border-radius: 15px;
        background: linear-gradient(to right, #ff0000, #ff7f00, #3e9112, #0000ff, #4b0082, #8b00ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# --- INITIAL WELCOME MUSIC/VOICE ---
# This plays a soft welcome tune as soon as the page loads
st.components.v1.html("""
    <audio autoplay>
        <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3" type="audio/mpeg">
    </audio>
""", height=0)

# --- UI FIRST PAGE ---
st.markdown('<div class="welcome-text"><h1>🌸 Welcome Maa! 🌸</h1><h3>A small gift from your son...</h3></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    name = st.text_input("💖 Enter your name, Maa:", placeholder="Your Name...")
with col2:
    age = st.number_input("🎈 Your age today:", min_value=0, step=1)

if st.button("✨ CLICK TO UNLOCK YOUR SURPRISE ✨", use_container_width=True):
    if name and age:
        # 1. Voice Greeting: "Happy Birthday to you, Maa"
        # 2. Birthday Song (Plays immediately)
        st.components.v1.html(f"""
            <script>
                var msg = new SpeechSynthesisUtterance("Happy Birthday to you, Maa");
                window.speechSynthesis.speak(msg);
                
                var audio = new Audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3");
                audio.play();
            </script>
        """, height=0)

        # 3. Visual Effects
        st.balloons()
        st.snow()
        
        # 4. Happy Birthday Banner
        st.markdown("<h1 style='text-align: center; color: #FF1493; font-size: 4rem;'>🎉 HAPPY BIRTHDAY 🎉</h1>", unsafe_allow_html=True)
        
        # 5. Cake Image (with numeric candles 4 and 3)
        # Using a specialized 43rd birthday cake image
        st.image("https://img.freepik.com/premium-photo/cake-with-number-43-it_1101414-1188.jpg", 
                 caption="To the best Mom in the world!", use_container_width=True)

        # 6. Heartwarming Multicolour Quote
        st.markdown("""
            <div class="quote-box">
                "Mom, you are the heartbeat of our home and the soul of my life. <br>
                Thank you for being my strength and my sunshine every single day. <br>
                I am the luckiest son to have you!"
            </div>
        """, unsafe_allow_html=True)
        
        st.divider()

        # 7. Feedback Section
        st.subheader("📝 Message for your Son")
        remark = st.text_area("What did you think of this surprise, Maa?")
        score = st.slider("Rate your surprise (0 to 10):", 0, 10, 10)
        
        if st.button("Submit My Love ❤️"):
            st.success(f"Thank you Maa! You gave me a {score}/10! I love you!")
            st.confetti() # Some environments allow this via plugins, but balloons cover it!

    else:
        st.warning("Please enter your details first, Maa!")
