// يجهّز مشروع أندرويد: ينسخ ملفات الويب ومكتبتي epub.js و JSZip إلى www
const fs = require('fs');
const path = require('path');
const cp = require('child_process');

fs.mkdirSync('www', { recursive: true });
for (const f of ['index.html', 'manifest.json', 'icon.png']) {
  fs.copyFileSync(f, path.join('www', f));
}
fs.copyFileSync('node_modules/jszip/dist/jszip.min.js', 'www/jszip.min.js');
fs.copyFileSync('node_modules/epubjs/dist/epub.min.js', 'www/epub.min.js');

if (!fs.existsSync('android')) cp.execSync('npx cap add android', { stdio: 'inherit' });

const mf = 'android/app/src/main/AndroidManifest.xml';
let xml = fs.readFileSync(mf, 'utf8');
if (!xml.includes('supportsRtl')) xml = xml.replace('<application', '<application android:supportsRtl="true"');
fs.writeFileSync(mf, xml);
console.log('Android project ready');
