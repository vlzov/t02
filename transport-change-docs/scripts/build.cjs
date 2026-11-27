const fs = require('fs');
const path = require('path');
const adoc = require('@asciidoctor/core')();
fs.mkdirSync('build/docs', {recursive:true});
fs.mkdirSync('build/models', {recursive:true});
fs.copyFileSync('models/components.puml','build/models/components.puml');
for(const file of ['README.adoc', ...fs.readdirSync('docs').filter(x=>x.endsWith('.adoc')).map(x=>'docs/'+x)]) {
 adoc.convertFile(file, {safe:'safe',to_file:path.join('build', file.replace(/\.adoc$/,'.html')),mkdirs:true,attributes:{'source-highlighter':'none','toc':'left','sectnums':true}});
}
console.log('HTML собран в build/');
