import numpy as np
from PIL import Image
from sklearn.cluster import KMeans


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
        image = image.convert("RGB")
        # Reduz a imagem para acelerar o processamento sem alterar a original exibida.
        image.thumbnail((500, 500))
        pixels = np.asarray(image, dtype=np.uint8)
    else:
        pixels = np.asarray(image, dtype=np.uint8)

    if pixels.ndim != 3 or pixels.shape[2] != 3:
        raise ValueError("A imagem precisa estar no formato RGB.")

    pixels = pixels.reshape(-1, 3)

    if len(pixels) == 0:
        raise ValueError("A imagem não contém pixels.")

    number_of_colors = int(number_of_colors)
    if number_of_colors < 1:
        raise ValueError("A quantidade de cores deve ser maior que zero.")

    # Amostragem para evitar processar milhões de pixels em imagens grandes.
    rng = np.random.default_rng(random_state)
    if len(pixels) > max_pixels:
        indexes = rng.choice(len(pixels), size=max_pixels, replace=False)
        sample = pixels[indexes]
    else:
        sample = pixels

    # Não é possível criar mais grupos do que amostras disponíveis.
    clusters = min(number_of_colors, len(sample))

    model = KMeans(
        n_clusters=clusters,
        random_state=random_state,
        n_init=10
    )
    labels = model.fit_predict(sample)

    counts = np.bincount(labels, minlength=clusters)
    percentages = counts / counts.sum() * 100

    results = []
    for center, percentage in zip(model.cluster_centers_, percentages):
        rgb = tuple(int(round(value)) for value in np.clip(center, 0, 255))
        hex_code = "#{:02X}{:02X}{:02X}".format(*rgb)
        results.append({
            "rgb": rgb,
            "hex": hex_code,
            "percentage": float(percentage)
        })

    results.sort(key=lambda item: item["percentage"], reverse=True)
    return results
