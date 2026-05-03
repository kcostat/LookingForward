# APC40 mkII → Logic Pro — Guia de Configuração

## 1. Ativar o APC40 no Logic

1. Logic Pro → **Preferências** → **MIDI**
2. Clica em **Entradas MIDI** → ativa **APC40 mkII**
3. Vai em **Logic Pro → Configurações de Controlador** → **Novo**

---

## 2. Configurar via Logic Controller Assignments

Vai em **Logic Pro → Configurações → Atribuições de Controlador** (ou Cmd+L)

### TRANSPORTE
| Botão APC40 | Note/CC | Função Logic |
|---|---|---|
| PLAY | Note 91 | Play |
| STOP | Note 92 | Stop |
| REC | Note 93 | Record |
| SHIFT+PLAY | Note 94 | Cycle/Loop |

### VOLUME (Faders verticais)
| Fader | CC | Canal MIDI | Função |
|---|---|---|---|
| Fader 1 | CC 7 | Ch 1 | Volume Faixa 1 |
| Fader 2 | CC 7 | Ch 2 | Volume Faixa 2 |
| Fader 3 | CC 7 | Ch 3 | Volume Faixa 3 |
| Fader 4 | CC 7 | Ch 4 | Volume Faixa 4 |
| Fader 5 | CC 7 | Ch 5 | Volume Faixa 5 |
| Fader 6 | CC 7 | Ch 6 | Volume Faixa 6 |
| Fader 7 | CC 7 | Ch 7 | Volume Faixa 7 |
| Fader 8 | CC 7 | Ch 8 | Volume Faixa 8 |
| Master Fader | CC 14 | Ch 1 | Volume Master |

### KNOBS (linha de cima)
| Knob | CC | Função |
|---|---|---|
| Knob 1 | CC 16 | Send A Faixa 1 |
| Knob 2 | CC 17 | Send A Faixa 2 |
| Knob 3 | CC 18 | Send A Faixa 3 |
| Knob 4 | CC 19 | Send A Faixa 4 |
| Knob 5 | CC 20 | Send A Faixa 5 |
| Knob 6 | CC 21 | Send A Faixa 6 |
| Knob 7 | CC 22 | Send A Faixa 7 |
| Knob 8 | CC 23 | Send A Faixa 8 |

### MUTE / SOLO
| Botão | Note | Função |
|---|---|---|
| Mute 1 | Note 49 | Mute Faixa 1 |
| Mute 2 | Note 50 | Mute Faixa 2 |
| Mute 3 | Note 51 | Mute Faixa 3 |
| Mute 4 | Note 52 | Mute Faixa 4 |
| Mute 5 | Note 53 | Mute Faixa 5 |
| Mute 6 | Note 54 | Mute Faixa 6 |
| Mute 7 | Note 55 | Mute Faixa 7 |
| Mute 8 | Note 56 | Mute Faixa 8 |
| Solo 1 | Note 57 | Solo Faixa 1 |
| Solo 2 | Note 58 | Solo Faixa 2 |
| Solo 3 | Note 59 | Solo Faixa 3 |
| Solo 4 | Note 60 | Solo Faixa 4 |
| Solo 5 | Note 61 | Solo Faixa 5 |
| Solo 6 | Note 62 | Solo Faixa 6 |
| Solo 7 | Note 63 | Solo Faixa 7 |
| Solo 8 | Note 64 | Solo Faixa 8 |

### RECORD ARM (por canal)
| Botão | Note | Canal | Função Logic |
|---|---|---|---|
| Rec Arm 1 | Note 0 | Ch 1 | Armar gravação Faixa 1 |
| Rec Arm 2 | Note 1 | Ch 1 | Armar gravação Faixa 2 |
| Rec Arm 3 | Note 2 | Ch 1 | Armar gravação Faixa 3 |
| Rec Arm 4 | Note 3 | Ch 1 | Armar gravação Faixa 4 |
| Rec Arm 5 | Note 4 | Ch 1 | Armar gravação Faixa 5 |
| Rec Arm 6 | Note 5 | Ch 1 | Armar gravação Faixa 6 |
| Rec Arm 7 | Note 6 | Ch 1 | Armar gravação Faixa 7 |
| Rec Arm 8 | Note 7 | Ch 1 | Armar gravação Faixa 8 |

