"""
Algoritmo de teste para construção de uma CPT pelo método de Roed.

Projeto do Laboratório do Grupo de Redes Elétricas Inteligentes (GREI)
Universidade Federal do Ceará (UFC)
"""

import itertools
import math
import sys

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def gerar_cpt_roed(
    pesos,
    R=4.0,
    dim="Dimensao",
    filho="Filho",
    pais=None,
    l_pai=None,
    l_filho=None,
):
    """Gera a CPT e uma matriz visual com as probabilidades calculadas."""
    if pais is None:
        pais = [f"Pai {i + 1}" for i in range(len(pesos))]

    if l_pai is None:
        l_pai = ["Pouco Provável", "Provável", "Altamente Provável"]

    if l_filho is None:
        l_filho = ["Seguro", "Moderado", "Crítico"]

    if not pesos or sum(pesos) == 0:
        raise ValueError("É necessário informar pelo menos um peso, e a soma não pode ser zero.")

    if len(pais) != len(pesos):
        raise ValueError("A quantidade de pais deve ser igual à quantidade de pesos.")

    # Mapeamento numérico dos estados para o intervalo [0.0, 1.0].
    num_pai = np.linspace(0.0, 1.0, len(l_pai))
    num_filho = np.linspace(0.0, 1.0, len(l_filho))

    # Normalização dos pesos.
    w_norm = [peso / sum(pesos) for peso in pesos]
    n_p = len(pesos)
    dados = []

    # Cálculo da CPT para todas as combinações dos estados dos nós pais.
    for idxs in itertools.product(range(len(l_pai)), repeat=n_p):
        x_bar = sum(peso * num_pai[i] for peso, i in zip(w_norm, idxs))

        # Distância exponencial: e^(-R * |X_bar - estado_filho|).
        massas = [math.exp(-R * abs(x_bar - estado)) for estado in num_filho]
        probs = [(massa / sum(massas)) * 100 for massa in massas]

        linha = {pais[p]: l_pai[i] for p, i in enumerate(idxs)}
        linha["Risco Médio (X_bar)"] = round(x_bar, 3)

        for k, estado in enumerate(l_filho):
            linha[f"P({filho} = {estado})"] = round(probs[k], 1)

        linha["Estado Mais Provável"] = l_filho[int(np.argmax(probs))]
        dados.append(linha)

    df_cpt = pd.DataFrame(dados)

    # Construção do gráfico.
    n_comb = len(df_cpt)
    ncols = min(3, n_comb)
    nrows = math.ceil(n_comb / ncols)

    fig, axes = plt.subplots(nrows, ncols, figsize=(15, 11), sharey=True)
    pesos_str = ", ".join(f"w{i + 1}={pesos[i]:.2f}" for i in range(len(pesos)))
    pais_formatados = ", ".join(f"P{i + 1}: {nome}" for i, nome in enumerate(pais))

    fig.suptitle(
        f"CPT — Dimensão: {dim}\n"
        f"Nó Filho: [{filho}]  |  Pais: {pais_formatados}\n"
        f"Parâmetros: {pesos_str}, R={R}",
        fontsize=10.5,
        fontweight="bold",
        x=0.05,
        y=0.96,
        ha="left",
    )

    axes = np.array([axes]).flatten() if n_comb == 1 else axes.flatten()
    cores = ["#00b06b", "#e6bc12", "#d9531e"][: len(l_filho)]

    for idx, row in df_cpt.iterrows():
        ax = axes[idx]
        probs = [row[f"P({filho} = {estado})"] for estado in l_filho]
        barras = ax.bar(
            l_filho,
            probs,
            color=cores,
            width=0.55,
            edgecolor="black",
            linewidth=0.6,
        )

        for barra in barras:
            altura = barra.get_height()
            if altura > 0.3:
                ax.annotate(
                    f"{altura:.1f}%",
                    xy=(barra.get_x() + barra.get_width() / 2, altura),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                    fontweight="bold",
                )

        linhas_titulo = []
        for p, nome_original in enumerate(pais):
            nome_curto = (
                nome_original
                if len(nome_original) <= 24
                else f"{nome_original[:22]}..."
            )
            linhas_titulo.append(f"P{p + 1}: {nome_curto}: {row[nome_original]}")

        ax.set_title("\n".join(linhas_titulo), fontsize=7.5, loc="left", pad=4, fontweight="semibold")
        ax.set_ylim(0, 112)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=8)
        ax.grid(axis="y", linestyle="--", alpha=0.3)
        ax.tick_params(axis="x", labelsize=8.5)

    for j in range(n_comb, len(axes)):
        fig.delaxes(axes[j])

    plt.subplots_adjust(left=0.05, right=0.97, top=0.82, bottom=0.07, hspace=0.45, wspace=0.28)
    fig.text(
        0.05,
        0.02,
        "Fonte: Adaptado de Miktchyan et al. (2016) e Esboço-formulário-RB",
        fontsize=8,
        fontstyle="italic",
        color="gray",
    )

    nome_arquivo = f"cpt_{dim.lower().replace(' ', '_')}.png"
    plt.savefig(nome_arquivo, dpi=300, bbox_inches="tight")
    print(f"\nProcedimento finalizado! Gráfico salvo como: '{nome_arquivo}'")

    plt.close()
    return df_cpt


if __name__ == "__main__":
    if sys.stdin.isatty():
        import termios

        termios.tcflush(sys.stdin, termios.TCIFLUSH)

    print("CONSTRUÇÃO DE UMA CPT")

    dim = input("Digite o nome da dimensão analisada: ").strip()
    filho = input("Digite o nome do nó filho: ").strip()

    n = int(input("Quantos nós pais deseja inserir? "))
    pais, pesos = [], []

    for i in range(n):
        pais.append(input(f"Nome do Pai {i + 1}: ").strip())
        pesos.append(float(input(f"Peso w{i + 1} para '{pais[-1]}': ")))

    R = float(input("Digite o fator de concentração R (ex: 4.0): "))

    print("\nCONFIGURAÇÃO DOS ESTADOS")
    raw_p = input("Estados dos pais separados por vírgula (Enter para utilizar padrão): ").strip()
    l_pai = [x.strip() for x in raw_p.split(",")] if raw_p else None

    raw_f = input("Estados do filho separados por vírgula (Enter para utilizar padrão): ").strip()
    l_filho = [x.strip() for x in raw_f.split(",")] if raw_f else None

    print("\nCalculando e gerando a CPT...")
    gerar_cpt_roed(pesos, R, dim, filho, pais, l_pai, l_filho)
