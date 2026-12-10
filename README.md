# PCHM - Coleta de Resíduos com Heurísticas em Python

Este projeto implementa heurísticas adaptadas ao Problema do Caminho Hamiltoniano Mínimo (PCHM) para otimização de rotas de coleta de resíduos sólidos na cidade de Quixadá-CE. As rotas são geradas com base em dados reais e distâncias oficiais obtidas via Google Distance Matrix.

## 📁 Estrutura do Projeto

- `main.py` — Arquivo principal para execução dos algoritmos.
- `cheapest_insertion.py` — Implementação da heurística da Aresta Mais Barata.
- `vizinho_mais_proximo.py` — Implementação da heurística do Vizinho Mais Próximo.
- `algoritmo_genetico.py` — Implementação do Algoritmo Genético (seleção por torneio, elitismo, crossover OX e mutação por troca).
- `dois_opt.py` — Busca local 2-opt, usada para refinar as rotas geradas pelas heurísticas (Garagem e Lixão ficam fixos nas pontas).
- `dados_matriz.py` — Nomes dos 20 pontos e matrizes de distância (metros) e tempo (segundos).
- `utils.py` — Funções auxiliares.
- `testar_hiperparametros.py` — Testa variações dos hiperparâmetros do Algoritmo Genético (100 sementes por valor).
- `benchmark_tsplib.py` — Compara as heurísticas em instâncias ATSP da [TSPLIB95](https://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/).
- `tsplib_instances/` — Arquivos `.atsp` usados pelo benchmark.
- `img_rotas_via_kepler/` — Imagens das rotas geradas via [kepler.gl](https://kepler.gl).
- `csv_rotas_source/` — Arquivos `.csv` contendo a ligação entre os pontos para visualização no kepler.gl.

---

## ⚙️ Requisitos

- [Python 3.10+](https://www.python.org/downloads/)
- [Anaconda (opcional, mas recomendado)](https://www.anaconda.com/products/distribution)

---

## 🐍 Configuração

1. **Abra o terminal no diretório desejado da sua máquina**

2. **Clone o repositório:**

```bash
git clone https://github.com/jaimegsn/pchm-coleta-residuos.git
```


3. **Entre na Pasta do Projeto:**

```bash
cd pchm-coleta-residuos
```

4. **(Opcional) Crie um ambiente virtual com o Anaconda:**

```bash
conda create -n pchm-env python=3.10

conda activate pchm-env
```

5. **Instale as Dependências:**

```bash
pip install numpy
```

6. **Execute os algoritmos rodando a `main.py`:**

```bash
python main.py
```

---

## 🧬 Teste de Hiperparâmetros do Algoritmo Genético

Roda o AG com 100 sementes para cada valor testado, variando um hiperparâmetro por vez e mantendo os demais no padrão (`tamanho_populacao=100`, `geracoes=300`, `tamanho_torneio=3`, `elitismo=2`, `taxa_mutacao=0.1`):

```bash
python testar_hiperparametros.py
```

---

## 📊 Benchmark com a TSPLIB95

1. **Instale a dependência extra:**

```bash
pip install tsplib95
```

> ⚠️ O `tsplib95` 0.7.1 fixa versões antigas de `networkx` e `tabulate` e, ao ser instalado, faz o downgrade delas. Se você já usa versões mais novas (por exemplo, o `scikit-image` precisa de `networkx>=3.0`), reinstale-as depois com `pip install "networkx==<versão>" "tabulate==<versão>"`. O pip vai mostrar um aviso de conflito, mas o `tsplib95` funciona normalmente. Para evitar isso, use um ambiente virtual próprio (passo 4 da Configuração).

2. **Baixe as instâncias `.atsp`** da TSPLIB95, descompacte (`gzip -d`) e coloque-as em `tsplib_instances/`.

3. **Execute:**

```bash
python benchmark_tsplib.py
```

Como a TSPLIB trata do ciclo fechado (TSP) e este projeto resolve um caminho aberto com início e fim fixos (PCHM), o script sorteia dois pontos (com semente fixa, para ser reproduzível) como início e fim de cada instância. O valor "melhor conhecido" da TSPLIB serve só como referência de dificuldade, não como ótimo comparável.