### SOLO / CUE
| Botão | Note | Função Logic |
|---|---|---|
| Solo 1 | Note 57 | Solo Faixa 1 |
| Solo 2 | Note 58 | Solo Faixa 2 |
| Solo 3 | Note 59 | Solo Faixa 3 |
| Solo 4 | Note 60 | Solo Faixa 4 |
| Solo 5 | Note 61 | Solo Faixa 5 |
| Solo 6 | Note 62 | Solo Faixa 6 |
| Solo 7 | Note 63 | Solo Faixa 7 |
| Solo 8 | Note 64 | Solo Faixa 8 |
| SOLO/CUE toggle | Note 69 | Alterna Solo ↔ Cue |

### AUTOMATION
| Botão | Note | Função Logic |
|---|---|---|
| AUTO ARM | Note 74 | Automation Write (grava automação) |
| AUTO READ | Note 75 | Automation Read (reproduz automação) |
| AUTO OFF | Note 76 | Automation Off (desativa automação) |
| AUTO TRIM | Note 77 | Automation Trim |
| AUTOMATION ENABLE | Note 78 | Liga/desliga automação global |

### SELECT (por canal)
| Botão | Note | Função Logic |
|---|---|---|
| Select 1 | Note 17 | Seleciona Faixa 1 |
| Select 2 | Note 18 | Seleciona Faixa 2 |
| Select 3 | Note 19 | Seleciona Faixa 3 |
| Select 4 | Note 20 | Seleciona Faixa 4 |
| Select 5 | Note 21 | Seleciona Faixa 5 |
| Select 6 | Note 22 | Seleciona Faixa 6 |
| Select 7 | Note 23 | Seleciona Faixa 7 |
| Select 8 | Note 24 | Seleciona Faixa 8 |

### ACTIVATOR / MUTE (por canal)
| Botão | Note | Função Logic |
|---|---|---|
| Activator 1 | Note 49 | Mute/Unmute Faixa 1 |
| Activator 2 | Note 50 | Mute/Unmute Faixa 2 |
| Activator 3 | Note 51 | Mute/Unmute Faixa 3 |
| Activator 4 | Note 52 | Mute/Unmute Faixa 4 |
| Activator 5 | Note 53 | Mute/Unmute Faixa 5 |
| Activator 6 | Note 54 | Mute/Unmute Faixa 6 |
| Activator 7 | Note 55 | Mute/Unmute Faixa 7 |
| Activator 8 | Note 56 | Mute/Unmute Faixa 8 |

### BANK / NAVEGAÇÃO
| Botão | Note | Função Logic |
|---|---|---|
| BANK LEFT | Note 98 | Scroll faixas ← |
| BANK RIGHT | Note 99 | Scroll faixas → |
| BANK UP | Note 100 | Scroll faixas ↑ |
| BANK DOWN | Note 101 | Scroll faixas ↓ |

---

## 3. Como mapear no Logic (método rápido)

1. Abre **Cmd+L** (Controller Assignments)
2. Clica em **Learn Mode** (botão Aprender)
3. Clica no parâmetro no Logic (ex: fader de volume da faixa 1)
4. Move o fader 1 do APC40
5. O Logic detecta automaticamente
6. Repete para cada controle

---

## 4. Salvar como Environment

Depois de mapear tudo:
1. **Logic Pro → Arquivo → Salvar como Template**
2. Nome: "APC40 Template"
3. Toda vez que criar projeto novo, usa esse template
