import io
import streamlit as st
import pandas as pd
from PIL import Image
from color_extractor import extract_dominant_colors

st.set_page_config(page_title="Color Extractor", page_icon="🎨", layout="wide")

st.title("🎨 Color Extractor")
st.write("Envie uma imagem e descubra automaticamente suas cores predominantes.")

with st.sidebar:
    st.header("Configurações")
    number_of_colors = st.slider("Quantidade de cores", min_value=3, max_value=10, value=5)
    st.caption("O algoritmo agrupa pixels com cores semelhantes para montar a paleta.")

uploaded_file = st.file_uploader(
    "Escolha uma imagem",
    type=["png", "jpg", "jpeg", "webp"],
    help="Formatos aceitos: PNG, JPG, JPEG e WEBP."
)

if uploaded_file is not None:
    try:
        image = Image.open(uploaded_file).convert("RGB")
        left, right = st.columns([1, 1])

        with left:
            st.subheader("Imagem enviada")
            st.image(image, use_container_width=True)

        with st.spinner("Analisando as cores da imagem..."):
            colors = extract_dominant_colors(image, number_of_colors)

        with right:
            st.subheader("Paleta de cores")
            palette_cols = st.columns(min(5, len(colors)))
            for index, item in enumerate(colors):
                with palette_cols[index % len(palette_cols)]:
                    hex_color = item["hex"]
                    st.markdown(
                        f"""
                        <div style="
                            background-color:{hex_color};
                            height:90px;
                            border-radius:10px;
                            border:1px solid #999;
                        "></div>
                        """,
                        unsafe_allow_html=True
                    )
                    st.markdown(f"**{hex_color}**")
                    st.caption(f'{item["percentage"]:.1f}% da imagem')

        st.subheader("Detalhamento das cores")
        dataframe = pd.DataFrame([
            {
                "Cor (HEX)": item["hex"],
                "Vermelho (R)": item["rgb"][0],
                "Verde (G)": item["rgb"][1],
                "Azul (B)": item["rgb"][2],
                "Participação (%)": round(item["percentage"], 2)
            }
            for item in colors
        ])
        st.dataframe(dataframe, use_container_width=True, hide_index=True)

        csv_data = dataframe.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "⬇️ Baixar paleta em CSV",
            data=csv_data,
            file_name="paleta_de_cores.csv",
            mime="text/csv"
        )

        text_data = "\n".join(
            f'{item["hex"]} - {item["percentage"]:.2f}%'
            for item in colors
        )
        st.download_button(
            "⬇️ Baixar códigos HEX",
            data=text_data,
            file_name="cores_hex.txt",
            mime="text/plain"
        )

        st.info(
            "Observação: as porcentagens são estimativas calculadas a partir "
            "dos grupos de pixels identificados pelo K-Means."
        )

    except Exception as error:
        st.error(f"Não foi possível processar a imagem: {error}")
else:
    st.info("Envie uma imagem acima para começar a extração das cores.")
    st.markdown(
        """
        **Como usar**
        1. Clique em 'Browse files' e selecione uma imagem.
        2. Escolha quantas cores deseja identificar.
        3. Veja a paleta, os códigos HEX e as porcentagens.
        4. Se desejar, baixe os resultados.
        """
    )

st.divider()
st.caption("Projeto acadêmico de Processamento Digital de Sinais e Imagens (PDSI).")
