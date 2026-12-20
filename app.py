import streamlit.components.v1 as components
speak_text = f"{v_name}, {med_text} Telugu lo: {telugu_med}".replace("'", "").replace('"', '')
lang_code = "te-IN" if v_lang == "Telugu Only" else "en-IN"
components.html(f"""
    <button onclick="speakNow()" style="background:#ff4b4b;color:white;padding:10px 20px;border:none;border-radius:10px;font-size:16px;">🔊 SPEAK PRESCRIPTION</button>
    <script>
    function speakNow(){{
      var msg = new SpeechSynthesisUtterance(`{speak_text}`);
      msg.lang = '{lang_code}';
      msg.rate = 0.9;
      window.speechSynthesis.speak(msg);
    }}
    </script>
""", height=60)
