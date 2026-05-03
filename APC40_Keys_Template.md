# APC40 mkII — TEMPLATE TECLADO CROMÁTICO

## Setup no Logic Pro

### 1. Criar o projeto
- **Arquivo → Novo**
- Adiciona **8 faixas de áudio** (para gravar/mixar)
- Adiciona **1 faixa Software Instrument** → escolhe o synth (ES2, Alchemy, Retro Synth)

### 2. Configurar a faixa de synth
- Clica na faixa do synth
- No Inspector: **Entrada MIDI → Canal 1** (ou "Todos os Canais")
- Os botões da grade do APC40 já tocam notas automaticamente

### 3. Mapear controles (Cmd+L)
Mesmos controles do template Drum Kit:
- Transporte (Play/Stop/Rec)
- **Metrônomo** → botão METRONOME do APC40 (Note 90)
- **Oitava +** → botão OCTAVE UP do APC40 (Note 100)
- **Oitava -** → botão OCTAVE DOWN do APC40 (Note 101)
- 8 Faders → Volume
- Mute, Solo, Rec Arm, Select por canal
- Knobs → Sends/EQ

### Como mudar oitava durante a performance
1. Aperta **OCTAVE UP** → toda a grade sobe uma oitava
2. Aperta **OCTAVE DOWN** → toda a grade desce uma oitava
3. O Logic mostra a oitava atual no display

**Exemplo prático:**
- Oitava padrão: Linha 1 = C3→G3
- Após OCTAVE UP: Linha 1 = C4→G4
- Após OCTAVE UP de novo: Linha 1 = C5→G5

Você pode subir/descer até 4 oitavas para cima ou baixo — total de 8 oitavas de alcance com os mesmos 40 botões!

### 4. Salvar como Template
- **Arquivo → Salvar como Template**
- Nome: **"APC40 Teclado"**

---

## Layout do Teclado (Grade 8x5 = 40 notas)

```
LINHA 5 | C7  | C#7 | D7  | D#7 | E7  | F7  | F#7 | G7  |
LINHA 4 | C6  | C#6 | D6  | D#6 | E6  | F6  | F#6 | G6  |
LINHA 3 | C5  | C#5 | D5  | D#5 | E5  | F5  | F#5 | G5  |
LINHA 2 | C4  | C#4 | D4  | D#4 | E4  | F4  | F#4 | G4  |
LINHA 1 | C3  | C#3 | D3  | D#3 | E3  | F3  | F#3 | G3  |
```

**5 oitavas — C3 até G7**
**Notas MIDI: 48 (C3) até 103 (G7)**

### Dicas de uso
- **Linha 1** = notas graves (bass lines)
- **Linha 2-3** = região média (melodias, acordes)
- **Linha 4-5** = notas agudas (leads)
- Botões **pretos** (C#, D#, F#, G#, A#) ficam intercalados — pense como um teclado deitado

### Escalas sugeridas
Para tocar só notas "certas" sem errar:

**Escala de Dó Maior** (C, D, E, F, G, A, B):
- Notas MIDI: 48, 50, 52, 53, 55, 57, 59, 60...

**Pentatônica de Lá menor** (A, C, D, E, G):
- Notas MIDI: 45, 48, 50, 52, 55, 57...

**Blues** (A, C, D, D#, E, G):
- Notas MIDI: 45, 48, 50, 51, 52, 55...

---

## Knobs como modulação

Os 8 knobs do APC40 podem controlar:
- **Knob 1** → Cutoff do filtro
- **Knob 2** → Ressonância
- **Knob 3** → Attack
- **Knob 4** → Release
- **Knob 5-8** → Sends de reverb/delay

Mapeia via **Cmd+L → Learn Mode** no Logic.
