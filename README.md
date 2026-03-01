<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>El Ahorcado</title>
    <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700;900&family=Crimson+Text:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/mammoth/1.7.0/mammoth.browser.min.js"></script>
    <style>
        :root {
            --bg: #0d0d0f;
            --surface: #16161a;
            --surface2: #1e1e24;
            --border: #2a2a35;
            --accent: #c9a84c;
            --accent2: #e8c97a;
            --danger: #c0392b;
            --success: #27ae60;
            --text: #e8e8e0;
            --text-muted: #888880;
            --rope: #8B6914;
            --wood: #5C3A1E;
            --wood-light: #7A4E2D;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            background: var(--bg);
            color: var(--text);
            font-family: 'Crimson Text', Georgia, serif;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 1rem;
            background-image:
                radial-gradient(ellipse at 20% 50%, rgba(201,168,76,0.04) 0%, transparent 60%),
                radial-gradient(ellipse at 80% 20%, rgba(192,57,43,0.04) 0%, transparent 50%);
        }

        #game-container {
            width: 100%;
            max-width: 680px;
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 4px;
            padding: 2rem;
            position: relative;
            box-shadow: 0 0 60px rgba(0,0,0,0.8), inset 0 1px 0 rgba(255,255,255,0.05);
        }

        #game-container::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, transparent, var(--accent), transparent);
        }

        h1 {
            font-family: 'Cinzel', serif;
            font-size: clamp(1.6rem, 5vw, 2.4rem);
            font-weight: 900;
            letter-spacing: 0.15em;
            text-transform: uppercase;
            color: var(--accent);
            text-align: center;
            margin-bottom: 0.2rem;
            text-shadow: 0 0 40px rgba(201,168,76,0.3);
        }

        .subtitle {
            text-align: center;
            color: var(--text-muted);
            font-style: italic;
            font-size: 1rem;
            margin-bottom: 2rem;
            letter-spacing: 0.05em;
        }

        /* FILE UPLOAD */
        #file-upload-section p {
            color: var(--text-muted);
            margin-bottom: 1.2rem;
            text-align: center;
            font-size: 1.1rem;
            line-height: 1.6;
        }

        .file-drop-zone {
            border: 1px dashed var(--border);
            border-radius: 4px;
            padding: 2.5rem;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            background: var(--surface2);
            position: relative;
            overflow: hidden;
        }

        .file-drop-zone:hover, .file-drop-zone.dragover {
            border-color: var(--accent);
            background: rgba(201,168,76,0.05);
        }

        .file-drop-zone .icon {
            font-size: 3rem;
            display: block;
            margin-bottom: 0.8rem;
            opacity: 0.5;
            transition: opacity 0.3s;
        }

        .file-drop-zone:hover .icon { opacity: 0.9; }

        .file-drop-zone span.label {
            color: var(--accent);
            font-family: 'Cinzel', serif;
            font-size: 0.9rem;
            letter-spacing: 0.1em;
        }

        .file-drop-zone p {
            color: var(--text-muted);
            font-size: 0.9rem;
            margin-top: 0.4rem;
            margin-bottom: 0 !important;
        }

        #word-file { display: none; }

        #file-status {
            margin-top: 0.8rem;
            color: var(--danger);
            font-size: 0.9rem;
            text-align: center;
            min-height: 1.4rem;
        }

        /* NUMBER SELECTION */
        #word-number-selection-section {
            text-align: center;
        }

        #word-number-selection-section h2 {
            font-family: 'Cinzel', serif;
            color: var(--accent);
            font-size: 1.4rem;
            letter-spacing: 0.1em;
            margin-bottom: 0.6rem;
        }

        #word-count-display {
            color: var(--text-muted);
            margin-bottom: 1.5rem;
            font-style: italic;
        }

        .number-input-wrapper {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 1rem;
            margin-bottom: 1.5rem;
        }

        #word-number-input {
            background: var(--surface2);
            border: 1px solid var(--border);
            color: var(--text);
            font-family: 'Cinzel', serif;
            font-size: 1.8rem;
            text-align: center;
            width: 100px;
            padding: 0.6rem;
            border-radius: 4px;
            transition: border-color 0.3s;
        }

        #word-number-input:focus {
            outline: none;
            border-color: var(--accent);
            box-shadow: 0 0 0 2px rgba(201,168,76,0.15);
        }

        #number-selection-status {
            color: var(--danger);
            font-size: 0.9rem;
            min-height: 1.4rem;
            margin-bottom: 0.8rem;
        }

        /* BUTTONS */
        .btn {
            font-family: 'Cinzel', serif;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            font-size: 0.8rem;
            padding: 0.75rem 1.8rem;
            border: none;
            border-radius: 2px;
            cursor: pointer;
            transition: all 0.2s;
            position: relative;
            overflow: hidden;
        }

        .btn::after {
            content: '';
            position: absolute;
            inset: 0;
            background: rgba(255,255,255,0);
            transition: background 0.2s;
        }

        .btn:hover::after { background: rgba(255,255,255,0.08); }
        .btn:active { transform: scale(0.98); }

        .btn-primary {
            background: var(--accent);
            color: #0d0d0f;
            font-weight: 700;
        }

        .btn-secondary {
            background: var(--surface2);
            color: var(--text-muted);
            border: 1px solid var(--border);
        }

        .btn-group {
            display: flex;
            gap: 0.8rem;
            justify-content: center;
            flex-wrap: wrap;
        }

        /* GAME SECTION */
        #game-section { text-align: center; }

        /* HANGMAN SVG */
        #hangman-container {
            position: relative;
            margin: 0 auto 1rem;
            width: 200px;
        }

        .hangman-svg {
            display: block;
            margin: 0 auto;
        }

        .gallows { stroke: var(--wood); stroke-width: 5; fill: none; stroke-linecap: round; }
        .rope { stroke: var(--rope); stroke-width: 3; fill: none; }
        .tree-trunk { stroke: var(--wood); stroke-width: 7; fill: none; stroke-linecap: round; }
        .leaves { fill: #1a3a20; stroke: #2a5a30; stroke-width: 1; }
        .hangman-part {
            stroke: var(--text);
            stroke-width: 3;
            fill: none;
            stroke-linecap: round;
            visibility: hidden;
            transition: visibility 0s;
        }
        #head { fill: var(--surface); stroke: var(--text); }
        .face-feature { stroke: var(--bg); stroke-width: 2; fill: none; visibility: hidden; }
        .x-eye { stroke: var(--danger); stroke-width: 2.5; visibility: hidden; }

        /* Wrong shake animation */
        @keyframes shake {
            0%,100% { transform: translateX(0); }
            20% { transform: translateX(-6px); }
            40% { transform: translateX(6px); }
            60% { transform: translateX(-4px); }
            80% { transform: translateX(4px); }
        }
        .shake { animation: shake 0.4s ease; }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .fade-in { animation: fadeIn 0.4s ease-out forwards; }

        /* ATTEMPTS COUNTER */
        #attempts-display {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 1rem;
        }

        .attempt-dot {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: var(--success);
            transition: background 0.3s, transform 0.3s;
        }

        .attempt-dot.used {
            background: var(--danger);
            transform: scale(0.8);
        }

        /* WORD DISPLAY */
        #word-display {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 4px 8px;
            margin: 1.2rem auto;
            min-height: 60px;
            align-items: flex-end;
            max-width: 560px;
        }

        .letter-slot {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 32px;
            height: 44px;
            font-family: 'Cinzel', serif;
            font-size: 1.4rem;
            font-weight: 700;
            color: var(--accent2);
            border-bottom: 2px solid var(--border);
            position: relative;
            transition: border-color 0.3s;
        }

        .letter-slot.revealed {
            border-bottom-color: var(--accent);
        }

        .letter-slot.revealed span {
            animation: letterReveal 0.3s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
        }

        @keyframes letterReveal {
            from { opacity: 0; transform: translateY(-8px) scale(0.8); }
            to { opacity: 1; transform: translateY(0) scale(1); }
        }

        /* WORD INFO */
        #word-info {
            color: var(--text-muted);
            font-style: italic;
            font-size: 0.95rem;
            margin-bottom: 0.5rem;
        }

        /* KEYBOARD */
        #keyboard {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 5px;
            max-width: 520px;
            margin: 1rem auto 0;
        }

        .key-btn {
            width: 38px;
            height: 38px;
            background: var(--surface2);
            border: 1px solid var(--border);
            color: var(--text);
            font-family: 'Cinzel', serif;
            font-size: 0.85rem;
            font-weight: 700;
            cursor: pointer;
            border-radius: 3px;
            transition: all 0.15s;
            position: relative;
            overflow: hidden;
        }

        .key-btn:hover:not(:disabled) {
            border-color: var(--accent);
            color: var(--accent);
            background: rgba(201,168,76,0.08);
        }

        .key-btn:disabled { cursor: not-allowed; }

        .key-btn.correct {
            background: rgba(39,174,96,0.2);
            border-color: var(--success);
            color: var(--success);
        }

        .key-btn.wrong {
            background: rgba(192,57,43,0.2);
            border-color: var(--danger);
            color: var(--danger);
            opacity: 0.5;
        }

        @keyframes keyPop {
            0% { transform: scale(1); }
            50% { transform: scale(0.85); }
            100% { transform: scale(1); }
        }
        .key-pop { animation: keyPop 0.2s ease; }

        /* GAME OVER */
        #game-over-message {
            font-family: 'Cinzel', serif;
            font-size: 1.3rem;
            letter-spacing: 0.08em;
            min-height: 2rem;
            margin: 1rem 0 0.5rem;
        }

        .win-msg { color: var(--success); }
        .lose-msg { color: var(--danger); }

        /* KEYBOARD HINT */
        #keyboard-hint {
            color: var(--text-muted);
            font-size: 0.8rem;
            text-align: center;
            margin-top: 0.6rem;
            opacity: 0.6;
        }

        /* HIDDEN */
        .hidden { display: none !important; }

        /* RESPONSIVE */
        @media (max-width: 480px) {
            #game-container { padding: 1.2rem; }
            .key-btn { width: 32px; height: 32px; font-size: 0.75rem; }
            .letter-slot { width: 26px; font-size: 1.1rem; }
        }
    </style>
