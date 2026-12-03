
import streamlit as st
import pandas as pd
from PIL import Image
from color_extractor import extract_dominant_colors, preprocess_image

st.set_page_config(page_title="Analisador de Cores", page_icon="🎨", layout="wide")

st.title("🎨 Analisador de Cores")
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
        # Abre a imagem original no formato RGB.
        image = Image.open(uploaded_file).convert("RGB")

        # --------------------------------------------------
        # 1. PRÉ-PROCESSAMENTO DA IMAGEM
        # --------------------------------------------------

        st.subheader("Pré-processamento da imagem")

        # Prepara a imagem para a análise.
        processed_image, pixels = preprocess_image(image)

        col1, col2 = st.columns(2)

        with col1:
            st.caption("Imagem original")
            st.image(image, use_container_width=True)

        with col2:
            st.caption("Imagem pré-processada")
            st.image(processed_image, use_container_width=True)

        # Apresenta informações do pré-processamento.
        st.write(
            f"**Dimensões após o pré-processamento:** "
            f"{processed_image.width} × {processed_image.height} pixels"
        )

        st.write(
            f"**Quantidade de pixels:** "
            f"{len(pixels):,}".replace(",", ".")
        )

        st.info(
            "A imagem foi convertida para RGB e redimensionada "
            "mantendo sua proporção, com dimensão máxima de 500 × 500 pixels."
        )

        st.divider()

        # --------------------------------------------------
        # 2. EXTRAÇÃO DAS CORES COM K-MEANS
        # --------------------------------------------------

        left, right = st.columns([1, 1])

        with left:
            st.subheader("Imagem enviada")
            st.image(image, use_container_width=True)

        with st.spinner("Analisando as cores da imagem..."):

            # Envia a imagem e a quantidade de cores escolhida
            # para a função responsável pela extração.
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

        # --------------------------------------------------
        # 3. DETALHAMENTO DAS CORES
        # --------------------------------------------------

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

        st.dataframe(
            dataframe,
            use_container_width=True,
            hide_index=True
        )

        # --------------------------------------------------
        # 4. RESULTADOS
        # --------------------------------------------------

        st.subheader("Resultados")

        # Apresenta um resumo das cores identificadas.
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Cores identificadas",
                len(colors)
            )

        with col2:
            st.metric(
                "Cor predominante",
                colors[0]["hex"]
            )

        with col3:
            st.metric(
                "Participação da cor predominante",
                f'{colors[0]["percentage"]:.2f}%'
            )

        # Gráfico com a participação de cada cor.
        st.write("Distribuição das cores encontradas:")

        grafico = pd.DataFrame({
            "Cor": [item["hex"] for item in colors],
            "Participação (%)": [
                item["percentage"] for item in colors
            ]
        })

        st.bar_chart(
            grafico.set_index("Cor")
        )

        # --------------------------------------------------
        # 5. DOWNLOAD DOS RESULTADOS
        # --------------------------------------------------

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
        3. Veja o pré-processamento da imagem.
        4. Consulte a paleta, os códigos HEX e as porcentagens.
        5. Visualize os resultados.
        6. Se desejar, baixe os arquivos.
        """
    )

st.divider()
