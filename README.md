
# 📊 Análise Estatística e Dashboard Interativo de E-commerce

Projeto desenvolvido para análise exploratória e visualização interativa de dados de produtos de vestuário em e-commerce, transformando análises estatísticas estáticas em uma aplicação web acessível pelo navegador via **Dash** e **Plotly**.

---

## 🎯 Objetivo do Projeto

Permitir que usuários finais e tomadores de decisão explorem métricas de vendas, preços, avaliações e descontos sem precisar interagir diretamente com código Python, utilizando filtros dinâmicos e gráficos interativos.

---

## 📈 Visualizações Disponíveis no Dashboard

O painel conta com um filtro interativo por **Gênero** que atualiza automaticamente 7 visualizações:

1. **Histograma:** Distribuição de frequência dos preços dos produtos.
2. **Gráfico de Dispersão:** Relação entre a nota média e o número de avaliações.
3. **Mapa de Calor (Heatmap):** Matriz de correlação entre variáveis numéricas (`Nota`, `N_Avaliações`, `Desconto`, `Preço` e `Qtd_Vendidos_Cod`).
4. **Gráfico de Barras:** Ranking das Top 10 marcas com maior volume de produtos cadastrados.
5. **Gráfico de Pizza:** Proporção de produtos distribuídos por temporada (`Primavera/Verão`, `Outono/Inverno`, etc.).
6. **Gráfico de Densidade:** Curva de distribuição dos percentuais de desconto aplicados.
7. **Gráfico de Regressão:** Tendência linear entre o volume de avaliações e a quantidade de itens vendidos.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pandas:** Manipulação, limpeza e agregação dos dados.
* **Matplotlib & Seaborn:** Análises exploratórias iniciais e gráficos estáticos.
* **Plotly Express & Figure Factory:** Criação de gráficos interativos.
* **Dash:** Construção da interface web e callbacks reativos.

---

## 📂 Estrutura do Projeto

```text
├── ecommerce_estatistica.csv       # Base de dados utilizada na análise
├── uso_matplotilib.py              # Script com visualizações estáticas (Matplotlib/Seaborn)
├── visualizacoes_interativas.py    # Aplicação web interativa (Dash/Plotly)
└── README.md                       # Documentação do projeto
```

---

## 🚀 Como Executar Localmente

### 1. Clone o repositório

```bash
git clone https://github.com
cd seu-repositorio
```

### 2. Instale as dependências

```bash
pip install pandas matplotlib seaborn plotly dash statsmodels scipy
```

### 3. Execute a aplicação Dash

```bash
python visualizacoes_interativas.py
```

### 4. Acesse no navegador

Após iniciar o servidor, abra o endereço exibido no terminal:

```text
http://127.0.0
```

---

## 👨‍💻 Autor

Desenvolvido por **Gustavo** como parte dos estudos em Ciência de Dados e Visualização Avançada (EBAC).
