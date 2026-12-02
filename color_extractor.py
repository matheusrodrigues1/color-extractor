
import numpy as np
from PIL import Image
from sklearn.cluster import KMeans


def preprocess_image(image, max_dimension=500):
    """
    Realiza o pré-processamento da imagem.

    Etapas:
    1. Converte a imagem para RGB.
    2. Redimensiona mantendo a proporção.
    3. Transforma os pixels em uma matriz NumPy.

    Args:
        image: imagem original no formato PIL.
        max_dimension: dimensão máxima permitida.

    Returns:
        processed_image: imagem após o pré-processamento.
        pixels: matriz contendo os valores RGB dos pixels.
    """

    # Converte a imagem para o padrão RGB.
    image = image.convert("RGB")

    # Cria uma cópia para preservar a imagem original.
    processed_image = image.copy()

    # Redimensiona a imagem mantendo sua proporção.
    processed_image.thumbnail((max_dimension, max_dimension))

    # Transforma a imagem em uma matriz de pixels RGB.
    pixels = np.asarray(processed_image, dtype=np.uint8)

    # Organiza os pixels em uma matriz de três colunas (R, G, B).
    pixels = pixels.reshape(-1, 3)

    return processed_image, pixels


def extract_dominant_colors(image, number_of_colors=5, max_pixels=10000, random_state=42):
    """
    Extrai as cores predominantes de uma imagem usando K-Means.

    Args:
        image: imagem PIL ou array NumPy em RGB.
        number_of_colors: quantidade de grupos de cores desejada.
        max_pixels: limite de pixels usados no agrupamento.
        random_state: semente para resultados reproduzíveis.

    Returns:
        Lista de dicionários com RGB, HEX e porcentagem de cada cor.
    """

    if isinstance(image, Image.Image):

        # Primeiro, carregamos a imagem.
        image = image.convert("RGB")

        # Reduz a imagem para acelerar o processamento.
        image.thumbnail((500, 500))

        # Transformamos os pixels em uma matriz.
        pixels = np.asarray(image, dtype=np.uint8)

    else:
        pixels = np.asarray(image, dtype=np.uint8)

    if pixels.ndim != 3 or pixels.shape[2] != 3:
        raise ValueError("A imagem precisa estar no formato RGB.")

    # Organizamos os pixels em uma matriz.
    pixels = pixels.reshape(-1, 3)

    if len(pixels) == 0:
        raise ValueError("A imagem não contém pixels.")

    number_of_colors = int(number_of_colors)

    if number_of_colors < 1:
        raise ValueError("A quantidade de cores deve ser maior que zero.")

    # Amostragem para evitar processar muitos pixels.
    rng = np.random.default_rng(random_state)

    if len(pixels) > max_pixels:
        indexes = rng.choice(
            len(pixels),
            size=max_pixels,
            replace=False
        )

        sample = pixels[indexes]

    else:
        sample = pixels

    # Não é possível criar mais grupos do que amostras disponíveis.
    clusters = min(number_of_colors, len(sample))

    # Executa o algoritmo K-Means.
    model = KMeans(
        n_clusters=clusters,
        random_state=random_state,
        n_init=10
    )

    labels = model.fit_predict(sample)

    # Calcula a quantidade de pixels em cada grupo.
    counts = np.bincount(labels, minlength=clusters)

    # Calcula a porcentagem de cada grupo.
    percentages = counts / counts.sum() * 100

    results = []

    # Calcula as cores representativas e seus códigos HEX.
    for center, percentage in zip(
        model.cluster_centers_,
        percentages
    ):

        rgb = tuple(
            int(round(value))
            for value in np.clip(center, 0, 255)
        )

        hex_code = "#{:02X}{:02X}{:02X}".format(*rgb)

        results.append({
            "rgb": rgb,
            "hex": hex_code,
            "percentage": float(percentage)
        })

    # Ordena as cores da maior para a menor participação.
    results.sort(
        key=lambda item: item["percentage"],
        reverse=True
    )

    return results
