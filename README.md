# Como configurar e executar o projeto

## 1. Crie um ambiente virtual (opcional, mas recomendado)

```bash
python -m venv .venv
source .venv/bin/activate
```

## 2. Instale as dependências

```bash
pip install -r requirements.txt
```

## 3. Instale o modelo spaCy em português

```bash
python -m spacy download pt_core_news_lg
```

## 4. Execute o script principal

```bash
python converte_dias.py
```