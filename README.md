# ⚽ Super Trunfo — Futebol Brasileiro

Jogo de cartas estilo **Super Trunfo** no terminal baseado em clubes do futebol brasileiro, desenvolvido em **Python** com interface colorida e organizada usando a biblioteca [`rich`](https://github.com/Textualize/rich).

---

## 📸 Prévia do Jogo

### 1. Sorteio e revelação das cartas
![Sorteio e revelação das cartas](screenshots/revelacao.png)

### 2. Disputa das 7 rodadas
![Disputa das 7 rodadas](screenshots/rodadas.png)

### 3. Revelação final das cartas e placar da batalha
![Revelação final e placar da batalha](screenshots/batalha1.png)

---

## 🎮 Modos de Jogo

1. **Infinito**: jogue quantas batalhas quiser acumulando títulos no placar geral até decidir sair.
2. **Tríplice Coroa**: vence o jogo quem conquistar **3 títulos** primeiro.

> 💡 Digite **`0`** em qualquer entrada (ou pressione `Ctrl+C`) para encerrar a partida de forma limpa e visualizar o placar final.

---

## 📜 Regras da Batalha

- **Sorteio**: a cada batalha, 4 clubes distintos são sorteados sem repetição — **2 cartas para você** e **2 cartas para a máquina**.
- **Revelação**: primeiro é exibida a letra inicial de cada carta sorteada; pressione `Enter` para revelar a ficha completa.
- **7 Rodadas por batalha**: os atributos são disputados em sequência:
  1. Mundial
  2. Libertadores
  3. Brasileirão A
  4. Copa do Brasil
  5. Estadual
  6. Rebaixamentos *(⚠️ regra invertida: **menor valor vence**)*
  7. Super Poder
- **Limite de usos por carta**: cada uma das suas 2 cartas pode ser usada no máximo **4 vezes** na mesma batalha, exigindo estratégia para administrar as rodadas.
- **IA da máquina**: a máquina também respeita o limite de 4 usos por carta, escolhendo sempre a carta disponível mais forte para o atributo da rodada (e sorteando aleatoriamente em caso de empate entre as duas).
- **Fim da batalha**: após as 7 rodadas, as cartas da máquina são reveladas lado a lado com as suas, o vencedor da batalha ganha **+1 título** e o placar geral é atualizado.

---

## ⚡ Cálculo do Super Poder

O atributo **Super Poder** é calculado automaticamente a partir do histórico de cada clube (com pontuação mínima `0`):

| Atributo        | Peso |
| --------------- | :--: |
| Mundial         | +10  |
| Libertadores    |  +8  |
| Brasileirão A   |  +5  |
| Copa do Brasil  |  +4  |
| Estadual        |  +1  |
| Rebaixamentos   |  -3  |

---

## 🚀 Como Executar

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/matheusmb1999/super-trunfo-futebol.git
   cd super-trunfo-futebol
   ```

2. **(Opcional, recomendado) Crie e ative um ambiente virtual:**

   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
     *(Se estiver usando Python via MSYS2, o script de ativação fica em `.\.venv\bin\Activate.ps1`.)*

   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute o jogo:**
   ```bash
   python main.py
   ```

---

## 🏟️ Base de Clubes (`clubes.csv`)

**14 clubes brasileiros** já estão cadastrados em `clubes.csv`.

Você pode adicionar ou editar clubes diretamente no arquivo `clubes.csv`, mantendo o cabeçalho e o mínimo de **4 clubes** cadastrados:

```csv
nome,mundial,libertadores,brasileirao,copa_brasil,estadual,rebaixamento
Grêmio,1,3,2,5,44,3
```

---

## 📁 Estrutura do Projeto

```text
super-trunfo-futebol/
├── main.py            # Interface no terminal (rich), menus, revelação e loop principal
├── engine.py          # Regras da batalha, sorteio, limite de usos, IA da máquina e placar
├── models.py          # Dataclasses (Clube, Atributo), constantes, cálculo de Super Poder e exceções
├── dados.py           # Leitura e validação essencial da base de clubes em CSV
├── clubes.csv         # Base de dados dos clubes e seus títulos
├── requirements.txt   # Dependências do projeto
├── screenshots/       # Imagens de prévia do jogo no terminal
└── README.md          # Documentação do projeto
```

---

## 🛠️ Tecnologias Utilizadas

- **Python 3** (`dataclasses`, `csv`, `pathlib`, `random`)
- **[Rich](https://github.com/Textualize/rich)** — estilização, tabelas em grade e controle de terminal
