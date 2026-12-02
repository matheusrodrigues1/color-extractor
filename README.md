# 🎨 Color Extractor — Extração de Cores de Imagens

Projeto acadêmico de Processamento Digital de Sinais e Imagens (PDSI).

O Color Extractor é uma aplicação que recebe uma imagem e identifica suas cores predominantes. O sistema utiliza o algoritmo **K-Means** para agrupar pixels com cores semelhantes e gerar uma paleta com códigos HEX, valores RGB e participação percentual estimada.

## Funcionalidades

- Envio de imagens nos formatos PNG, JPG, JPEG e WEBP.
- Escolha de 3 a 10 cores para a paleta.
- Extração das cores predominantes com K-Means.
- Exibição dos códigos HEX e valores RGB.
- Estimativa da porcentagem de cada grupo de cores.
- Download dos resultados em CSV ou TXT.

## Tecnologias

- Python
- Streamlit
- Pillow
- NumPy
- scikit-learn
- pandas

## Como executar localmente

### 1. Pré-requisitos

Instale o Python 3.10 ou superior e o Git.

Verifique as instalações:

```bash
python --version
git --version
```

No Linux, se o comando `python` não funcionar, tente `python3`.

### 2. Baixe ou clone o projeto

```bash
git clone https://github.com/SEU-USUARIO/color-extractor.git
cd color-extractor
```

Se ainda não criou o repositório no GitHub, primeiro baixe/extraia a pasta do projeto e siga a seção **Publicar no GitHub**.

### 3. Crie um ambiente virtual

Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```powershell
py -m venv .venv
.venv\Scripts\activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a aplicação

```bash
streamlit run app.py
```

O Streamlit abrirá o sistema no navegador. Se não abrir automaticamente, acesse o endereço local exibido no terminal, normalmente `http://localhost:8501`.

## Como utilizar

1. Abra a aplicação.
2. Envie uma imagem.
3. Escolha a quantidade de cores desejada na barra lateral.
4. Aguarde o processamento.
5. Consulte a paleta, os códigos HEX, os valores RGB e as porcentagens.
6. Baixe os resultados em CSV ou TXT, se desejar.

## Como funciona o processamento

1. A imagem é convertida para RGB.
2. Os pixels são representados por três valores: R (vermelho), G (verde) e B (azul).
3. Uma amostra de pixels é selecionada para reduzir o tempo de processamento.
4. O K-Means agrupa os pixels em K grupos, de acordo com a semelhança entre suas cores.
5. O centro de cada grupo representa uma cor predominante.
6. A quantidade de pixels de cada grupo é usada para estimar sua participação percentual.

**Importante:** as porcentagens são estimativas baseadas na amostra processada. O resultado depende da imagem e da quantidade de grupos escolhida.

## Estrutura do projeto

```text
color-extractor/
├── app.py
├── color_extractor.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_color_extractor.py
```

## Teste básico

Execute:

```bash
python -m unittest discover -s tests
```

## Publicar no GitHub

Crie um repositório público chamado `color-extractor` no GitHub. Depois, dentro da pasta do projeto:

```bash
git init
git add .
git commit -m "Primeira versão do Color Extractor"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/color-extractor.git
git push -u origin main
```

Substitua `SEU-USUARIO` pelo seu nome de usuário do GitHub.

## Possíveis melhorias futuras

- Comparar paletas de duas imagens.
- Permitir copiar um código HEX com um clique.
- Criar um histórico de imagens analisadas.
- Adicionar gráficos para visualizar a distribuição das cores.
- Testar o algoritmo com diferentes quantidades de grupos.

## Autor

Projeto individual desenvolvido para a disciplina de Processamento Digital de Sinais e Imagens (PDSI).

colocar um pre processamento
resultados