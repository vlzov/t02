from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
files=[root/'README.adoc',*sorted((root/'docs').glob('*.adoc'))]
errors=[]; anchors={}; count=0
for f in files:
 ids=re.findall(r'\[\[([^\]]+)\]\]',f.read_text())
 if len(ids)!=len(set(ids)): errors.append('Повтор якоря: '+f.name)
 anchors[f.resolve()]=set(ids)
for f in files:
 text=f.read_text()
 for kind,target in re.findall(r'(xref|link):([^\s\[]+)\[',text):
  name,_,anchor=target.partition('#'); targetfile=(f.parent/name).resolve() if name else f.resolve()
  count+=1
  if not targetfile.exists(): errors.append('Нет файла: '+target)
  elif anchor and anchor not in anchors.get(targetfile,set()): errors.append('Нет якоря: '+target)
expected={'BR-01','UR-01','FR-01','FR-02','FR-03','BP-01','NFR-01','NFR-02'}
actual=anchors[(root/'docs/requirements.adoc').resolve()]
if actual!=expected: errors.append('Неверный набор идентификаторов')
for f in files:
 for code in re.findall(r'\b(?:BR|UR|FR|BP|NFR)-\d{2}\b',f.read_text()):
  if code not in expected: errors.append('Неизвестное требование: '+code)
model=(root/'models/components.puml').read_text()
for code in ['C-01','C-02','C-03','C-04']:
 if code not in model: errors.append('Нет компонента: '+code)
print('Файлы AsciiDoc:',len(files))
print('Локальные ссылки:',count)
print('Уникальные требования:',len(actual))
print('Компоненты модели: 4')
print('Ошибки:',len(errors))
for e in errors: print(e)
raise SystemExit(bool(errors))
