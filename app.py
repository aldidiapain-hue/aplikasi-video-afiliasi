import streamlit as st
from gtts import gTTS
import moviepy.editor as mp
import tempfile

st.set_page_config(page_title="Pembuat Video Afiliasi", page_icon="🚀")

st.title("Pembuat Video Afiliasi 🚀")
st.write("Ubah teks dan gambar menjadi video siap upload tanpa membebani memori HP!")

# Input dari Pengguna
teks = st.text_area("Masukkan Teks Promosi (Narasi):", "Halo! Ini adalah produk terbaik dengan harga diskon.")
gambar = st.file_uploader("Upload Foto Produk (JPG/PNG)", type=['jpg', 'jpeg', 'png'])

if st.button("Buat Video Sekarang"):
    if gambar is not None and teks:
        st.info("Sedang memproses video... Mohon tunggu sebentar (bisa memakan waktu 1-2 menit).")
        
        try:
            # 1. Simpan gambar sementara
            with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_img:
                tmp_img.write(gambar.getvalue())
                img_path = tmp_img.name

            # 2. Buat suara dari teks (Text-to-Speech)
            audio_path = "suara.mp3"
            tts = gTTS(text=teks, lang='id', slow=False)
            tts.save(audio_path)

            # 3. Gabungkan Gambar dan Suara menjadi Video
            audio_clip = mp.AudioFileClip(audio_path)
            image_clip = mp.ImageClip(img_path).set_duration(audio_clip.duration)
            video = image_clip.set_audio(audio_clip)
            
            # 4. Render Video Akhir
            video_path = "video_afiliasi.mp4"
            video.write_videofile(video_path, fps=24, codec="libx264", audio_codec="aac")
            
            st.success("✅ Video berhasil dibuat!")
            
            # 5. Tombol Unduh untuk Pengguna
            with open(video_path, "rb") as file:
                st.download_button(
                    label="⬇️ Unduh Video Anda",
                    data=file,
                    file_name="video_afiliasi_siap_upload.mp4",
                    mime="video/mp4"
                )
                
        except Exception as e:
            st.error(f"Terjadi kesalahan saat memproses: {e}")
    else:
        st.warning("⚠️ Mohon isi teks promosi dan upload foto produk terlebih dahulu!")
