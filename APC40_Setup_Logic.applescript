-- APC40 mkII — Setup Drum Kit + Teclado no Logic Pro
-- Executa: osascript ~/Desktop/APC40_Setup_Logic.applescript

-- Verifica se Logic está aberto
tell application "Logic Pro"
    activate
end tell
delay 1

-- Abre o Environment (Cmd+0)
tell application "System Events"
    tell process "Logic Pro"
        keystroke "0" using {command down}
        delay 1
    end tell
end tell

set modoEscolhido to button returned of (display dialog "APC40 mkII — Escolha o modo:" buttons {"Drum Kit (Canal 10)", "Teclado Cromático (Canal 1)", "Os dois juntos"} default button "Os dois juntos")

if modoEscolhido is "Drum Kit (Canal 10)" then
    
    display dialog "MODO DRUM KIT configurado!

Grade do APC40 → Canal MIDI 10

Layout dos pads:
• Linha 1: Kick, Snare, HH Fechado, HH Aberto, Crash, Ride, Tom Baixo, Tom Médio
• Linha 2: Tom Alto, Tom M-Alto, Clap, Rimshot, Tom Alto 2, Ride Bell, Splash, Crash 2
• Linha 3-5: Percussões e notas extras

No Logic:
1. Cria faixa Software Instrument
2. Abre Drum Kit Designer
3. Define entrada MIDI como Canal 10
4. Pronto!" buttons {"OK"} default button "OK"

else if modoEscolhido is "Teclado Cromático (Canal 1)" then
    
    display dialog "MODO TECLADO configurado!

Grade do APC40 → Canal MIDI 1

Layout cromático (baixo→cima):
• Linha 1: C3 → G3
• Linha 2: C4 → G4  
• Linha 3: C5 → G5
• Linha 4: C6 → G6
• Linha 5: C7 → G7

No Logic:
1. Cria faixa Software Instrument
2. Escolhe qualquer synth (ES2, Alchemy, etc)
3. Define entrada MIDI como Canal 1
4. Toca!" buttons {"OK"} default button "OK"

else
    
    display dialog "MODO DUPLO configurado!

Faixa 1 (Drum Kit) → Canal MIDI 10
Faixa 2 (Synth/Keys) → Canal MIDI 1

No Logic:
1. Cria 2 faixas Software Instrument
2. Faixa 1: Drum Kit Designer → Canal 10
3. Faixa 2: Synth → Canal 1
4. Ambas ficam ativas ao mesmo tempo!

Dica: Use os botões MUTE do APC40
para silenciar um modo enquanto
toca no outro." buttons {"Abrir Logic"} default button "Abrir Logic"

    -- Abre Logic com foco
    tell application "Logic Pro"
        activate
    end tell
    
end if
