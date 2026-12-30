# 🍽️ Sistema de Restaurantes | Python

Projeto desenvolvido durante meus estudos na **Alura**, com o objetivo de praticar conceitos de Programação Orientada a Objetos (POO) utilizando Python.

## 📌 Sobre o projeto

O sistema permite cadastrar restaurantes, gerenciar seus estados de funcionamento e registrar avaliações de clientes.

O projeto foi desenvolvido para aplicar conceitos fundamentais da linguagem Python, utilizando classes, objetos, métodos e propriedades.

## 🚀 Funcionalidades

- Cadastro de restaurantes.
- Listagem de restaurantes cadastrados.
- Ativação e desativação de restaurantes.
- Registro de avaliações de clientes.
- Cálculo da média das avaliações.
- Exibição de informações dos restaurantes.

## 🛠️ Tecnologias utilizadas

- Python
- Programação Orientada a Objetos (POO)

## 📂 Estrutura do projeto

```text
restaurante-poo-python/
│
├── app.py
│
└── modelos/
    ├── restaurante.py
    └── avaliacao.py
```

## 📚 Conceitos praticados

- Classes e objetos
- Construtores (`__init__`)
- Encapsulamento por convenção
- Métodos de instância
- Métodos de classe (`@classmethod`)
- Propriedades (`@property`)
- Listas e estruturas condicionais
- Importação e organização de módulos

## ▶️ Como executar

1. Clone o repositório.
2. Acesse a pasta do projeto.
3. Execute o comando:

```bash
python app.py
```

As avaliações usam uma escala de **0 a 5**. O exemplo registra 5, 4 e 2, com média de 3,7. Notas fora da escala são descartadas.

### Testes automatizados

```bash
python -m unittest discover -s tests -v
```

Os testes verificam média, escala, ausência de avaliações e alternância de estado.

## 🎯 Objetivo

Consolidar meus conhecimentos em Python e Programação Orientada a Objetos, desenvolvendo uma base para projetos mais estruturados.

## 👨‍💻 Autor

**Emanoel Busson**

Projeto desenvolvido como parte dos estudos de Python na Alura.

[GitHub](https://github.com/EmanoelBusson)

## Exportação de indicadores para análise

O módulo `indicadores.py` exporta um CSV com nome, categoria, estado, quantidade e média de avaliações; não exporta nomes de clientes. Médias ausentes permanecem vazias. Exemplo com dados demonstrativos:

```bash
python -c "import app; from indicadores import exportar_indicadores; exportar_indicadores('indicadores.csv')"
```

Importe o CSV no Excel ou Power BI para explorar os agregados. Trata-se de um exercício de estudo em memória, não de um sistema de produção.