</head>
<body>

<div id="game-container">
    <h1>El Ahorcado</h1>
    <p class="subtitle">Un juego de palabras y destino</p>

    <!-- FILE UPLOAD -->
    <div id="file-upload-section">
        <p>Carga un archivo Word (.docx) con tu lista de palabras para comenzar la partida.</p>
        <label class="file-drop-zone" id="drop-zone" for="word-file">
            <span class="icon">📜</span>
            <span class="label">Seleccionar archivo</span>
            <p>o arrastra aquí tu archivo .docx</p>
            <input type="file" id="word-file" accept=".docx" />
        </label>
        <p id="file-status"></p>
    </div>

    <!-- NUMBER SELECTION -->
    <div id="word-number-selection-section" class="hidden fade-in">
        <h2>Elige tu Destino</h2>
        <p id="word-count-display"></p>
        <div class="number-input-wrapper">
            <input type="number" id="word-number-input" min="1" placeholder="Nº" />
        </div>
        <p id="number-selection-status"></p>
        <div class="btn-group">
            <button id="start-game-number-btn" class="btn btn-primary">Comenzar</button>
            <button id="cancel-number-selection-btn" class="btn btn-secondary">Volver</button>
        </div>
    </div>

    <!-- GAME -->
    <div id="game-section" class="hidden fade-in">

        <!-- Hangman SVG -->
        <svg class="hangman-svg" height="220" width="200" viewBox="0 0 200 220">
            <!-- Ground -->
            <line x1="10" y1="210" x2="190" y2="210" class="gallows"/>
            <!-- Leaves -->
            <ellipse cx="155" cy="40" rx="28" ry="22" class="leaves"/>
            <ellipse cx="70" cy="72" rx="22" ry="16" class="leaves"/>
            <!-- Trunk -->
            <path d="M 78 210 C 70 160, 88 130, 78 45" class="tree-trunk"/>
            <!-- Branch to rope -->
            <path d="M 78 48 Q 88 18, 155 18" class="tree-trunk"/>
            <!-- Left branch -->
            <path d="M 78 75 C 60 65, 52 55, 50 38" class="tree-trunk"/>
            <!-- Rope -->
            <line x1="155" y1="18" x2="155" y2="48" class="rope"/>
            <!-- Body parts -->
            <circle cx="155" cy="68" r="20" class="hangman-part" id="head"/>
            <!-- X Eyes (shown on loss) -->
            <line x1="148" y1="63" x2="153" y2="68" class="x-eye" id="eye-l1"/>
            <line x1="153" y1="63" x2="148" y2="68" class="x-eye" id="eye-l2"/>
            <line x1="157" y1="63" x2="162" y2="68" class="x-eye" id="eye-r1"/>
            <line x1="162" y1="63" x2="157" y2="68" class="x-eye" id="eye-r2"/>
            <path d="M 149 74 Q 155 71, 161 74" class="face-feature" id="mouth-sad" style="transform-origin:155px 73px; transform:rotate(180deg)"/>
            <!-- Body -->
            <line x1="155" y1="88" x2="155" y2="148" class="hangman-part" id="body"/>
            <line x1="155" y1="108" x2="128" y2="128" class="hangman-part" id="left-arm"/>
            <line x1="155" y1="108" x2="182" y2="128" class="hangman-part" id="right-arm"/>
            <line x1="155" y1="148" x2="128" y2="178" class="hangman-part" id="left-leg"/>
            <line x1="155" y1="148" x2="182" y2="178" class="hangman-part" id="right-leg"/>
        </svg>

        <!-- Attempts -->
        <div id="attempts-display"></div>

        <!-- Word info -->
        <div id="word-info"></div>

        <!-- Word display -->
        <div id="word-display"></div>

        <!-- Keyboard -->
        <div id="keyboard"></div>
        <p id="keyboard-hint">También puedes usar el teclado físico</p>

        <!-- Game Over -->
        <div id="game-over-message"></div>
        <div class="btn-group" style="margin-top:0.8rem">
            <button id="play-again-btn" class="btn btn-primary hidden">Jugar de Nuevo</button>
            <button id="change-word-btn" class="btn btn-secondary hidden">Otra Palabra</button>
        </div>
    </div>
