// Voice Assistant - Connect browser to backend API
async function startVoiceQuery(textOrNull) {
  const payload = { query: textOrNull || '' };
  
  try {
    const res = await fetch('/shop/api/assistant/', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(payload)
    });
    
    const j = await res.json();
    
    if (j.speech) {
      // play with browser TTS
      if ('speechSynthesis' in window) {
        const u = new SpeechSynthesisUtterance(j.speech);
        u.rate = 0.9;
        window.speechSynthesis.speak(u);
      }
    }
    
    return j;
  } catch (err) {
    console.error('Voice query error:', err);
    return { error: err.message };
  }
}

// Button hookup example
document.addEventListener('DOMContentLoaded', () => {
  const voiceBtn = document.querySelector('#voiceBtn');
  if (voiceBtn) {
    voiceBtn.addEventListener('click', async () => {
      const q = prompt('Enter your search query (for demo):');
      if (!q) return;
      
      voiceBtn.disabled = true;
      voiceBtn.textContent = '🎙️ Processing...';
      
      const r = await startVoiceQuery(q);
      
      voiceBtn.disabled = false;
      voiceBtn.textContent = '🎙️';
      
      if (r.speech) {
        alert(r.speech);
      }
    });
  }
});
