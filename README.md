<div align="center">

# 💰 Simulador de Análise Financeira

[![Status do Projeto](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)](#)
[![GitHub repo size](https://img.shields.io/github/repo-size/luhring-julian/AnaliseFinanceira?style=for-the-badge)](https://github.com/luhring-julian/AnaliseFinanceira)
[![GitHub language count](https://img.shields.io/github/languages/count/luhring-julian/AnaliseFinanceira?style=for-the-badge)](https://github.com/luhring-julian/AnaliseFinanceira)
[![GitHub last commit](https://img.shields.io/github/last-commit/luhring-julian/AnaliseFinanceira?style=for-the-badge)](https://github.com/luhring-julian/AnaliseFinanceira/commits/main)
[![GitHub issues](https://img.shields.io/github/issues/luhring-julian/AnaliseFinanceira?style=for-the-badge)](https://github.com/luhring-julian/AnaliseFinanceira/issues)
[![GitHub License](https://img.shields.io/github/license/luhring-julian/AnaliseFinanceira?style=for-the-badge)](https://github.com/luhring-julian/AnaliseFinanceira/blob/main/LICENSE)

<br>

<img src="link-da-imagem" alt="Banner do Projeto" width="100%">

</div>

## 📝 Descrição

<p align="justify">
O Simulador de Análise Financeira é uma ferramenta desenvolvida em Python que permite realizar análises básicas de movimentação financeira pessoal. O projeto foi criado como parte do aprendizado dos conceitos fundamentais de Python durante o Bootcamp de Backend com Python da DIO em parceria com LuizaLabs. A aplicação calcula o saldo final com base em entradas e saídas financeiras, fornecendo diagnósticos automatizados sobre a saúde financeira do usuário através de indicadores booleanos claros e objetivos.
</p>

## ⚙️ Funcionalidades Principais

### Core Features

- 💰 **Cálculo de Saldo Final** - Processa saldo inicial, entradas e saídas para determinar o saldo final
- 📊 **Resumo Numérico** - Apresenta dados organizados com saldo inicial, entradas, saídas, saldo final e movimentação total
- 🔍 **Diagnóstico Financeiro** - Análise automatizada através de indicadores booleanos (True/False)

### Indicadores de Diagnóstico

- ✅ **Conta Ativa** - Verifica se o saldo final é diferente de zero
- 💚 **Saldo Saudável** - Analisa se o saldo está acima do limite permitido e é positivo
- 📈 **Fôlego Positivo** - Indica se o saldo final é maior que zero
- 🔄 **Movimentação Detectada** - Confirma se houve entradas ou saídas na conta
- ⚖️ **Análise Entrada vs Saída** - Compara valores de entrada e saída
- 🛡️ **Verificação de Segurança** - Analisa se o limite está ok OU se a entrada cobre a saída

## 🖥️ Exemplo de Uso

### Execução do Programa

```
=== SIMULADOR DE ANÁLISE FINANCEIRA ===
Bem-vindo ao simulador de análise financeira.
Por favor, insira os seguintes dados:

Saldo inicial da conta: R$ 1000.00
Valor total de entradas (receitas): R$ 2500.00
Valor total de saídas (despesas): R$ 1800.00
Limite permitido para saldo na conta: R$ 500.00

=== RESUMO NUMÉRICO ===
Saldo inicial.............: R$  1000.0
Entradas..................: R$  2500.0
Saídas....................: R$  1800.0
Saldo final...............: R$  1700.0
Movimentação total........: R$  4300.0

=== DIAGNÓSTICO FINANCEIRO (True/False)===
Conta ativa..........................: True
Saldo saudável.......................: True
Fôlego positivo......................: True
Houve movimentação...................: True
Entrada > Saída......................: True
Limite ok OU entrada cobre saída.....: True

Análise concluída. Obrigado por utilizar o simulador!
```

## 🛠️ Tecnologias

### Linguagem de Programação

[![Python](https://img.shields.io/badge/Python-%233776AB.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

### Conceitos Aplicados

- **Entrada de Dados** - `input()` e conversão de tipos com `float()`
- **Operadores Aritméticos** - Soma, subtração para cálculos financeiros
- **Operadores Lógicos** - `and`, `or`, `not` para análises condicionais
- **Operadores de Comparação** - `>=`, `>`, `==`, `!=` para diagnósticos
- **Operadores de Identidade** - `is not` para verificações específicas
- **Formatação de Saída** - `print()` com formatação de strings

### Ferramentas de Desenvolvimento

[![VS Code](https://img.shields.io/badge/VS%20Code-%23007ACC.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white)](https://code.visualstudio.com/)
[![Git](https://img.shields.io/badge/Git-%23F05032.svg?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)

<!-- Para mais badges, visite: https://github.com/Ileriayo/markdown-badges -->

## 🚀 Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- [![Python](https://img.shields.io/badge/Python-%233776AB.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/) (versão 3.6 ou superior)
- [![Git](https://img.shields.io/badge/Git-%23F05032.svg?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)

## ⚡ Instalação & Execução

```bash
# Clone este repositório
git clone https://github.com/luhring-julian/AnaliseFinanceira.git

# Navegue até o diretório
cd AnaliseFinanceira

# Execute o simulador
python simulador_analise_financeira.py
```

### 📋 Como Usar

1. Execute o arquivo Python
2. Insira o **saldo inicial** da conta quando solicitado
3. Informe o **valor total de entradas** (receitas do período)
4. Insira o **valor total de saídas** (despesas do período)
5. Defina o **limite permitido** para o saldo da conta
6. Analise os resultados no **resumo numérico** e **diagnóstico financeiro**

## 📈 Roadmap

### ✅ Versão 1.0 (Atual)

- [x] Interface de linha de comando interativa
- [x] Cálculos básicos de movimentação financeira
- [x] Sistema de diagnóstico com indicadores booleanos
- [x] Validação de saldo saudável e fôlego financeiro
- [x] Análise de movimentação e comparações

### 🚀 Próximas Features (V2.0)

- [ ] Interface gráfica (GUI) com Tkinter ou PyQt
- [ ] Histórico de análises anteriores
- [ ] Exportação de relatórios em PDF/Excel
- [ ] Gráficos de evolução financeira
- [ ] Sistema de categorização de despesas
- [ ] Validação de entrada de dados mais robusta
- [ ] Suporte a múltiplas moedas

## 🤝 Como Contribuir

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add: nova feature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📜 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](./LICENSE) para mais detalhes.

## 👨‍💻 Autor

<img src="https://github.com/luhring-julian.png" width="100px" alt="Author Avatar" style="border-radius:50%"/>

**Julian Luhring**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/julianluhring)
[![GitHub](https://img.shields.io/badge/GitHub-%23181717.svg?style=for-the-badge&logo=github&logoColor=white)](https://github.com/luhring-julian)

<div align="center">
    <br>
    <p>
        <em>
            Desenvolvido com ❤️ por Julian Luhring<br>
            <strong>Projeto desenvolvido para reforçar os conceitos básicos de Python durante o Bootcamp de Backend com Python da DIO em parceria com LuizaLabs.</strong>
        </em>
    </p>
</div>

[⬆ Voltar ao topo](#-simulador-de-análise-financeira)
