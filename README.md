# 🌊 ECOWATER

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white" alt="JSON">
  <img src="https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge" alt="Status">
</p>

<p align="center">
  <strong>Transformando dados em consciência ambiental.</strong><br>
  Um sistema em Python para monitorar o consumo de água e incentivar hábitos mais sustentáveis.
</p>

---

## 💡 A ideia

Todos sabem que a água é um recurso essencial, mas poucas pessoas realmente acompanham quanto consomem.

O **ECOWATER** nasceu justamente para resolver esse problema: permitir que qualquer residência registre seu consumo, acompanhe seu histórico e descubra, através de um **ECO SCORE**, se está utilizando a água de forma eficiente.

Mais do que um projeto acadêmico, este sistema representa a aplicação da programação para resolver um problema real.

---

## ✨ O que o sistema faz?

*  **Cadastro e Edição de Residências:** Registro inicial e gerenciamento do nome do local e quantidade de moradores.
*  **Registro de Consumo:** Lançamento facilitado do volume de água diário utilizado em litros (L).
*  **Painel Estatístico:** Exibição do consumo total, média diária, maior/menor consumo registrado e histórico geral[cite: 1, 2].
*  **Cálculo do ECO SCORE:** Uma nota inteligente de 0 a 100 baseada na meta recomendada de 150L diários por pessoa.
*  **Estimativa da Conta de Água:** Cálculo aproximado do valor da conta com base em faixas de tarifação progressiva por m³[cite: 1, 2].
*  **Alertas e Dicas:** Recomendações personalizadas de economia e avisos automáticos caso o consumo ultrapasse 30% da média[cite: 1, 2].
*  **Persistência Local:** Salvamento e carregamento automático das informações em formato JSON[cite: 1, 2].

---

## 🛠 Tecnologias e Conceitos

- **Linguagem:** Python 🐍
- **Persistência:** JSON 📄 (Tratamento e manipulação de arquivos locais estruturados)[cite: 1]
- **Arquitetura:** Programação Modular 🧠 (Separação entre interface e funções de negócios)[cite: 1, 2]
- **Robustez:** Validação de entradas com tratamento de erros e exceções (`try/except`)[cite: 1].

---

## 📸 Demonstração

*Veja como o sistema funciona na prática através do terminal:*

| Menu Principal | Cadastro | Cálculo do Eco Score |
| :---: | :---: | :---: |
| <img src="assets/menu.png" width="250px" alt="Menu do Sistema"> | <img src="assets/cadastro.png" width="250px" alt="Tela de Cadastro"> | <img src="assets/ecoscore.png" width="250px" alt="Visualização do Eco Score"> |

---

## 🌱 ECO SCORE

O sistema calcula automaticamente um índice baseado no limite ideal de consumo por morador e classifica a residência conforme a tabela abaixo[cite: 1]:

| ECO SCORE | Classificação | Situação Prática |
| :--- | :--- | :--- |
| 🟢 **90–100** | Excelente | Consumo altamente eficiente[cite: 1]. |
| 🟢 **75–89**  | Sustentável | Bom uso dos recursos, com pequenas margens de melhoria[cite: 1]. |
| 🟡 **60–74**  | Regular | Consumo acima do ideal, requer revisão de hábitos[cite: 1]. |
| 🟠 **40–59**  | Desperdício Moderado | Alerta ligado para vazamentos ou banhos longos[cite: 1]. |
| 🔴 **0–39**   | Crítico | Consumo excessivo, exige ações corretivas imediatas[cite: 1]. |

---

## 📂 Estrutura do Projeto

A organização dos arquivos segue o modelo de módulos nativos do Python[cite: 1, 2]:

```text
ECOWATER
├── dados.json             # Arquivo gerado para persistência do histórico e residência
├── functions.py           # Módulo com todas as funções, cálculos e tratamentos de dados
├── main.py                # Ponto de entrada que gerencia a execução e o fluxo do menu
└── README.md