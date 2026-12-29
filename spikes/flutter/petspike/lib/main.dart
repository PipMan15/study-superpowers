// Study Pet — UI stack spike C: Flutter Windows (throwaway spike, task 1.3, Sprint 1).
//
// Question: can Flutter Windows draw a *pet* window — frameless, transparent,
// always-on-top, not stealing focus — with a placeholder sprite and a speech
// bubble showing a question + four clickable buttons (a-d)?
//
// Run (from the repo):  cd spikes/flutter/petspike && flutter run -d windows
// Release exe:          build\windows\x64\runner\Release\petspike.exe
// Log (also stdout):    flutter_spike.log next to the exe / cwd

import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_acrylic/flutter_acrylic.dart' as acrylic;
// window_manager 0.6.x moved the old API (windowManager, WindowOptions) to
// legacy.dart; the new nativeapi API is different — keep the legacy one for
// this spike.
import 'package:window_manager/legacy.dart';

const String question = 'Apakah singkatan bagi UHF RFID?';
const Map<String, String> options = {
  'a': 'Ultra High Frequency',
  'b': 'Universal High Frequency',
  'c': 'Ultra High Fidelity',
  'd': 'Unified High Frequency',
};
const String correctLetter = 'a';

final Stopwatch clock = Stopwatch()..start();
final File logFile = File('flutter_spike.log');

void log(String line) {
  final msg = '[${clock.elapsedMilliseconds} ms since main()] $line';
  stdout.writeln(msg);
  try {
    logFile.writeAsStringSync('$msg\n', mode: FileMode.append, flush: true);
  } catch (_) {}
}

Future<void> main() async {
  clock.start(); // top-level finals are lazy — start the stopwatch first
  WidgetsFlutterBinding.ensureInitialized();
  await windowManager.ensureInitialized();
  await acrylic.Window.initialize();
  await acrylic.Window.setEffect(
    effect: acrylic.WindowEffect.transparent,
    color: Colors.transparent,
  );

  const windowOptions = WindowOptions(
    size: Size(360, 330),
    minimumSize: Size(360, 330),
    maximumSize: Size(360, 330),
    alwaysOnTop: true,
    titleBarStyle: TitleBarStyle.hidden,
    backgroundColor: Colors.transparent,
    skipTaskbar: true,
  );

  windowManager.waitUntilReadyToShow(windowOptions, () async {
    await windowManager.setAsFrameless();
    await windowManager.setAlwaysOnTop(true);
    await windowManager.setSkipTaskbar(true);
    await windowManager.setBackgroundColor(Colors.transparent);
    await windowManager.show(inactive: true); // show without stealing focus
    log('window shown (inactive)');
  });

  runApp(const PetApp());
}

class PetApp extends StatelessWidget {
  const PetApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: Colors.transparent,
        body: Center(child: PetBubble()),
      ),
    );
  }
}

class PetBubble extends StatefulWidget {
  const PetBubble({super.key});

  @override
  State<PetBubble> createState() => _PetBubbleState();
}

class _PetBubbleState extends State<PetBubble> {
  String? picked;

  void answer(String letter) {
    final correct = letter == correctLetter;
    log('click letter=$letter correct=$correct');
    setState(() => picked = letter);
  }

  @override
  Widget build(BuildContext context) {
    final feedback = picked == null
        ? null
        : (picked == correctLetter ? 'Betul! ($picked)' : 'Salah — jawapan $correctLetter');

    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        // placeholder sprite; drag anywhere on it moves the window;
        // right-click closes (frameless window has no close button)
        GestureDetector(
          onPanStart: (_) => windowManager.startDragging(),
          onSecondaryTap: () => windowManager.close(),
          child: const Text('\u{1F431}', style: TextStyle(fontSize: 56)),
        ),
        Container(
          margin: const EdgeInsets.symmetric(horizontal: 10),
          padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: const Color(0xFFE6E1D8)),
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                question,
                style: const TextStyle(
                  fontSize: 13,
                  fontWeight: FontWeight.w600,
                  color: Color(0xFF2C3242),
                ),
              ),
              const SizedBox(height: 6),
              for (final e in options.entries)
                Padding(
                  padding: const EdgeInsets.only(bottom: 5),
                  child: SizedBox(
                    height: 28,
                    child: OutlinedButton(
                      onPressed: picked == null ? () => answer(e.key) : null,
                      style: OutlinedButton.styleFrom(
                        alignment: Alignment.centerLeft,
                        backgroundColor: const Color(0xFFFCFBF8),
                        side: const BorderSide(color: Color(0xFFEDE8DF)),
                        padding: const EdgeInsets.symmetric(horizontal: 10),
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(9),
                        ),
                      ),
                      child: Text(
                        '${e.key}.  ${e.value}',
                        style: const TextStyle(
                          fontSize: 12,
                          color: Color(0xFF2C3242),
                        ),
                      ),
                    ),
                  ),
                ),
              if (feedback != null)
                Text(
                  feedback,
                  style: TextStyle(
                    fontSize: 12,
                    fontWeight: FontWeight.w700,
                    color: picked == correctLetter
                        ? const Color(0xFF16A34A)
                        : const Color(0xFFDC2626),
                  ),
                ),
            ],
          ),
        ),
      ],
    );
  }
}
