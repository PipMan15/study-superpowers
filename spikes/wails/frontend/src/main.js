import './style.css';
import './app.css';
import {UptimeMS, Metric, Click} from '../wailsjs/go/main/App';

const QUESTION = 'Spike 1.1 tu masa sampai window pertama?';
const OPTIONS = [
    ['a', '0.84 saat'],
    ['b', '8.4 saat'],
    ['c', '84 saat'],
    ['d', '840 saat'],
];
const CORRECT = 'a';

const app = document.querySelector('#app');
app.innerHTML = `
    <div id="drag"></div>
    <div class="bubble">
        <div id="q"></div>
        <div id="choices"></div>
        <div id="feedback" class="feedback"></div>
    </div>
`;

document.getElementById('q').textContent = QUESTION;

const box = document.getElementById('choices');
for (const [letter, label] of OPTIONS) {
    const b = document.createElement('button');
    b.className = 'btn';
    b.textContent = label;
    b.addEventListener('click', () => answer(letter));
    box.appendChild(b);
}

function answer(letter) {
    const correct = letter === CORRECT;
    document.querySelectorAll('.btn').forEach(x => {
        x.disabled = true;
    });
    const fb = document.getElementById('feedback');
    fb.textContent = correct ? `Betul! (${letter})` : `Salah — jawapan ${CORRECT}`;
    fb.className = 'feedback ' + (correct ? 'ok' : 'no');
    Click(letter).then(r => console.log('click log:', r));
}

UptimeMS().then(ms => {
    Metric('uptime_ms', String(ms));
    console.log('uptime_ms=' + ms);
});