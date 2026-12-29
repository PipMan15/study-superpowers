# Step-by-step guides (Malay + English tech terms) for every task in the Study Pet plan.
# Each entry: {"what": str, "steps": [str | {"t": str, "cmd": str}]}

GUIDES = {
    "1.1": {
        "what": "Uji cepat (spike, bukan code produk): boleh tak PySide6 buat tetingkap pet — transparent, selalu atas, ada sprite + bubble soalan dengan 4 butang a–d. Timebox ~1 hari.",
        "steps": [
            "Buat branch dari branch kerja: `git checkout -b spike/pyside6`. Buat folder `spikes/pyside6/`.",
            "Buat venv: `python -m venv .venv`, aktifkan (`.venv\\Scripts\\activate`), kemudian `pip install PySide6`.",
            "Tulis `spike.py`: QWidget dengan flags `Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool`, `setAttribute(Qt.WA_TranslucentBackground)`, size ~320×260.",
            "Isi UI: label sprite placeholder (emoji/GIF), satu bubble putih (QFrame) dengan QLabel soalan + 4 QPushButton (a, b, c, d) dalam QHBoxLayout. Klik → `print(\"Jawapan:\", letter)`.",
            "Tambah drag: `mousePressEvent` simpan offset, `mouseMoveEvent` pindah window. Pastikan buka window tak curi fokus (flag `Qt.Tool` + `WA_ShowWithoutActivating`).",
            "Run `python spike.py`: semak tiada bingkai, desktop belakang nampak (transparent), window kekal atas window lain, 4 butang boleh klik.",
            "Catat masa (jam: mula → window pertama) dan saiz venv (kanan-klik folder → Properties, atau `du -sh .venv`), plus isu yang dijumpai.",
            "Tulis `spikes/pyside6/README.md`: cara run, masa, saiz, screenshot, had.",
        ],
    },
    "1.2": {
        "what": "Spike yang sama untuk Go + Wails (UI dalam WebView2 yang dah ada dalam Windows 11).",
        "steps": [
            "Install Go: https://go.dev/dl/ atau `winget install GoLang.Go`.",
            "Install Wails CLI: `go install github.com/wailsapp/wails/v2/cmd/wails@latest`. Tambah `%USERPROFILE%\\go\\bin` ke PATH, semak `wails doctor` (WebView2 patut dah ada).",
            "`wails init -n petspike -t vanilla`, kemudian buka `main.go` → set `Frameless: true`, `AlwaysOnTop: true`, dan `Windows: &windows.Options{ WebviewIsTransparent: true, WindowIsTranslucent: true, DisableFramelessWindowDecorations: true }`.",
            "Edit `frontend/index.html`: bubble soalan + 4 butang; CSS `html, body { background: transparent }`; butang → `console.log`.",
            "`wails dev` (atau `wails build` → exe dalam `build/bin/`). Semak: transparent, selalu atas, butang klik, drag (guna CSS `--wails-draggable: drag`).",
            "Catat masa & saiz exe, tulis `spikes/wails/README.md` (cara run, masa, saiz, had).",
        ],
    },
    "1.3": {
        "what": "Spike yang sama untuk Flutter Windows — stack yang kau dah biasa guna dalam FYP.",
        "steps": [
            "Semak `flutter doctor`, kemudian `flutter config --enable-windows-desktop`.",
            "`flutter create --platforms=windows petspike`, `cd petspike`, `flutter pub add window_manager`.",
            "Dalam `main.dart`: `await windowManager.ensureInitialized();` dengan `WindowOptions(size: Size(320, 260), alwaysOnTop: true, titleBarStyle: TitleBarStyle.hidden)`, dan `setAsFrameless()`.",
            "Cuba background transparent (window_manager / DWM). Kalau tak jadi, catat sebagai risiko — itu penemuan penting spike.",
            "UI: Column → Text (soalan) + Row 4 ElevatedButton; tekan → `debugPrint`.",
            "`flutter run -d windows`. Semak: transparent, selalu atas, butang klik. Catat masa & saiz `build/windows/x64/runner/Release`.",
            "Tulis `spikes/flutter/README.md`.",
        ],
    },
    "1.4": {
        "what": "Uji jambatan Hermes § pet: (a) `on_skill_lifecycle` kena tahu bila skill study dimuat, (b) `post_llm_call` / `transform_llm_output` boleh baca/tukar reply agent, (c) `ctx.inject_message()` boleh hantar mesej masuk ke sesi. Ini risiko teknikal paling besar — uji dulu.",
        "steps": [
            "Buat plugin probe BERASINGAN (jangan kacau study-superpowers): folder `~/.hermes/plugins/petprobe/` dengan `plugin.yaml` + `__init__.py` yang ada `register(ctx)`.",
            "Dalam `register(ctx)`: daftar hook yang tulis ke fail log (path penuh, contoh `C:\\Users\\...\\petprobe.log`): `on_skill_lifecycle` (nama skill + session_id), `post_llm_call` (session_id + teks reply), `pre_llm_call` (session_id, user_message).",
            "Enable plugin: `hermes plugins list` → `hermes plugins enable petprobe` (atau `hermes plugins install <folder> --enable`). Start sesi Hermes baru.",
            "Uji (a): dalam chat, panggil skill study (contoh taip \"quiz me\" supaya `active-recall` dimuat). Buka `petprobe.log` — ada event skill?",
            "Uji (b): tanya apa-apa soalan; `post_llm_call` catat teks reply? Catat juga payload lain yang berguna (session_key).",
            "Uji (c): tambah trigger mudah — hook `pre_llm_call` yang semak fail `send.txt`; kalau ada teks, panggil `ctx.inject_message(teks, session_key=session_id)` dan kosongkan fail tu. Taip apa-apa dalam chat → semak mesej tu sampai sebagai user message, dan sama ada ia DIPAPARKAN dalam CLI.",
            "Tulis `spikes/bridge-probe/README.md`: hook mana jalan, payload apa, apa yang tak jalan (contoh paparan dalam CLI), cadangan untuk Sprint 3.",
        ],
    },
    "1.5": {
        "what": "Bandingkan 3 spike, pilih satu stack, dan tulis keputusan tu dalam repo.",
        "steps": [
            "Buat jadual (Excel atau markdown): baris = calon (PySide6, Wails, Flutter); kolum = masa ke window pertama (jam), saiz install/build, toolchain yang kena install, risiko yang ditemui, pengalaman sedia ada.",
            "Guna peraturan keputusan: calon paling ringan yang lulus acceptance spike (transparent + always-on-top + butang klik). Tulis sebab.",
            "Tulis `docs/superpowers/specs/2026-12-29-study-pet-stack-decision.md`: keputusan, jadual, apa yang diukur, had.",
            "Update `docs/superpowers/specs/2026-12-29-study-pet-design.md` bahagian Approach B: tukar \"deferred to Sprint 1\" → keputusan + link fail keputusan.",
            "Commit, push, update PR #5 dengan ringkasan keputusan.",
        ],
    },
    "2.1": {
        "what": "Modul state: satu fail JSON yang simpan last_study_date, streak, mood, asleep, pending_question.",
        "steps": [
            "Tulis test dulu: `tests/test_pet_state.py` — default (asleep False, mood neutral, streak 0, last_study_date None) dan load/save round-trip.",
            "Implement `.hermes-plugin/study_pet/state.py`: `load(path=None) -> dict`, `save(data, path=None) -> None`. Default path `~/.hermes/study-pet/state.json` (env `STUDY_PET_STATE`); buat folder kalau belum ada.",
            "Run: `python -m pytest tests/test_pet_state.py -v` → semua lulus.",
            "Commit.",
        ],
    },
    "2.2": {
        "what": "Server HTTP kecil atas 127.0.0.1:8765 — ini yang app pet akan panggil.",
        "steps": [
            "Tulis test: `tests/test_pet_bridge.py` — `GET /state` → 200 JSON ikut state; `POST /answer` `{\"letter\":\"b\"}` → 200 `{\"ok\": true}` dan simpan letter pada pending_question; `{\"letter\":\"x\"}` → 400.",
            "Implement `.hermes-plugin/study_pet/bridge.py` dengan `http.server.ThreadingHTTPServer`, bind `127.0.0.1` port 8765 (env `STUDY_PET_PORT`). Fungsi: `make_server(port)`, `start()`.",
            "Run pytest → lulus.",
            "Manual: start server, `curl http://127.0.0.1:8765/state` → JSON.",
        ],
    },
    "2.3": {
        "what": "Sambungkan bridge ke plugin supaya dia hidup bila Hermes jalan — dan tak matikan study session kalau port dah dipakai.",
        "steps": [
            "Dalam `.hermes-plugin/__init__.py` `register(ctx)`: panggil `bridge.start()` sekali (simpan server dalam variable).",
            "Bungkus dalam `try/except`: kalau port dipakai / gagal start, log warning dan teruskan (fail open).",
            "Daftar cleanup (atexit atau unload hook) untuk tutup server.",
            "Start Hermes baru → `curl 127.0.0.1:8765/state` → JSON. Tutup Hermes → port bebas semula.",
        ],
    },
    "3.1": {
        "what": "Tetapkan format quiz block (yang agent tulis dalam reply) dan parser-nya.",
        "steps": [
            "Format: fenced block `study-pet-quiz` berisi JSON `{\"question\": ..., \"options\": {\"a\": ..., \"b\": ..., \"c\": ..., \"d\": ...}, \"answer\": \"b\", \"source\": \"p12\"}`.",
            "Tulis `tests/test_quiz_block.py`: block valid → extract; tiada block → None; JSON rosak → None; `strip()` buang block sepenuhnya tapi teks lain kekal.",
            "Implement `quiz_block.extract(text) -> dict | None` dan `quiz_block.strip(text) -> str`.",
            "pytest → lulus.",
        ],
    },
    "3.2": {
        "what": "Kemas kini skill active-recall supaya bila pet listening, soalan jadi MCQ 4 pilihan dan ada quiz block. Tanpa nota pet, skill kekal macam sekarang.",
        "steps": [
            "Tambah dalam `skills/active-recall/SKILL.md` satu seksyen: \"When the turn includes the Study Pet note: after your one-line marking, emit the quiz block; every question is a 4-option MCQ — write three plausible distractors; options a–d, answer letter, source page.\"",
            "Pastikan ayat jelas bahawa tanpa nota pet → behaviour lama (soalan terbuka).",
            "Uji dalam chat: dengan nota pet (Sprint 3 hook), agent kena keluarkan block; tanpa nota, soalan lama.",
        ],
    },
    "3.3": {
        "what": "Sambungkan hook: nota pet masuk (pre_llm_call), block keluar (post_llm_call / transform_llm_output), jawapan masuk balik ke sesi (inject_message).",
        "steps": [
            "`pre_llm_call`: kalau bridge hidup → return `{\"context\": NOTA_PET}`; kalau tidak → `None`.",
            "Simpan `session_key` sesi yang memuatkan skill study (owner sesi).",
            "`post_llm_call` atau `transform_llm_output`: extract block → simpan ke `state.pending_question`; buang block dari teks yang dipaparkan (transform_llm_output pulangkan teks tanpa block).",
            "`POST /answer`: panggil `ctx.inject_message(f\"Jawapan: {letter}\", session_key=owner)`.",
            "Uji: jalankan chat quiz → state ada pending_question, chat tak tunjuk block.",
        ],
    },
    "3.4": {
        "what": "Uji round-trip penuh guna 'fake pet' (curl) sebelum app pet wujud.",
        "steps": [
            "Jalankan sesi quiz → block → semak `state.json` ada `pending_question`.",
            "`curl -X POST http://127.0.0.1:8765/answer -H \"Content-Type: application/json\" -d \"{\\\"letter\\\":\\\"b\\\"}\"`.",
            "Semak sesi Hermes: agent terima `Jawapan: b` dan sambung mark + soalan seterusnya.",
            "Catat apa yang berlaku (termasuk sama ada mesej tu dipaparkan dalam CLI vs TUI/desktop).",
        ],
    },
    "4.1": {
        "what": "Tetingkap pet sebenar (guna stack yang dipilih dalam Sprint 1): transparent, always-on-top, draggable.",
        "steps": [
            "Buat folder app pet dalam repo (`pet-app/` ikut stack) — satu proses berasingan dari plugin.",
            "Window: frameless + transparent + always-on-top; saiz kecil (~200×200 untuk pet); boleh drag dengan mouse.",
            "Pastikan tak curi fokus bila muncul (show without activate).",
            "Tambah butang/area untuk drag; simpan posisi dalam memori dulu.",
            "Uji: window duduk atas desktop, boleh drag, di atas window lain, taip dalam Notepad tak terganggu.",
        ],
    },
    "4.2": {
        "what": "Tray icon + menu Show/Hide/Quit — pet kena boleh di-hide tanpa tutup app.",
        "steps": [
            "Tambah tray icon (Qt: `QSystemTrayIcon`; Wails: tray API) dengan menu Show, Hide, Quit.",
            "Hide = sembunyi window; Show = tunjuk semula; Quit = exit penuh.",
            "Guna sprite placeholder (emoji/bulatan) buat masa ni.",
            "Uji: tray muncul, menu berfungsi, quit betul-betul menutup proses.",
        ],
    },
    "4.3": {
        "what": "Pet auto-start bila Windows log in.",
        "steps": [
            "Tambah registry Run key (HKCU): `reg add HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run /v StudyPet /d \"<path-exe>\"` — atau shortcut dalam `shell:startup`.",
            "Uji: log out / log in, pet muncul sendiri.",
            "Tambah cara untuk buang autostart (contoh fail `settings` atau arahan `--no-autostart`).",
        ],
    },
    "5.1": {
        "what": "App pet poll `/state` dan paparkan soalan yang ada dalam `pending_question`.",
        "steps": [
            "Timer 500 ms: GET `http://127.0.0.1:8765/state`.",
            "Kalau `pending_question` ada → tunjuk bubble: teks soalan + 4 butang (label option + huruf a–d). Kalau tiada → sorok bubble.",
            "Kemas kini bubble bila soalan bertukar (banding id/teks).",
            "Uji dengan set `pending_question` dalam state.json (atau curl kalau bridge bagi endpoint).",
        ],
    },
    "5.2": {
        "what": "Klik butang → hantar jawapan ke bridge; elak double-click.",
        "steps": [
            "Bila butang diklik → `POST /answer` dengan `{\"letter\": \"b\"}`.",
            "Disable semua butang serta-merta sehingga state berubah (atau 2 saat), supaya tak hantar dua kali.",
            "Tunjuk state 'menunggu' — contoh bubble pudar ke background.",
            "Uji: klik → bridge balas 200; log menyimpan letter.",
        ],
    },
    "5.3": {
        "what": "Test hujung-ke-hujung 'klik pet → sampai ke sesi' tanpa agent lagi.",
        "steps": [
            "Set pending_question palsu dalam state, buka app pet.",
            "Klik satu jawapan → semak bridge dapat 200 dan state bawah `pending_question.answer_letter` = letter tu.",
            "Kalau owner sesi wujud (dari Sprint 3), semak `inject_message` dipanggil.",
            "Catat hasil + apa yang rosak; betulkan.",
        ],
    },
    "6.1": {
        "what": "Larian penuh: sesi study → agent bagi soalan → pet tunjuk → klik → agent mark → soalan seterusnya.",
        "steps": [
            "Mula sesi Hermes baru, panggil `active-recall` (taip \"quiz me\").",
            "Pastikan pet bangun / muncul, bubble tunjuk soalan pertama dengan 4 pilihan.",
            "Klik jawapan → agent terima, mark Betul/Salah, bagi soalan seterusnya → bubble bertukar.",
            "Ulang untuk 5 soalan tanpa henti. Catat setiap masalah yang muncul.",
            "Simpan screenshot/GIF dan commit.",
        ],
    },
    "6.2": {
        "what": "Betulkan defect yang dijumpai dalam 6.1 dan rakam demo.",
        "steps": [
            "Senaraikan semua defect (fail/tiket kecil atau nota).",
            "Betulkan satu per satu dengan test kecil bila boleh.",
            "Rakam demo (OBS/ShareX/Xbox Game Bar) — 30-60 saat: mula quiz → klik → mark → next.",
            "Simpan dalam `docs/superpowers/design/demo/` dan commit.",
        ],
    },
    "7.1": {
        "what": "Reka sprite mood: idle, happy, sad (tambah asleep/waking yang sedia ada).",
        "steps": [
            "Buat spec kecil: saiz, warna, bentuk mata/mulut untuk setiap mood (contoh: happy = mata bintang/mulut senyum; sad = telinga jatuh).",
            "Hasilkan asset (GIF/PNG sequence) — simpan dalam `pet-app/assets/mood/`.",
            "Pastikan ada versi untuk setiap mood dan transisi masuk/keluar.",
            "Uji: tukar fail mood secara manual, tengok pet berubah.",
        ],
    },
    "7.2": {
        "what": "Logik mood ikut jawapan: betul → happy, salah → sad; neutral semula bila sesi baru.",
        "steps": [
            "Bila `POST /answer` masuk: banding letter dengan `answer` dalam pending_question → set `mood` = happy / sad dalam state; simpan.",
            "Bila sesi study baru bermula (skill load) → `mood` = neutral.",
            "App pet baca mood dari `/state` → tukar sprite.",
            "Uji dengan curl: hantar letter betul → mood happy; letter salah → mood sad.",
        ],
    },
    "7.3": {
        "what": "Test penuh mood, termasuk jawapan dalam chat.",
        "steps": [
            "Jawab betul melalui pet → mood happy.",
            "Jawab salah melalui pet → mood sad.",
            "Jawab dengan MENAIP dalam chat → mood ikut marking agent (Betul/Salah).",
            "Sesi study baru → mood neutral.",
            "Catat keputusan.",
        ],
    },
    "8.1": {
        "what": "Wake: bila skill study dimuat (on_skill_lifecycle), pet bangun dan update last_study_date + streak.",
        "steps": [
            "Dalam hook `on_skill_lifecycle`: kalau nama skill dalam senarai study-superpowers → `asleep = False`, `last_study_date = today`, streak update (sekali sehari).",
            "Tulis ke state.json (atomik: tulis fail sementara kemudian rename).",
            "Uji: dengan state asleep=True, jalankan skill → semak state berubah.",
        ],
    },
    "8.2": {
        "what": "Animasi/transisi asleep → waking → idle pada pet.",
        "steps": [
            "Tambah state machine kecil dalam app pet (asleep, waking, idle, happy, sad).",
            "Bila state berubah dari asleep ke tidak → tunjuk sprite waking ~1 saat → idle.",
            "Uji: ubah state.json manually → pet bangun.",
        ],
    },
    "8.3": {
        "what": "Test: skill load bangunkan pet dalam masa ~1 saat.",
        "steps": [
            "Set state asleep=True; tutup/buka pet (atau semak state).",
            "Dalam chat, panggil skill study.",
            "Semak pet bangun dalam ≤1s (timer poll 500ms).",
            "Catat masa sebenar.",
        ],
    },
    "9.1": {
        "what": "Peraturan tidur (3 hari tanpa study) + streak.",
        "steps": [
            "Kira: kalau `today - last_study_date > 3 hari` → `asleep = True`. Kira setiap kali state dibaca dan masa plugin start.",
            "Streak: +1 bila study pertama pada hari baru; reset bila ada hari terlepas (gap >1 hari).",
            "Simpan semua dalam state.json.",
        ],
    },
    "9.2": {
        "what": "Test dengan tarikh palsu (function terima `today` sebagai argumen supaya senang di-test).",
        "steps": [
            "Test: 3 hari lepas → masih awake; 4 hari lepas → asleep.",
            "Test: streak naik sekali sehari; hari terlepas reset.",
            "Test: tiada last_study_date (first run) → asleep? (tentukan: ya, tidur sampai study pertama).",
            "pytest → lulus.",
        ],
    },
    "9.3": {
        "what": "Tunjuk state asleep di skrin bila app pet start (atau bila state kata tidur).",
        "steps": [
            "Bila app pet start: dapatkan `/state`; kalau sleepy → tunjuk sprite tidur.",
            "Bila `pending_question` atau study baru → bangun.",
            "Uji: set last_study_date 5 hari lepas → buka pet → tidur.",
        ],
    },
    "10.1": {
        "what": "Bubble dismiss / timeout 60 saat → soalan masuk balik ke chat (session tak tersangkut).",
        "steps": [
            "Tambah butang X pada bubble dan satu timer 60s yang bermula bila soalan ditunjuk.",
            "Bila X ditekan atau timer tamat → `POST /dismiss` (atau `/answer {\"skip\": true}`).",
            "Plugin: bila dismiss → `inject_message` soalan yang sama ke chat sebagai teks (soalan + pilihan a–d), clear pending.",
            "Uji: dismiss bubble → soalan muncul dalam chat; sesi terus berfungsi.",
        ],
    },
    "10.2": {
        "what": "Pet takde / mati / port clash → study session jalan macam biasa (fail open).",
        "steps": [
            "Test: tanpa plugin bridge (port tak didengar) → `pre_llm_call` tak bagi nota pet; skill jalan macam dulu (soalan terbuka).",
            "Test: bunuh app pet masa soalan pending → plugin masih terima chat answer; tak hang.",
            "Regression: jalankan `active-recall` chat-only (tanpa pet) → semua jalan macam sebelum ni.",
            "pytest.",
        ],
    },
    "10.3": {
        "what": "Jawapan dalam chat tetap dikira; sesi study baru ambil alih pet.",
        "steps": [
            "Plugin: bila user taip jawapan dalam chat (mana-mana mesej masa pending ada) → clear pending, mood ikut marking agent.",
            "Bila sesi study baru mula masa pending lama ada → soalan lama `inject_message` balik ke chat sesi lama; pet tukar owner.",
            "Uji kedua-dua senario.",
        ],
    },
    "10.4": {
        "what": "Test semua fallback + full suite.",
        "steps": [
            "Tulis test untuk 10.1–10.3 (unit tests plugin + test manual app pet).",
            "Run `python -m pytest -v` — semua hijau.",
            "Catat keputusan dalam nota sprint.",
        ],
    },
    "11.1": {
        "what": "Polish: animasi sprite & bubble.",
        "steps": [
            "Tambah animasi frame (GIF/sequence) untuk idle & mood; masa frame ~150-250ms.",
            "Kemaskan bubble: padding, sudut, shadow lembut, font 12px+.",
            "Uji semua state: idle, happy, sad, asleep.",
        ],
    },
    "11.2": {
        "what": "Ingat posisi window + settings (port, sleep days, poll interval).",
        "steps": [
            "Simpan x,y window dalam fail settings (atau state.json) setiap kali drag selesai; load masa start.",
            "Settings melalui env atau fail kecil: `STUDY_PET_PORT`, `STUDY_PET_SLEEP_DAYS` (default 3), `STUDY_PET_POLL_MS` (default 500).",
            "Uji: restart → posisi sama; tukar sleep days → tidur ikut nilai baru.",
        ],
    },
    "12.1": {
        "what": "README: apa pet ni, keperluan, cara install, cara run, troubleshoot.",
        "steps": [
            "Tambah seksyen 'Study Pet' dalam README.md: apa dia, apa dia perlukan (Python/PySide6 atau Wails/Go atau Flutter), cara install & run.",
            "Tulis troubleshooting: port dipakai, pet tak muncul, tray tak ada, cara reset state (`~/.hermes/study-pet/state.json`).",
            "Pastikan arahan sama dengan apa yang kau sendiri guna masa test.",
        ],
    },
    "12.2": {
        "what": "Dokumenkan langkah install/build app pet dalam docs plugin (dan dependency Python kalau ada).",
        "steps": [
            "Tambah seksyen install dalam README/docs plugin: dependency Python plugin (jika ada), langkah build/run app pet.",
            "Kemas kini `plugin.yaml` versi & description kalau perlu.",
        ],
    },
    "12.3": {
        "what": "Uji install di profil Hermes bersih (fresh profile) ikut README saja.",
        "steps": [
            "Buat profil Hermes baru (atau folder home baru) dan install plugin dari GitHub.",
            "Ikut README dari mula → patut dapat pet yang jalan.",
            "Catat apa yang tersekat; betulkan README/docs.",
        ],
    },
    "13.1": {
        "what": "Code review pass + fixes.",
        "steps": [
            "Guna skill `superpowers:requesting-code-review` (atau review manual: security, error handling, fail-open).",
            "Betulkan semua isu yang dilaporkan.",
            "Run full test suite → hijau.",
        ],
    },
    "13.2": {
        "what": "QA checklist ikut 6 goal M1 dalam design doc.",
        "steps": [
            "Semak setiap goal: wake, quiz a–d, answer return, mood, sleep/presence, launch.",
            "Setiap satu: uji manual dan tick; kalau gagal → fix atau defer dengan nota.",
            "Update checklist dalam nota sprint.",
        ],
    },
    "14.1": {
        "what": "Bump versi 0.2.0 dan tag release.",
        "steps": [
            "Update `plugin.yaml` version → 0.2.0.",
            "`git tag v0.2.0` + `git push origin v0.2.0`.",
            "Pastikan tag atas commit main yang betul (lepas PR merge).",
        ],
    },
    "14.2": {
        "what": "Release notes + demo GIF.",
        "steps": [
            "Buat GitHub Release untuk v0.2.0: apa M1 buat, cara install, had yang diketahui.",
            "Lampirkan demo GIF/video dalam release notes & README.",
        ],
    },
    "14.3": {
        "what": "Umumkan & merge PR design + plan (kalau belum).",
        "steps": [
            "Merge PR #5 (design + plan + tracker) lepas review collaborator.",
            "Post ringkasan dalam issue/PR atau kumpulan — apa yang dilepaskan.",
            "Tutup task board: semua 43 task DONE atau dipindah ke backlog.",
        ],
    },
}
