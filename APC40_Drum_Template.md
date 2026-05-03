# APC40 mkII — TEMPLATE DRUM KIT

## Setup no Logic Pro

### 1. Criar o projeto
- **Arquivo → Novo**
- Adiciona **8 faixas de áudio** (para gravar/mixar)
- Adiciona **1 faixa Software Instrument** → **Drum Kit Designer**

### 2. Configurar a faixa de bateria
- Clica na faixa do Drum Kit Designer
- No Inspector (lado esquerdo): **Entrada MIDI → Canal 10**
- Isso faz os pads do APC40 tocarem a bateria

### 3. Mapear controles (Cmd+L)
1. **Cmd+L** → abre Controller Assignments
2. Clica em **Learn Mode**
3. Mapeia na ordem:

#### METRÔNOMO
- Clica no **ícone do metrônomo** (barra de transporte) → aperta **METRONOME** no APC40 (Note 90)

#### OITAVAS (só no modo teclado)
- Clica em **Transpose +12** no Logic → aperta **OCTAVE UP** no APC40 (Note 100)
- Clica em **Transpose -12** no Logic → aperta **OCTAVE DOWN** no APC40 (Note 101)

#### TRANSPORTE (primeiro, mais fácil)
- Clica em **Play** no Logic → aperta **PLAY** no APC40
- Clica em **Stop** no Logic → aperta **STOP** no APC40
- Clica em **Record** no Logic → aperta **REC** no APC40

#### VOLUME (8 faders)
- Clica no **fader de volume da Faixa 1** → move **Fader 1** do APC40
- Repete para faixas 2-8
- Clica no **Master Fader** → move **Master Fader** do APC40

#### MUTE (8 botões vermelhos)
- Clica no **M** (mute) da Faixa 1 → aperta **Activator 1** (botão vermelho) do APC40
- Repete para faixas 2-8

#### SOLO (8 botões amarelos)
- Clica no **S** (solo) da Faixa 1 → aperta **Solo 1** (botão amarelo) do APC40
- Repete para faixas 2-8

#### RECORD ARM (8 botões vermelhos de cima)
- Clica no **R** (rec arm) da Faixa 1 → aperta **Rec Arm 1** do APC40
- Repete para faixas 2-8

#### SELECT (8 botões azuis)
- Clica na **Faixa 1** para selecioná-la → aperta **Select 1** (botão azul) do APC40
- Repete para faixas 2-8

### 4. Salvar como Template
- **Arquivo → Salvar como Template**
- Nome: **"APC40 Drum Kit"**
- Marca: **Incluir configurações de controlador**

---

## Como usar

1. **Arquivo → Novo a partir de Template → APC40 Drum Kit**
2. Tudo já vem mapeado
3. Aperta **PLAY** no APC40 para tocar
4. Usa os **40 pads** para programar bateria
5. **Faders** controlam volume das 8 faixas

---

## Layout dos Pads (Grade 8x5)

```
LINHA 5 | Ride  | Ride2 | Bell  | Tamb  | Splash| Cowb  | Crash2| Vibra |
LINHA 4 | HiTom | Pedal | MidTom| HiHat | LowMid| HiMid | Crash | HiTom2|
LINHA 3 | Kick2 | Kick  | Stick | Snare | Clap  | Snare2| LowTom| HiHat2|
LINHA 2 | Perc1 | Perc2 | Perc3 | Perc4 | Perc5 | Perc6 | Perc7 | Perc8 |
LINHA 1 | C4    | D4    | E4    | F4    | G4    | A4    | B4    | C5    |
```

**Linha 3 = bateria principal** (Kick, Snare, HiHat)
**Linha 4 = toms e pratos**
**Linha 5 = percussões extras**
