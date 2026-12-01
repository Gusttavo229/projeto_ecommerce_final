import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
from dash import Dash, dcc, html, Input, Output

# 1. Carregar os dados
df = pd.read_csv('C:/Users/gusta/OneDrive/Documentos/projetos-python-EBAC/projeto_ecommerce_final/dados/ready/ecommerce_estatistica.csv')

# Garantir que não existam valores nulos na coluna de filtro
df['Gênero'] = df['Gênero'].fillna('Não definido')
opcoes_genero = ['Todos'] + sorted(df['Gênero'].unique().tolist())

# 2. Inicializar a aplicação Dash
app = Dash(__name__)
app.title = 'Dashboard Estatístico - E-commerce'

# 3. Layout da aplicação
app.layout = html.Div(
    style={'fontFamily': 'Arial, sans-serif', 'backgroundColor': '#f4f6f9', 'padding': '20px'},
    children=[
        html.H1(
            'Dashboard de Análise Estatística - E-commerce',
            style={'textAlign': 'center', 'color': '#2c3e50', 'marginBottom': '10px'}
        ),
        html.P(
            'Explore as distribuições, correlações e tendências dos produtos de forma interativa.',
            style={'textAlign': 'center', 'color': '#7f8c8d', 'marginBottom': '30px'}
        ),

        # Filtro Interativo
        html.Div(
            style={
                'width': '40%', 'margin': '0 auto 30px auto', 'backgroundColor': '#ffffff',
                'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'
            },
            children=[
                html.Label('Filtrar por Gênero:', style={'fontWeight': 'bold', 'color': '#34495e'}),
                dcc.Dropdown(
                    id='filtro-genero',
                    options=[{'label': g, 'value': g} for g in opcoes_genero],
                    value='Todos',
                    clearable=False,
                    style={'marginTop': '8px'}
                )
            ]
        ),

        # Linha 1: Histograma e Dispersão
        html.Div(
            style={'display': 'flex', 'gap': '20px', 'marginBottom': '20px'},
            children=[
                html.Div(dcc.Graph(id='grafico-histograma'), style={'flex': '1', 'backgroundColor': '#fff', 'borderRadius': '8px', 'padding': '10px'}),
                html.Div(dcc.Graph(id='grafico-dispersao'), style={'flex': '1', 'backgroundColor': '#fff', 'borderRadius': '8px', 'padding': '10px'})
            ]
        ),

        # Linha 2: Mapa de Calor e Gráfico de Barras
        html.Div(
            style={'display': 'flex', 'gap': '20px', 'marginBottom': '20px'},
            children=[
                html.Div(dcc.Graph(id='grafico-calor'), style={'flex': '1', 'backgroundColor': '#fff', 'borderRadius': '8px', 'padding': '10px'}),
                html.Div(dcc.Graph(id='grafico-barra'), style={'flex': '1', 'backgroundColor': '#fff', 'borderRadius': '8px', 'padding': '10px'})
            ]
        ),

        # Linha 3: Gráfico de Pizza e Densidade
        html.Div(
            style={'display': 'flex', 'gap': '20px', 'marginBottom': '20px'},
            children=[
                html.Div(dcc.Graph(id='grafico-pizza'), style={'flex': '1', 'backgroundColor': '#fff', 'borderRadius': '8px', 'padding': '10px'}),
                html.Div(dcc.Graph(id='grafico-densidade'), style={'flex': '1', 'backgroundColor': '#fff', 'borderRadius': '8px', 'padding': '10px'})
            ]
        ),

        # Linha 4: Gráfico de Regressão
        html.Div(
            style={'backgroundColor': '#fff', 'borderRadius': '8px', 'padding': '10px'},
            children=[
                dcc.Graph(id='grafico-regressao')
            ]
        )
    ]
)

