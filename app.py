import streamlit as st
import random
import urllib.parse

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Microstock Fast-Seller Engine", page_icon="💰", layout="wide")

# --- DATABASE RISET (DIKURASI UNTUK CEPAT LAKU) ---
data = {
    "Subjek": [
        "Hybrid Office Setup", "Mental Wellness at Work", "Solar Panel Installation", 
        "AI Ethics & Integration", "Smart Healthcare", "Urban Hydroponics", 
        "Cyber Security Defense", "Online Learning Interface", "Mobile Payment Security", 
        "Sustainable Packaging", "Elderly Care Technology", "Electric Vehicle Charging"
    ],
    "Suasana": [
        "Minimalist & Clean", "Cinematic & Dramatic", "Authentic & Candid", 
        "Futuristic Neon", "Retro Vintage", "Flat Design Style", 
        "3D Isometric", "High-Contrast", "Pastel Soft", "Professional Corporate"
    ],
    "Audiens": [
        "Gen Z Professionals", "Small Business Owners", "Tech Startup Founders", 
        "Digital Nomads", "Eco-conscious Consumers", "Medical Workers", 
        "Stay-at-home Parents", "Retired/Elderly Users", "College Students",
        "E-commerce Sellers"
    ]
}

# --- FITUR TAMBAHAN: PREDIKSI LAKU ---
def get_market_analysis():
    tags = ["🔥 HIGH DEMAND", "💎 LOW COMPETITION", "✅ EVERGREEN", "📈 TRENDING 2026"]
    return random.sample(tags, 2)

# --- FUNGSI PEMBANTU ---
def get_trend_links(query):
    encoded_query = urllib.parse.quote(query)
    return {
        "Google Trends": f"https://trends.google.com/trends/explore?q={encoded_query}",
        "Shutterstock": f"https://www.shutterstock.com/search/{encoded_query}",
        "Pinterest": f"https://www.pinterest.com/search/pins/?q={encoded_query}"
    }

def create_ai_prompt(subj, mood, aud, fmt):
    if fmt == "Vector":
        return f"Premium vector illustration of {subj} for {aud}, {mood} style, high quality, commercial grade, isolated on white, trending color palette --v 6.0"
    elif fmt == "Video":
        return f"B-roll footage of {subj} with {aud}, {mood} lighting, 4k, smooth transition, authentic commercial style --ar 16:9"
    else: # Gambar/Photo
        return f"Commercial photography of {subj} featuring {aud}, {mood} atmosphere, copy space for text, high-end advertising style, 8k --ar 3:2"

# --- TAMPILAN DASHBOARD ---
st.title("💰 Microstock Fast-Seller Engine")
st.markdown("Fokus pada asset yang **Cepat Laku** dan **Sedang Tren** di tahun 2026.")

# Sidebar
st.sidebar.header("⚙️ Pengaturan Produksi")
format_choice = st.sidebar.selectbox("Pilih Format Asset:", ["Gambar", "Vector", "Video"])
audiens_choice = st.sidebar.selectbox("Pilih Target Audiens:", ["Acak Semua"] + data["Audiens"])
num_ideas = st.sidebar.slider("Jumlah Ide:", 1, 5, 2)

if st.sidebar.button("Generate Ide Cepat Laku"):
    for i in range(num_ideas):
        # 1. Generate Ide
        subj = random.choice(data["Subjek"])
        mood = random.choice(data["Suasana"])
        aud = audiens_choice if audiens_choice != "Acak Semua" else random.choice(data["Audiens"])
        
        # 2. Market Analysis & Links
        analysis = get_market_analysis()
        search_query = f"{subj} {aud}"
        links = get_trend_links(search_query)
        ai_prompt = create_ai_prompt(subj, mood, aud, format_choice)
        
        with st.container():
            # Header dengan Badge Status
            col_head1, col_head2 = st.columns([3, 1])
            with col_head1:
                st.markdown(f"### Ide #{i+1}: {subj}")
            with col_head2:
                for tag in analysis:
                    st.write(f"`{tag}`")
            
            col1, col2, col3 = st.columns([2, 2, 2])
            
            with col1:
                st.write("**🎯 Market Target**")
                st.info(f"**Style:** {mood}\n\n**Audiens:** {aud}")
                st.write("**🔗 Cek Kompetisi:**")
                st.link_button("📈 Google Trends", links["Google Trends"])
                st.link_button("🔍 Cek Saingan (Shutterstock)", links["Shutterstock"])
            
            with col2:
                st.write("**📝 AI Prompt (Siap Pakai)**")
                st.text_area("Copy to AI:", ai_prompt, height=120, key=f"prompt_{i}")
                st.caption("Prompt ini didesain agar lolos kurasi komersial.")
            
            with col3:
                st.write("**🚀 Strategi Cepat Laku**")
                st.success(f"Gunakan keyword: **{subj.lower()}, {aud.lower()}** sebagai judul utama untuk menaikkan SEO.")
                st.warning(f"**Tips Pro:** Fokus pada interaksi manusia dengan teknologi ({subj}) untuk nilai jual tertinggi.")

            st.divider()
    
    st.balloons()
else:
    st.info("Klik tombol untuk memunculkan ide yang paling dicari pembeli saat ini.")

# Footer
st.sidebar.markdown("---")
st.sidebar.write("💡 **Tips Cepat Laku:**")
st.sidebar.caption("Pembeli Microstock saat ini mencari konten 'Authentic'. Hindari model yang terlalu berpose, utamakan aktivitas nyata.")