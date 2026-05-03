-- APC40 mkII → Logic Pro Auto Mapper
-- Executa com: osascript ~/Desktop/APC40_Logic_Map.applescript

tell application "Logic Pro"
    activate
end tell

delay 1

tell application "System Events"
    tell process "Logic Pro"
        
        -- Abre Controller Assignments (Cmd+L)
        keystroke "l" using {command down}
        delay 1
        
        -- Ativa Learn Mode
        -- Clica no botão "Learn Mode" na janela
        try
            click button "Learn Mode" of window "Controller Assignments"
        end try
        delay 0.5
        
    end tell
end tell

display dialog "APC40 Setup iniciado!

Agora faça assim para cada controle:
1. Clique no parâmetro no Logic (ex: Volume da Faixa 1)
2. Mova o controle correspondente no APC40
3. O Logic vai detectar automaticamente

Controles para mapear:
• Faders 1-8 → Volume das faixas 1-8
• Master Fader → Volume Master  
• Knobs 1-8 → Sends das faixas
• Botões Mute 1-8 → Mute das faixas
• Botões Solo 1-8 → Solo das faixas
• PLAY/STOP/REC → Transporte

Quando terminar, salve como Template!" buttons {"OK"} default button "OK"
