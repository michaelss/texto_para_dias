import spacy
from spacy.matcher import Matcher
import unicodedata

# Carregar modelo spaCy em português
nlp = spacy.load("pt_core_news_lg")

# Números por extenso
NUM_POR_EXTENSO = {
    'zero': 0, 'um': 1, 'uma': 1, 'dois': 2, 'duas': 2, 'tres': 3,
    'quatro': 4, 'cinco': 5, 'seis': 6, 'sete': 7, 'oito': 8, 'nove': 9,
    'dez': 10, 'onze': 11, 'doze': 12
}

# Função para normalizar texto
def normalizar_texto(txt):
    txt = ''.join(c for c in unicodedata.normalize('NFD', txt)
                  if unicodedata.category(c) != 'Mn').lower()
    for palavra, valor in NUM_POR_EXTENSO.items():
        txt = txt.replace(f"({palavra})", str(valor))
        txt = txt.replace(f" {palavra} ", f" {valor} ")
    return txt

# Conversão para dias
def converter_unidade(qtd, unidade):
    unidade = unidade.lower()
    if "ano" in unidade:
        return qtd * 365
    elif "mes" in unidade:
        return qtd * 30
    elif "dia" in unidade:
        return qtd
    return 0

# Extrair tempo usando spaCy Matcher
def extrair_dias(txt):
    txt = normalizar_texto(txt)
    doc = nlp(txt)

    matcher = Matcher(nlp.vocab)
    pattern = [
        {"LIKE_NUM": True},  # Número
        {"LOWER": {"IN": ["ano", "anos", "mes", "meses", "dia", "dias"]}}
    ]
    matcher.add("TEMPO", [pattern])

    matches = matcher(doc)
    total_dias = 0

    for match_id, start, end in matches:
        qtd = int(doc[start].text)
        unidade = doc[start + 1].text
        total_dias += converter_unidade(qtd, unidade)

    return total_dias

# Testes
print(extrair_dias("1 ano e 0 dias mais multa"))
print(extrair_dias("03 (três) meses"))
print(extrair_dias("1 ano 3 meses 10 dias"))
print(extrair_dias("02 (DOIS) ANOS, 11 (ONZE) MESES E 10 DIAS DE PRAZO"))
