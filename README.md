# Portifólio + Estudo de Mercado

Site pessoal em [Dash](https://dash.plotly.com/) que reúne meu portfólio (formação, cursos, experiências e skills) e um estudo de mercado sobre vagas de **Backend Júnior/Estágio**, com filtros interativos, KPIs estatísticos e gráficos.

🔗 **Deploy:** https://cp4-data-science.onrender.com

## Páginas

| Rota | Página | Conteúdo |
|---|---|---|
| `/` | Quem sou eu | Apresentação pessoal e redes |
| `/qualificacoes` | Qualificações | Formação acadêmica, cursos e experiências |
| `/skills` | Skills | Hard e soft skills |
| `/analise` | Análise | Estudo de mercado sobre vagas Backend Jr/Estágio |

### Estudo de Mercado (`/analise`)

Análise de vagas de Backend Júnior/Estágio coletadas em diferentes plataformas (Indeed, Catho, Programathor, etc.), com:

- **Filtros** por origem, formato, localização, senioridade, stack e período de abertura da vaga.
- **KPIs**: total de vagas, taxa de interesse (com intervalo de confiança de Wilson, 95%).
- **Gráficos**: interesse por formato/origem/stack, motivos mais citados.
- **Faixa salarial**: média, mediana, faixa (mín–máx) e boxplot por senioridade, com o aviso de que a amostra de vagas com salário informado é pequena.

Os filtros e KPIs são recalculados dinamicamente via callbacks do Dash — nada é pré-computado no HTML.

## Stack

- **[Dash](https://dash.plotly.com/) 4** — framework web (Flask por baixo)
- **Dash Bootstrap Components** — layout, tema [DARKLY](https://bootswatch.com/darkly/)
- **Plotly** — gráficos (pizza, barras, boxplot)
- **Gunicorn** — servidor WSGI em produção

## Estrutura do projeto

```
app.py                 # ponto de entrada, registra o layout e o tema
config.py              # host/porta/debug (lê variáveis de ambiente em produção)
components/            # header e footer compartilhados
pages/                 # uma página por rota (dash.register_page)
  home.py
  qualificacoes.py
  skills.py
  analise.py            # estudo de mercado
utils/
  vagas.py              # leitura do CSV, parsing e estatísticas (Wilson CI, salário)
data/
  vagas_backend.csv     # dataset das vagas avaliadas
assets/                 # CSS customizado e imagens (carregado automaticamente pelo Dash)
```

## Rodando localmente

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python app.py
```

O app sobe em `http://127.0.0.1:8050`.

## Deploy

Configurado para rodar com Gunicorn (`gunicorn app:server`), lendo `PORT` de variável de ambiente — pronto para plataformas como Render, Railway ou PythonAnywhere. Veja `config.py` para os detalhes de host/porta/debug em produção.

## Sobre os dados

As 42 vagas analisadas foram avaliadas manualmente por mim durante minha busca por oportunidades de Backend Júnior/Estágio — os campos "Interesse" e "Motivo" refletem minha própria avaliação de cada vaga, não um critério objetivo de mercado.
