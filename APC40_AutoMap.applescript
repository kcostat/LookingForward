-- APC40 Auto Mapper para Logic Pro
-- Mapeia automaticamente todos os controles principais

tell application "Logic Pro"
    activate
end tell
delay 1

tell application "System Events"
    tell process "Logic Pro"
        
        -- Abre Controller Assignments
        keystroke "l" using {command down}
        delay 2
        
        -- Fecha qualquer diálogo aberto
        try
            click button "Cancel" of window 1
            delay 0.5
        end try
        
    end tell
end tell

-- Informa o usuário e guia passo a passo
set mapeamentos to {"Play → aperte PLAY no APC40", "Stop → aperte STOP no APC40", "Record → aperte REC no APC40", "Metrônomo → aperte METRONOME no APC40", "Volume Faixa 1 → mova Fader 1 do APC40", "Volume Faixa 2 → mova Fader 2 do APC40", "Volume Faixa 3 → mova Fader 3 do APC40", "Volume Faixa 4 → mova Fader 4 do APC40", "Volume Faixa 5 → mova Fader 5 do APC40", "Volume Faixa 6 → mova Fader 6 do APC40", "Volume Faixa 7 → mova Fader 7 do APC40", "Volume Faixa 8 → mova Fader 8 do APC40", "Master Volume → mova Master Fader do APC40"}

set acoes to {"Clique em PLAY na barra de transporte", "Clique em STOP na barra de transporte", "Clique em RECORD na barra de transporte", "Clique no ícone do METRÔNOMO", "Clique no fader de volume da Faixa 1", "Clique no fader de volume da Faixa 2", "Clique no fader de volume da Faixa 3", "Clique no fader de volume da Faixa 4", "Clique no fader de volume da Faixa 5", "Clique no fader de volume da Faixa 6", "Clique no fader de volume da Faixa 7", "Clique no fader de volume da Faixa 8", "Clique no Master Fader"}

set total to count of mapeamentos

repeat with i from 1 to total
    set acao to item i of acoes
    set mapeamento to item i of mapeamentos
    
    -- Ativa Learn Mode
    tell application "System Events"
        tell process "Logic Pro"
            try
                -- Tenta clicar no botão Learn
                set btns to every button of window 1
                repeat with btn in btns
                    if name of btn contains "Learn" then
                        click btn
                        exit repeat
                    end if
                end repeat
            end try
        end tell
    end tell
    
    -- Instrui o usuário
    set resposta to button returned of (display dialog "PASSO " & i & " de " & total & "

1. NO LOGIC: " & acao & "
2. NO APC40: " & mapeamento & "

Se aparecer 'Reassign', clique nele." buttons {"Reassign feito / Próximo", "Pular", "Cancelar"} default button "Reassign feito / Próximo" with title "APC40 Mapper — " & i & "/" & total)
    
    if resposta is "Cancelar" then
        exit repeat
    end if
    
    delay 0.3
end repeat

-- Salva
display dialog "✅ Mapeamento concluído!

Agora salve como Template:
Arquivo → Salvar como Template → 'APC40 Drum Kit'" buttons {"OK"} default button "OK"
