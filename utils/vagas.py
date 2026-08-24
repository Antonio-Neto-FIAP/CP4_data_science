import csv
import math
import statistics
from collections import Counter
from datetime import date, datetime
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "vagas_backend.csv"

NAO_INFORMADO = "Não informado"

# Pequenas variações/typos encontrados na coluna "Motivo" do CSV original.
_MOTIVO_ALIASES = {
    "Localizaçção": "Localização",
    "Localizção": "Localização",
}


def _parse_lista(valor, separador=","):
    if not valor or valor == NAO_INFORMADO:
        return []
    itens = []
    for item in valor.replace(".", separador).split(separador):
        item = item.strip()
        if not item:
            continue
        itens.append(_MOTIVO_ALIASES.get(item, item))
    return itens


def _parse_data(valor):
    valor = valor.strip()
    if not valor or valor == NAO_INFORMADO:
        return None
    try:
        return datetime.strptime(valor, "%d/%m/%Y").date()
    except ValueError:
        return None


def _parse_salario(valor):
    valor = valor.strip()
    if not valor or valor == NAO_INFORMADO:
        return None
    limpo = valor.replace(".", "").replace(",", ".")
    try:
        return float(limpo)
    except ValueError:
        return None


def load_vagas():
    with open(DATA_PATH, encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))

    vagas = []
    for linha in linhas:
        stack_raw = linha["Principal Stack"].strip()
        vagas.append({
            "titulo": linha["Título da Vaga"].strip(),
            "descricao": linha["Descrição da Vaga"].strip(),
            "formato": linha["Formato"].strip() or NAO_INFORMADO,
            "cidade": linha["Localização (Cidade)"].strip() or NAO_INFORMADO,
            "empresa": linha["Empresa"].strip(),
            "stack": [s.strip() for s in stack_raw.split(",") if s.strip()] if stack_raw != NAO_INFORMADO else [],
            "salario_raw": linha["Salário"].strip(),
            "salario": _parse_salario(linha["Salário"]),
            "origem": linha["Origem da Vaga"].strip() or NAO_INFORMADO,
            "data": _parse_data(linha["Data de Abertura"]),
            "carga_horaria": linha["Carga Horária"].strip(),
            "senioridade": linha["Nível de Senioridade"].strip() or NAO_INFORMADO,
            "interesse": linha["Interesse"].strip() == "Sim",
            "motivo": _parse_lista(linha["Motivo"].strip(), separador=","),
            "link": linha["Link para a Vaga"].strip(),
        })
    return vagas


def wilson_ci(sucessos, n, confianca=0.95):
    """Intervalo de confiança de Wilson para uma proporção — mais estável que a
    aproximação normal quando a amostra é pequena, como é o caso aqui."""
    if n == 0:
        return (0.0, 0.0)

    z_por_confianca = {0.90: 1.6448536, 0.95: 1.959963985, 0.99: 2.5758293}
    z = z_por_confianca.get(confianca, 1.959963985)

    phat = sucessos / n
    denom = 1 + z ** 2 / n
    centro = phat + z ** 2 / (2 * n)
    margem = z * math.sqrt((phat * (1 - phat) + z ** 2 / (4 * n)) / n)

    baixo = max(0.0, (centro - margem) / denom)
    alto = min(1.0, (centro + margem) / denom)
    return (baixo, alto)


def estatisticas_salario(vagas):
    """Média, mediana e faixa dos salários informados num grupo de vagas."""
    valores = sorted(v["salario"] for v in vagas if v["salario"] is not None)
    n = len(valores)
    if n == 0:
        return {"n": 0, "media": None, "mediana": None, "minimo": None, "maximo": None, "valores": []}
    return {
        "n": n,
        "media": statistics.mean(valores),
        "mediana": statistics.median(valores),
        "minimo": valores[0],
        "maximo": valores[-1],
        "valores": valores,
    }


def opcoes_dropdown(vagas, campo):
    """Gera as opções (ordenadas por frequência) de um filtro de dropdown."""
    contagem = Counter(v[campo] for v in vagas)
    return [
        {"label": f"{valor} ({total})", "value": valor}
        for valor, total in contagem.most_common()
    ]


def opcoes_stack(vagas):
    contagem = Counter(tech for v in vagas for tech in v["stack"])
    return [
        {"label": f"{tech} ({total})", "value": tech}
        for tech, total in contagem.most_common()
    ]


def filtrar_vagas(vagas, origem=None, formato=None, cidade=None, senioridade=None,
                   stack=None, data_ini=None, data_fim=None):
    resultado = []
    for v in vagas:
        if origem and v["origem"] not in origem:
            continue
        if formato and v["formato"] not in formato:
            continue
        if cidade and v["cidade"] not in cidade:
            continue
        if senioridade and v["senioridade"] not in senioridade:
            continue
        if stack and not (set(stack) & set(v["stack"])):
            continue
        if data_ini and data_fim:
            if v["data"] is None:
                continue
            if not (data_ini <= v["data"] <= data_fim):
                continue
        resultado.append(v)
    return resultado


def intervalo_datas(vagas):
    datas = [v["data"] for v in vagas if v["data"] is not None]
    if not datas:
        hoje = date.today()
        return hoje, hoje
    return min(datas), max(datas)