</div>

<script>
    // --- DOM ---
    const fileUploadSection = document.getElementById('file-upload-section');
    const wordNumberSelectionSection = document.getElementById('word-number-selection-section');
    const gameSection = document.getElementById('game-section');
    const fileInput = document.getElementById('word-file');
    const dropZone = document.getElementById('drop-zone');
    const fileStatus = document.getElementById('file-status');
    const wordCountDisplay = document.getElementById('word-count-display');
    const wordNumberInput = document.getElementById('word-number-input');
    const startGameNumberBtn = document.getElementById('start-game-number-btn');
    const cancelNumberSelectionBtn = document.getElementById('cancel-number-selection-btn');
    const numberSelectionStatus = document.getElementById('number-selection-status');
    const wordDisplay = document.getElementById('word-display');
    const keyboardDiv = document.getElementById('keyboard');
    const gameOverMessage = document.getElementById('game-over-message');
    const playAgainBtn = document.getElementById('play-again-btn');
    const changeWordBtn = document.getElementById('change-word-btn');
    const attemptsDisplay = document.getElementById('attempts-display');
    const wordInfo = document.getElementById('word-info');

    // --- State ---
    let wordList = [];
    let selectedWord = '';
    let correctLetters = [];
    let wrongGuesses = 0;
    let gameActive = false;
    const MAX_WRONG = 6;
    const hangmanParts = ['head', 'body', 'left-arm', 'right-arm', 'left-leg', 'right-leg'];

    // --- Events ---
    fileInput.addEventListener('change', e => handleFile(e.target.files[0]));
    startGameNumberBtn.addEventListener('click', handleNumberSelection);
    cancelNumberSelectionBtn.addEventListener('click', showFileUpload);
    playAgainBtn.addEventListener('click', () => startGame(selectedWord));
    changeWordBtn.addEventListener('click', showWordNumberSelection);
    wordNumberInput.addEventListener('keydown', e => { if (e.key === 'Enter') handleNumberSelection(); });

    // Drag & Drop
    dropZone.addEventListener('dragover', e => { e.preventDefault(); dropZone.classList.add('dragover'); });
    dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));
    dropZone.addEventListener('drop', e => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        const file = e.dataTransfer.files[0];
        if (file) handleFile(file);
    });

    // Physical keyboard
    document.addEventListener('keydown', e => {
        if (!gameActive) return;
        const key = e.key.toUpperCase();
        if (/^[A-ZÑÁÉÍÓÚ]$/.test(key)) {
            const btn = [...keyboardDiv.querySelectorAll('.key-btn')].find(b => b.textContent === key);
            if (btn && !btn.disabled) btn.click();
        }
    });

    function handleFile(file) {
        if (!file) return;
        if (!file.name.endsWith('.docx')) {
            fileStatus.textContent = 'Por favor, sube un archivo .docx válido.';
            return;
        }
        fileStatus.textContent = 'Leyendo archivo...';
        const reader = new FileReader();
        reader.onload = e => {
            mammoth.extractRawText({ arrayBuffer: e.target.result })
                .then(result => processText(result.value))
                .catch(() => { fileStatus.textContent = 'No se pudo leer el archivo.'; });
        };
        reader.readAsArrayBuffer(file);
    }

    function processText(text) {
        if (!text?.trim()) { fileStatus.textContent = 'El archivo está vacío.'; return; }
        wordList = text
            .toUpperCase()
            .split(/[\s,.;:!?¡¿"'"()\-_\n\r]+/)
            .map(w => w.trim().replace(/[^A-ZÑÁÉÍÓÚÜ]/g, ''))
            .filter(w => w.length > 2);

        if (!wordList.length) { fileStatus.textContent = 'No se encontraron palabras válidas.'; return; }
        showWordNumberSelection();
    }

    function showWordNumberSelection() {
        fileUploadSection.classList.add('hidden');
        gameSection.classList.add('hidden');
        wordNumberSelectionSection.classList.remove('hidden');
        wordNumberSelectionSection.classList.add('fade-in');
        wordCountDisplay.textContent = `${wordList.length} palabras disponibles. Elige un número entre 1 y ${wordList.length}.`;
        wordNumberInput.max = wordList.length;
        wordNumberInput.value = '';
        numberSelectionStatus.textContent = '';
        gameActive = false;
        wordNumberInput.focus();
    }

    function handleNumberSelection() {
        const n = parseInt(wordNumberInput.value, 10);
        if (isNaN(n) || n < 1 || n > wordList.length) {
            numberSelectionStatus.textContent = `Número inválido. Debe estar entre 1 y ${wordList.length}.`;
            wordNumberInput.classList.add('shake');
            setTimeout(() => wordNumberInput.classList.remove('shake'), 400);
            return;
        }
        selectedWord = wordList[n - 1];
        startGame(selectedWord);
    }

    function startGame(word) {
        selectedWord = word;
        wrongGuesses = 0;
        correctLetters = [];
        gameActive = true;

        // Reset UI
        gameOverMessage.textContent = '';
        gameOverMessage.className = '';
        playAgainBtn.classList.add('hidden');
        changeWordBtn.classList.add('hidden');

        // Reset hangman parts
        hangmanParts.forEach(id => {
            const el = document.getElementById(id);
            el.style.visibility = 'hidden';
        });
        ['eye-l1','eye-l2','eye-r1','eye-r2','mouth-sad'].forEach(id => {
            document.getElementById(id).style.visibility = 'hidden';
        });

        wordNumberSelectionSection.classList.add('hidden');
        gameSection.classList.remove('hidden');
        gameSection.classList.add('fade-in');

        // Word info
        wordInfo.textContent = `Palabra de ${selectedWord.length} letra${selectedWord.length !== 1 ? 's' : ''}`;

        buildAttemptsDots();
        displayWord();
        buildKeyboard();
    }

    function buildAttemptsDots() {
        attemptsDisplay.innerHTML = '';
        for (let i = 0; i < MAX_WRONG; i++) {
            const dot = document.createElement('div');
            dot.className = 'attempt-dot';
            dot.id = `dot-${i}`;
            attemptsDisplay.appendChild(dot);
        }
    }

    function displayWord() {
        wordDisplay.innerHTML = selectedWord.split('').map((letter, i) => {
            const revealed = correctLetters.includes(letter);
            return `<div class="letter-slot ${revealed ? 'revealed' : ''}" id="slot-${i}">
                ${revealed ? `<span>${letter}</span>` : ''}
            </div>`;
        }).join('');
    }

    function buildKeyboard() {
        keyboardDiv.innerHTML = '';
        'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'.split('').forEach(letter => {
            const btn = document.createElement('button');
            btn.textContent = letter;
            btn.className = 'key-btn';
            btn.addEventListener('click', () => guessLetter(letter, btn));
            keyboardDiv.appendChild(btn);
        });
    }

    function guessLetter(letter, btn) {
        if (!gameActive || btn.disabled) return;
        btn.disabled = true;
        btn.classList.add('key-pop');
        setTimeout(() => btn.classList.remove('key-pop'), 200);

        if (selectedWord.includes(letter)) {
            correctLetters.push(letter);
            btn.classList.add('correct');
            displayWord();
            if (isWordComplete()) endGame(true);
        } else {
            wrongGuesses++;
            btn.classList.add('wrong');
            revealHangmanPart(wrongGuesses - 1);
            updateDots();
            // Shake container
            const container = document.getElementById('hangman-container') || gameSection;
            container.classList.add('shake');
            setTimeout(() => container.classList.remove('shake'), 400);
            if (wrongGuesses >= MAX_WRONG) endGame(false);
        }
    }

    function revealHangmanPart(idx) {
        const partId = hangmanParts[idx];
        if (partId) document.getElementById(partId).style.visibility = 'visible';
    }

    function updateDots() {
        for (let i = 0; i < wrongGuesses; i++) {
            const dot = document.getElementById(`dot-${i}`);
            if (dot) dot.classList.add('used');
        }
    }

    function isWordComplete() {
        return selectedWord.split('').every(l => correctLetters.includes(l));
    }

    function endGame(isWin) {
        gameActive = false;
        keyboardDiv.querySelectorAll('.key-btn').forEach(b => b.disabled = true);

        if (isWin) {
            gameOverMessage.textContent = '¡Victoria! Has sobrevivido.';
            gameOverMessage.className = 'win-msg';
        } else {
            // Reveal all letters
            correctLetters = selectedWord.split('');
            displayWord();
            // Show X eyes and sad mouth
            ['eye-l1','eye-l2','eye-r1','eye-r2','mouth-sad'].forEach(id => {
                document.getElementById(id).style.visibility = 'visible';
            });
            gameOverMessage.innerHTML = `¡Perdiste! La palabra era: <strong>${selectedWord}</strong>`;
            gameOverMessage.className = 'lose-msg';
        }

        playAgainBtn.classList.remove('hidden');
        changeWordBtn.classList.remove('hidden');
    }

    function showFileUpload() {
        wordNumberSelectionSection.classList.add('hidden');
        gameSection.classList.add('hidden');
        fileUploadSection.classList.remove('hidden');
        fileStatus.textContent = '';
        fileInput.value = '';
        wordList = [];
        selectedWord = '';
        gameActive = false;
    }
</script>
</body>
</html>
