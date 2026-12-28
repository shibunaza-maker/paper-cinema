// node tools/build-prompts.mjs  ->  rewrites PROMPTS.md from docs/prompts.js
import fs from 'fs';
const src = fs.readFileSync(new URL('../docs/prompts.js', import.meta.url), 'utf8');
const P = new Function(src.replace(/if \(typeof module[\s\S]*/, '') + ';return PROMPTS')();
let o = '# The 15 prompts\n\nCopy one, replace the parts in [BRACKETS], and paste it into Claude. Use them in order for a whole film, or pick the one you need.\n', g = '';
P.forEach((x, i) => { if (x.g !== g) { g = x.g; o += `\n## ${g}\n`; } o += `\n### ${i + 1}. ${x.t}\n\n\`\`\`text\n${x.p}\n\`\`\`\n`; });
fs.writeFileSync(new URL('../PROMPTS.md', import.meta.url), o); console.log(P.length, 'prompts');
