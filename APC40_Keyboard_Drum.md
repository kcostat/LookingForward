# APC40 mkII — Modo Teclado + Drum Kit no Logic Pro

## MODO 1 — DRUM KIT (Grade 8x5 = 40 pads)

Layout dos 40 botões como kit GM padrão:

```
LINHA 5 (topo)  | 51-Ride | 52-Ride2| 53-Bell | 54-Tamb | 55-Splash| 56-Cowb | 57-Crash2| 58-Vibra|
LINHA 4         | 43-HiTom| 44-Pedal | 45-MidTom| 46-HiHat| 47-LowMidTom| 48-HiMidTom| 49-Crash| 50-HiTom|
LINHA 3         | 35-Kick2| 36-Kick  | 37-Stick | 38-Snare| 39-Clap  | 40-Snare2| 41-LowTom| 42-HiHat|
LINHA 2         | 27-     | 28-      | 29-      | 30-     | 31-      | 32-      | 33-      | 34-     |
LINHA 1 (base)  | 60-C4   | 62-D4   | 64-E4   | 65-F4   | 67-G4   | 69-A4   | 71-B4   | 72-C5  |
```

### Notas MIDI por botão (ordem esquerda→direita, baixo→cima):

| Posição | Nota MIDI | Nome |
|---------|-----------|------|
| L1-B1 | 36 | Kick |
| L1-B2 | 38 | Snare |
| L1-B3 | 42 | Hi-Hat Fechado |
| L1-B4 | 46 | Hi-Hat Aberto |
| L1-B5 | 49 | Crash 1 |
| L1-B6 | 51 | Ride |
| L1-B7 | 41 | Tom Baixo |
| L1-B8 | 43 | Tom Médio |
| L2-B1 | 45 | Tom Alto |
| L2-B2 | 47 | Tom Médio-Alto |
| L2-B3 | 39 | Clap |
| L2-B4 | 37 | Rimshot |
| L2-B5 | 50 | Tom Alto 2 |
| L2-B6 | 52 | Ride Bell |
| L2-B7 | 55 | Splash |
| L2-B8 | 57 | Crash 2 |
| L3-B1 | 54 | Tamborim |
| L3-B2 | 56 | Cowbell |
| L3-B3 | 60 | C4 (percussão) |
| L3-B4 | 62 | D4 |
| L3-B5 | 64 | E4 |
| L3-B6 | 65 | F4 |
| L3-B7 | 67 | G4 |
| L3-B8 | 69 | A4 |

---

## MODO 2 — TECLADO CROMÁTICO (4 oitavas)

Layout dos 40 botões como teclado cromático:

```
OITAVA 4 (topo) | C6 | C#6| D6 | D#6| E6 | F6 | F#6| G6 |
OITAVA 3        | G#5| A5 | A#5| B5 | C5 | C#5| D5 | D#5|
OITAVA 2        | E5 | F5 | F#5| G5 | G#4| A4 | A#4| B4 |
OITAVA 1        | C4 | C#4| D4 | D#4| E4 | F4 | F#4| G4 |
OITAVA 0 (base) | C3 | C#3| D3 | D#3| E3 | F3 | F#3| G3 |
```

### Notas MIDI (esquerda→direita, baixo→cima):

| Linha | Notas MIDI |
|-------|-----------|
| Linha 1 (base) | 48, 49, 50, 51, 52, 53, 54, 55 |
| Linha 2 | 56, 57, 58, 59, 60, 61, 62, 63 |
| Linha 3 | 64, 65, 66, 67, 68, 69, 70, 71 |
| Linha 4 | 72, 73, 74, 75, 76, 77, 78, 79 |
| Linha 5 (topo) | 80, 81, 82, 83, 84, 85, 86, 87 |

**C3=48, C4=60, C5=72, C6=84**

---

## Como configurar no Logic Pro

### Para Drum Kit:
1. Cria faixa **Drummer** ou **Software Instrument** com **Drum Kit Designer**
2. No Logic: **Arquivo → Configurações de Controlador** (Cmd+L)
3. Mapeia cada botão da grade para a nota correspondente
4. Salva como **Patch** chamado "APC40 Drum Kit"

### Para Teclado:
1. Cria faixa **Software Instrument** (qualquer synth)
2. Os botões da grade do APC40 já mandam notas MIDI automaticamente
3. Não precisa mapear — o Logic recebe as notas direto
4. Ajusta a oitava com os botões **OCT UP/DOWN** do APC40

### Alternar entre modos no Logic:
- Cria dois **patches** diferentes no Logic
- **Patch 1**: "APC40 Drum" → aponta para Drum Kit Designer
- **Patch 2**: "APC40 Keys" → aponta para o synth que quiser
- Alterna entre eles com Cmd+↑/↓

---

## Dica: Usar os dois ao mesmo tempo

No Logic você pode ter:
- **Faixa 1** (Drum Kit) recebendo canal MIDI 10
- **Faixa 2** (Synth) recebendo canal MIDI 1

No APC40, configure o canal MIDI da grade:
- **Modo Drum**: canal 10
- **Modo Keys**: canal 1

Assim os dois ficam ativos simultaneamente!