# 4. Callback para atualizar todos os gráficos conforme o filtro
@app.callback(
    [
        Output('grafico-histograma', 'figure'),
        Output('grafico-dispersao', 'figure'),
        Output('grafico-calor', 'figure'),
        Output('grafico-barra', 'figure'),
        Output('grafico-pizza', 'figure'),
        Output('grafico-densidade', 'figure'),
        Output('grafico-regressao', 'figure')
    ],
    Input('filtro-genero', 'value')
)
def atualizar_dashboard(genero_selecionado):
    if genero_selecionado == 'Todos':
        dff = df.copy()
    else:
        dff = df[df['Gênero'] == genero_selecionado]

    # 1. Histograma (Distribuição de Preços)
    fig_hist = px.histogram(
        dff, x='Preço', nbins=20,
        title='1. Distribuição de Preços dos Produtos',
        labels={'Preço': 'Preço (R$)', 'count': 'Frequência'},
        color_discrete_sequence=['#3498db']
    )

    # 2. Dispersão (Nota vs Número de Avaliações)
    fig_disp = px.scatter(
        dff, x='Nota', y='N_Avaliações', hover_data=['Título', 'Marca'],
        title='2. Relação entre Nota e Número de Avaliações',
        labels={'Nota': 'Nota', 'N_Avaliações': 'Número de Avaliações'},
        color_discrete_sequence=['#9b59b6'], opacity=0.7
    )

    # 3. Mapa de Calor (Correlação entre variáveis numéricas)
    colunas_num = ['Nota', 'N_Avaliações', 'Desconto', 'Preço', 'Qtd_Vendidos_Cod']
    corr = dff[colunas_num].corr().round(2)
    fig_calor = px.imshow(
        corr, text_auto=True, color_continuous_scale='RdBu_r', zmin=-1, zmax=1,
        title='3. Mapa de Calor - Correlação entre Variáveis'
    )

    # 4. Gráfico de Barra (Top 10 Marcas)
    top_marcas = dff['Marca'].value_counts().head(10).reset_index()
    top_marcas.columns = ['Marca', 'Quantidade']
    fig_barra = px.bar(
        top_marcas, x='Quantidade', y='Marca', orientation='h',
        title='4. Top 10 Marcas com Mais Produtos',
        color='Quantidade', color_continuous_scale='Viridis'
    )
    fig_barra.update_layout(yaxis={'categoryorder': 'total ascending'})

    # 5. Gráfico de Pizza (Distribuição por Temporada)
    contagem_temp = dff['Temporada'].value_counts().reset_index()
    contagem_temp.columns = ['Temporada', 'Quantidade']
    fig_pizza = px.pie(
        contagem_temp, names='Temporada', values='Quantidade',
        title='5. Distribuição de Produtos por Temporada',
        color_discrete_sequence=px.colors.qualitative.Pastel
    )

    # 6. Gráfico de Densidade (Desconto)
    descontos_validos = dff['Desconto'].dropna().tolist()
    if len(descontos_validos) > 1 and len(set(descontos_validos)) > 1:
        fig_dens = ff.create_distplot(
            [descontos_validos], group_labels=['Desconto (%)'],
            show_hist=False, show_rug=False, colors=['#1abc9c']
        )
        fig_dens.update_layout(
            title='6. Densidade de Distribuição dos Descontos',
            xaxis_title='Desconto (%)', yaxis_title='Densidade'
        )
    else:
        fig_dens = px.histogram(
            dff, x='Desconto',
            title='6. Distribuição dos Descontos (Dados insuficientes para curva)'
        )

    # 7. Gráfico de Regressão (N_Avaliações vs Qtd_Vendidos_Cod)
    fig_reg = px.scatter(
        dff, x='N_Avaliações', y='Qtd_Vendidos_Cod', trendline='ols',
        hover_data=['Título', 'Marca'],
        title='7. Regressão: Número de Avaliações vs. Quantidade Vendida',
        labels={'N_Avaliações': 'Número de Avaliações', 'Qtd_Vendidos_Cod': 'Qtd. Vendida (Codificada)'},
        color_discrete_sequence=['#2980b9'], opacity=0.6
    )

    return fig_hist, fig_disp, fig_calor, fig_barra, fig_pizza, fig_dens, fig_reg

# 5. Executar o servidor
if __name__ == '__main__':
    app.run(debug=True, port=8051)
