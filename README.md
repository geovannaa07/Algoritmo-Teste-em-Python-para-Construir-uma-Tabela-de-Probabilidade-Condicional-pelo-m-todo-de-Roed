# Algoritmo de Teste para Construção de uma Tabela de Probabilidade Condicional pelo Método de Roed

Este projeto apresenta um algoritmo em Python para a construção automatizada de uma **Tabela de Probabilidade Condicional (CPT — Conditional Probability Table)** pelo método de Roed.

O projeto foi desenvolvido no contexto das atividades do **Laboratório do Grupo de Redes Elétricas Inteligentes (GREI), da Universidade Federal do Ceará (UFC)**.

## Objetivo

O algoritmo modela a relação probabilística entre um nó filho e um ou mais nós pais. Para cada combinação de estados dos nós pais, são calculados:

- o risco médio ponderado (`X_bar`);
- a probabilidade de cada estado do nó filho;
- o estado mais provável do nó filho.

Os pesos dos nós pais são normalizados e utilizados para calcular o risco médio. Em seguida, uma função de distância exponencial, controlada pelo fator de concentração `R`, transforma esse risco em probabilidades condicionais.

## Estados padrão

Os estados dos nós pais são:

```text
Pouco Provável, Provável, Altamente Provável
```

Os estados do nó filho são:

```text
Seguro, Moderado, Crítico
```

Esses estados podem ser substituídos durante a execução do programa.

## Requisitos

- Python 3.9 ou superior recomendado;
- NumPy;
- Pandas;
- Matplotlib.

## Instalação das dependências

No terminal, dentro da pasta do projeto, execute:

```bash
pip install -r requirements.txt
```

## Como executar

```bash
python construir_cpt_roed.py
```

O programa solicitará interativamente:

1. o nome da dimensão analisada;
2. o nome do nó filho;
3. a quantidade de nós pais;
4. o nome e o peso de cada nó pai;
5. o fator de concentração `R`;
6. os estados dos nós pais;
7. os estados possíveis do nó filho.

Ao final, será gerado um arquivo de imagem com nome semelhante a:

```text
cpt_nome_da_dimensao.png
```

A imagem contém gráficos de barras com as probabilidades condicionais para cada combinação de estados dos nós pais.

## Exemplo de configuração

Uma configuração possível é:

```text
Dimensão: Demanda Elétrica
Nó filho: Nível de Risco
Nós pais: Temperatura e Carregamento
Pesos: 0.4 e 0.6
R: 4.0
```

## Bibliotecas utilizadas

- **NumPy:** operações numéricas e mapeamento dos estados;
- **Pandas:** organização da tabela de probabilidades;
- **Matplotlib:** geração dos gráficos;
- **itertools e math:** combinação dos estados e cálculos exponenciais.

## Estrutura do projeto

```text
.
├── construir_cpt_roed.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Referência indicada no código

A visualização gerada pelo algoritmo informa como fonte: “Adaptado de Miktchyan et al. (2016) e Esboço-formulário-RB”. As referências completas devem ser conferidas e complementadas pelo grupo responsável pelo projeto.

## Licença

Este projeto é disponibilizado para fins acadêmicos e educacionais.
