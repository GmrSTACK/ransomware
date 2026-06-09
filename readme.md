# 🛡️ Simulador de Criptografia Simétrica & Recuperação Forense

> **Status do Projeto:** 🚀 Concluído / Laboratório de Portfólio

Este repositório demonstra, de forma prática e controlada, a arquitetura interna e o comportamento de ataques de indisponibilidade de dados (Ransomware), com foco principal no desenvolvimento da solução defensiva (mecanismo de descriptografia e criação de vacinas digitais).

---

### ⚠️ AVISO DE ISENÇÃO DE RESPONSABILIDADE
Este projeto possui finalidade estritamente educacional, laboratorial e de pesquisa em segurança da informação. O código foi desenvolvido para atuar exclusivamente sobre um diretório controlado local e específico (`sandbox`). O autor não se responsabiliza pelo uso indevido ou modificações maliciosas deste software.

---

## 🛠️ Visão Geral do Projeto

A aplicação foi dividida em dois componentes modulares para evidenciar o ciclo de vida de um incidente de segurança e a respetiva resposta a incidentes:

| Componente | Função no Cenário Forense |
| :--- | :--- |
| `simulador_cripto.py` | Simula a ação do vetor de ataque. Varre o diretório alvo, gera uma chave criptográfica robusta e cifra os arquivos através de criptografia simétrica. |
| `recuperador_dados.py` | Atua como a ferramenta de contenção e resposta. Localiza a chave de segurança armazenada e reverte o processo, restaurando os arquivos originais. |

## 🧠 Conceitos e Tecnologias Demonstrados

No desenvolvimento deste ecossistema, apliquei conceitos fundamentais exigidos em Engenharia de Software e Cibersegurança:

* **Python 3:** Utilização de recursos nativos para automação de scripts estruturados.
* **Cryptographic Primitives:** Implementação da especificação **Fernet** (baseada em AES-128 em modo CBC com HMAC-SHA256 para autenticação), garantindo integridade e confidencialidade.
* **SO & File System:** Manipulação avançada de caminhos e árvores de diretórios com varredura recursiva através da biblioteca nativa `os`.
* **Forense Digital:** Demonstração prática do fluxo de retenção, destruição lógica e engenharia reversa de chaves criptográficas.

## 📂 Estrutura do Repositório

```text
📂 projeto-cripto-portfolio/
 ├── 📂 alvo_testes/          # Sandbox: pasta isolada contendo arquivos de teste
 ├── 📄 simulador_cripto.py    # Script de cifragem estruturada
 ├── 📄 recuperador_dados.py   # Script de engenharia reversa e vacina
 ├── 📄 chave_secreta.key     # Artefato gerado (Chave Simétrica)
 └── 📄 README.md             # Documentação técnica do projeto