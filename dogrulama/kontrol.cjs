// Uno (ATmega328P) örneklerini 16 MHz AVR üzerinde sınar. Fiziksel karta erişmez.
const fs = require('node:fs');
const assert = require('node:assert/strict');
const {CPU, avrInstruction, AVRIOPort, AVRTimer, AVRUSART, timer0Config,
       usart0Config, portBConfig, portDConfig} = require('avr8js');

function oku(dosya) {
  // Bu iki küçük Uno programı için yalnızca veri ve dosya sonu kayıtları yeterli.
  const flash = new Uint16Array(16384);
  const baytlar = new Uint8Array(flash.buffer);
  let son = false;
  for (const satir of fs.readFileSync(dosya, 'utf8').trim().split(/\r?\n/)) {
    assert(!son && /^:([a-f0-9]{2})+$/i.test(satir), 'Geçersiz Intel HEX');
    const b = Buffer.from(satir.slice(1), 'hex');
    assert.equal(b.length, b[0] + 5);
    assert.equal(b.reduce((a, x) => a + x, 0) % 256, 0, 'Sağlama toplamı hatalı');
    if (b[3] === 1) { son = true; continue; }
    assert.equal(b[3], 0, 'Desteklenmeyen HEX kaydı');
    baytlar.set(b.subarray(4, -1), b.readUInt16BE(1));
  }
  assert(son, 'Eksik dosya sonu');
  return flash;
}

const [kip, dosya] = process.argv.slice(2);
assert(['led', 'eksen'].includes(kip) && dosya, 'node kontrol.cjs led|eksen DOSYA.hex');
const cpu = new CPU(oku(dosya));
new AVRTimer(cpu, timer0Config);
const b = new AVRIOPort(cpu, portBConfig);
const d = new AVRIOPort(cpu, portDConfig);
const seri = new AVRUSART(cpu, usart0Config, 16000000);
const satirlar = [], yonler = [];
let yanma = 0, sonme = 0, bitti = false;
seri.onLineTransmit = metin => satirlar.push(metin.trim());
b.addListener((yeni, eski) => {
  if ((yeni ^ eski) & 32) { if (yeni & 32) yanma++; else sonme++; }
});
d.addListener((yeni, eski) => {
  if ((yeni & 4) && !(eski & 4)) {
    const yon = (yeni & 8) ? 'ileri' : 'geri';
    if (yonler.at(-1)?.yon !== yon) yonler.push({yon, darbe: 0});
    yonler.at(-1).darbe++;
  }
  if (yeni & 16) bitti = true;
});
const sinir = (kip === 'led' ? 2 : 4) * 16000000;
while (cpu.cycles < sinir) {
  avrInstruction(cpu);
  cpu.tick();
}
if (kip === 'led') {
  assert.deepEqual([yanma, sonme, satirlar], [3, 3, ['UNO_OK']]);
  console.log('GEÇTİ | D13 üç kez yandı ve söndü | Seri çıktı UNO_OK');
} else {
  assert(bitti, 'D4 tamamlandı sinyali yok');
  assert.deepEqual(yonler, [{yon:'ileri', darbe:2500}, {yon:'geri', darbe:2500}]);
  console.log('GEÇTİ | D2 üzerinde 2500 ileri + 2500 geri darbe | D4 tamamlandı');
}
